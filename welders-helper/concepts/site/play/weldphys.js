// play/weldphys.js: the welding engine (ROADMAP Chapter 1, job 3). Plain JavaScript, no Three.js: the same code runs in node tests
// (tests/check_weldphys.js), the sandbox (lab/weld.html) and the game. How it's built: research/weldphys_design.md; numbers: research/weld_physics.md.
// Units: mm, s, J, K, kg (power W, so conductivity is W/(mm K)).
//
// Step 1, heat (this part): the steel around the arc as columns of metal (x across the joint, y along it), each a slab from zb to zt
// cut into nz layers that follow the slab. Every cell carries its enthalpy, so melting and freezing take and give their latent heat;
// temperature comes from a table. Heat moves by conduction with steel's own k(T) and cp(T), in locally one-dimensional implicit
// steps (stable at any step, energy exact), and leaves the top and underside by radiation and air. The window moves with the arc:
// rows that fall out the back go to a coarse record of the whole joint, rows coming in ahead start from it.
(function () {
'use strict';
const SIG = 5.670e-14;                                   // Stefan-Boltzmann, W/(mm2 K4)
// Low-carbon line-pipe steel against temperature (K). Sources and ranges: research/weld_physics.md. cp in J/(kg K), k in W/(m K).
const STEEL = {
  rho: 7.8e-6,                                           // kg/mm3 (solid 7.85, liquid about 7.0; the liquid's volume change is left out of the heat)
  Ts: 1753, Tl: 1793, L: 2.7e5,                          // solidus and liquidus (1480 and 1520 C), latent heat J/kg
  T:  [300, 500, 700, 900, 1000, 1040, 1100, 1200, 1400, 1600, 1753, 1793, 2500, 4000],
  cp: [460, 530, 620, 780, 950, 1200, 700, 650, 650, 670, 690, 800, 820, 820],
  k:  [52, 48, 41, 34, 30, 29, 27, 28, 30, 32, 33, 35, 40, 40],
  kLiq: 2.5,                                             // a model, stated: the stirring inside a real pool (Marangoni flow) carries heat a height field can't, so the liquid conducts this many times more
  eps: 0.8, epsLiq: 0.35, hAir: 1e-5,                    // emissivity of oxidised solid and of liquid steel; air 10 W/(m2 K) = 1e-5 W/(mm2 K)
};
const DETAIL = {                                          // PC first (Shad, 19 Dec): the same physics at every level, finer and fuller as it goes up
  low:    { dx: .4,  nz: 3 },
  medium: { dx: .25, nz: 4 },
  high:   { dx: .15, nz: 6 },
  ultra:  { dx: .1,  nz: 8 },
};
const lerpTab = (X, Y, x) => { if (x <= X[0]) return Y[0]; const n = X.length - 1; if (x >= X[n]) return Y[n];
  let lo = 0, hi = n; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (X[m] <= x) lo = m; else hi = m } return Y[lo] + (Y[hi] - Y[lo]) * (x - X[lo]) / (X[hi] - X[lo]) };

// the material's tables: e(T) per kg with the latent heat spread linearly over the mushy range, its inverse, its slope, k(T)
function material(M) {
  const T0 = 200, T1 = 4200, n = T1 - T0, e = new Float64Array(n + 1), ce = new Float64Array(n + 1), kt = new Float64Array(n + 1);
  const fl = T => T <= M.Ts ? 0 : T >= M.Tl ? 1 : (T - M.Ts) / (M.Tl - M.Ts);
  e[0] = 0;
  for (let i = 0; i <= n; i++) {
    const T = T0 + i, cp = lerpTab(M.T, M.cp, T) + (T > M.Ts && T < M.Tl ? M.L / (M.Tl - M.Ts) : 0);
    ce[i] = cp; kt[i] = lerpTab(M.T, M.k, T) * 1e-3 * (1 + (M.kLiq - 1) * fl(T));
    if (i) e[i] = e[i - 1] + .5 * (ce[i - 1] + cp);
  }
  const NI = 16384, emax = e[n], inv = new Float32Array(NI + 1);  // e -> T, uniform in e
  for (let q = 0, i = 0; q <= NI; q++) { const ev = emax * q / NI; while (i < n - 1 && e[i + 1] < ev) i++; inv[q] = T0 + i + (ev - e[i]) / Math.max(1e-9, e[i + 1] - e[i]) }
  const idx = T => { const x = T - T0; return x <= 0 ? 0 : x >= n ? n - 1e-6 : x };
  return {
    M, fl, emax,
    eOf: T => { const x = idx(T), i = x | 0, f = x - i; return e[i] + (e[Math.min(n, i + 1)] - e[i]) * f },
    TOf: ev => { const x = Math.max(0, Math.min(NI - 1e-6, ev / emax * NI)), i = x | 0, f = x - i; return inv[i] + (inv[i + 1] - inv[i]) * f },
    cOf: T => ce[idx(T) | 0],                             // de/dT, J/(kg K), the latent heat included in the mushy range
    kOf: T => kt[idx(T) | 0],                             // W/(mm K)
    T0, n, ce, kt, inv, NI,                               // the raw tables, for the hot loops
    epsOf: T => T >= M.Tl ? M.epsLiq : T <= M.Ts ? M.eps : M.eps + (M.epsLiq - M.eps) * fl(T),
  };
}

// a new weld window. o: detail ('low'..'ultra' or {dx,nz}), t wall (mm), behind/ahead (mm of joint kept), xf (fine half-width), xmax (half-width),
// T0 (K, the pipe's temperature), joint: 'plate' (flat, for checks) or 'vee' (bevel, land, gap), props: a material (STEEL by default),
// losses: false to switch radiation and air off (for checks)
function create(o) {
  o = Object.assign({ detail: 'medium', t: 6.35, behind: 25, ahead: 12, xf: 8, xmax: 40, T0: 293, joint: 'vee', bevel: 30, land: 1.6, gap: 2.0, losses: true }, o || {});
  const D = typeof o.detail === 'string' ? DETAIL[o.detail] : o.detail, dx = D.dx, nz = D.nz, mat = material(o.props || STEEL), rho = mat.M.rho;
  // x: fine within +-xf, then widening by 1.25 a cell out to +-xmax
  const half = []; { let s = 0; while (s < o.xf - 1e-9) { half.push(dx); s += dx } let w = dx; while (s < o.xmax) { w *= 1.25; half.push(w); s += w } }
  const wx = Float64Array.from([...half.slice().reverse(), ...half]), nx = wx.length, xc = new Float64Array(nx);
  { let s = -half.reduce((a, b) => a + b, 0); for (let i = 0; i < nx; i++) { xc[i] = s + wx[i] / 2; s += wx[i] } }
  const dy = dx, ny = Math.round((o.behind + o.ahead) / dy), NC = nx * ny, N = NC * nz;
  const zb = new Float64Array(NC), zt = new Float64Array(NC), e = new Float64Array(N), T = new Float64Array(N), Tmax = new Float32Array(N);
  const S = { o, D, mat, nx, ny, nz, dx, dy, wx, xc, zb, zt, e, T, Tmax, Y0: -o.behind, rowBehind: Math.round(o.behind / dy), time: 0, record: new Map(), Q: 0, lost: 0, inEdge: 0 };
  // the joint's shape across, for a column at x: its slab
  S.shape = x => {
    if (o.joint === 'plate') return [0, o.t];
    const a = Math.abs(x) - o.gap / 2; if (a <= 0) return [0, 0];
    return [0, Math.min(o.t, o.land + a / Math.tan(o.bevel * Math.PI / 180))];
  };
  const e0 = mat.eOf(o.T0);
  S.initRow = (j, Tp) => { const ev = mat.eOf(Tp); for (let i = 0; i < nx; i++) { const c = j * nx + i, s = S.shape(xc[i]); zb[c] = s[0]; zt[c] = s[1];
    for (let k = 0; k < nz; k++) { e[c * nz + k] = ev; T[c * nz + k] = Tp; Tmax[c * nz + k] = Tp } } };
  for (let j = 0; j < ny; j++) S.initRow(j, o.T0);
  // the joint's record: pipe position of a row (mm, rounded to the row) -> its mean temperature when it left the window
  S.farT = yp => { const r = S.record.get(Math.round(yp / dy)); return r == null ? o.T0 : r };
  S.yOfRow = j => S.Y0 + (j + .5) * dy;
  // keep the arc rowBehind rows from the back: shift rows out of the back into the record, new ones in ahead
  S.follow = ya => {
    let sh = Math.floor((ya - S.Y0) / dy) - S.rowBehind; if (sh <= 0) return;
    sh = Math.min(sh, ny);
    for (let j = 0; j < sh; j++) { let s = 0, m = 0; for (let i = 0; i < nx; i++) { const c = j * nx + i, th = zt[c] - zb[c]; if (th <= 0) continue; for (let k = 0; k < nz; k++) { s += T[c * nz + k] * wx[i] * th; m += wx[i] * th } }
      S.record.set(Math.round(S.yOfRow(j) / dy), m ? s / m : o.T0); if (S.onFreeze) S.onFreeze(S, j) }
    const cs = sh * nx; zb.copyWithin(0, cs); zt.copyWithin(0, cs); e.copyWithin(0, cs * nz); T.copyWithin(0, cs * nz); Tmax.copyWithin(0, cs * nz);
    S.Y0 += sh * dy; for (let j = ny - sh; j < ny; j++) S.initRow(j, S.farT(S.yOfRow(j)));
  };
  // ---- heat sources: power (W) into cells by weight, exact power whatever the grid
  // src: {x, y (pipe position), Q (W), r (mm, Gaussian sigma), line: true to spread through the thickness (for checks)}
  S.heat = (src, dt) => {
    const yl = src.y - S.Y0, r = src.r, R = 3 * r, j0 = Math.max(0, Math.floor((yl - R) / dy)), j1 = Math.min(ny - 1, Math.floor((yl + R) / dy));
    const cells = []; let wsum = 0;
    for (let j = j0; j <= j1; j++) { const yy = (j + .5) * dy - yl; for (let i = 0; i < nx; i++) { const xx = xc[i] - src.x; if (Math.abs(xx) > R + wx[i]) continue;
      const c = j * nx + i, th = zt[c] - zb[c]; if (th <= 1e-6) continue; const w = Math.exp(-(xx * xx + yy * yy) / (2 * r * r)) * wx[i] * dy; if (w < 1e-12) continue;
      if (src.line) for (let k = 0; k < nz; k++) { cells.push(c * nz + k, w / nz, wx[i] * dy * th / nz); wsum += w / nz } else { cells.push(c * nz + nz - 1, w, wx[i] * dy * th / nz); wsum += w } } }
    if (!wsum) return 0;
    const E = src.Q * dt;
    for (let q = 0; q < cells.length; q += 3) { const id = cells[q]; e[id] += E * cells[q + 1] / wsum / (rho * cells[q + 2]); T[id] = mat.TOf(e[id]) }
    S.Q += E; return E;
  };
  // ---- conduction: one implicit sweep along each axis in turn. Each line: C (T'-T)/dt = sum G (T'nb - T'), then e += C (T'-T)/(rho V) and T
  // from e. Conductivity and capacity are taken once a step (k and C of every cell, from the tables), the same C in the solve and the update,
  // so whatever crosses a face leaves one cell and lands in the other: energy is exact. Written flat for speed (no calls per cell).
  const kc = new Float64Array(N), cc = new Float64Array(N), dzc = new Float64Array(NC), okc = new Uint8Array(NC);
  const LM = Math.max(nx, ny, nz) + 2, A = new Float64Array(LM), B = new Float64Array(LM), Cu = new Float64Array(LM), Dd = new Float64Array(LM), X = new Float64Array(LM), ids = new Int32Array(LM);
  const tT0 = mat.T0, tn = mat.n, tce = mat.ce, tkt = mat.kt, tinv = mat.inv, tNI = mat.NI, temax = mat.emax;
  const TOfe = ev => { let x = ev / temax * tNI; if (x < 0) x = 0; else if (x > tNI - 1e-6) x = tNI - 1e-6; const q = x | 0; return tinv[q] + (tinv[q + 1] - tinv[q]) * (x - q) };
  S.vol = id => { const c = (id / nz) | 0; return wx[c % nx] * dy * (zt[c] - zb[c]) / nz };
  function prep() {
    for (let c = 0; c < NC; c++) { const th = zt[c] - zb[c]; dzc[c] = th / nz; okc[c] = th > 1e-6 ? 1 : 0; const v = wx[c % nx] * dy * dzc[c];
      for (let k = 0, id = c * nz; k < nz; k++, id++) { let x = T[id] - tT0; if (x < 0) x = 0; else if (x > tn - 1) x = tn - 1; const q = x | 0; kc[id] = tkt[q]; cc[id] = rho * v * tce[q] } }
  }
  // solve the line (n cells, ids[]), write T and e back, return the line's energy change (J)
  function solve(n) {
    for (let m = 1; m < n; m++) { const w = A[m] / B[m - 1]; B[m] -= w * Cu[m - 1]; Dd[m] -= w * Dd[m - 1] }
    X[n - 1] = Dd[n - 1] / B[n - 1]; for (let m = n - 2; m >= 0; m--) X[m] = (Dd[m] - Cu[m] * X[m + 1]) / B[m];
    let dE = 0; for (let m = 0; m < n; m++) { const id = ids[m]; if (id < 0) continue; const de = cc[id] * (X[m] - T[id]); dE += de; const c = (id / nz) | 0;
      e[id] += de / (rho * wx[c % nx] * dy * dzc[c]); T[id] = TOfe(e[id]) }
    return dE;
  }
  const load = (m, id) => { ids[m] = id; if (id < 0) { A[m] = 0; Cu[m] = 0; B[m] = 1; Dd[m] = 0; return } A[m] = 0; Cu[m] = 0; B[m] = cc[id]; Dd[m] = cc[id] * T[id] };
  const link = (m, g) => { B[m] += g; B[m + 1] += g; Cu[m] -= g; A[m + 1] -= g };
  const hold = (m, g, Tf) => { B[m] += g; Dd[m] += g * Tf; };
  function sweepX(dt) {
    let dE = 0;
    for (let j = 0; j < ny; j++) { const Tf = S.farT(S.yOfRow(j));
      for (let k = 0; k < nz; k++) {
        for (let i = 0; i < nx; i++) { const c = j * nx + i; load(i, okc[c] ? c * nz + k : -1) }
        for (let i = 0; i < nx - 1; i++) { const a = ids[i], b = ids[i + 1]; if (a < 0 || b < 0) continue; const ka = kc[a], kb = kc[b], ca = j * nx + i;
          link(i, dt * 2 * ka * kb / (ka + kb) * Math.min(dzc[ca], dzc[ca + 1]) * dy / (.5 * (wx[i] + wx[i + 1]))) }
        if (ids[0] >= 0) hold(0, dt * kc[ids[0]] * dzc[j * nx] * dy / (wx[0] / 2), Tf);
        if (ids[nx - 1] >= 0) hold(nx - 1, dt * kc[ids[nx - 1]] * dzc[j * nx + nx - 1] * dy / (wx[nx - 1] / 2), Tf);
        dE += solve(nx) } }
    return dE;
  }
  function sweepY(dt) {
    let dE = 0; const Tb = S.farT(S.Y0 - dy / 2), Ta = S.farT(S.Y0 + ny * dy + dy / 2);
    for (let i = 0; i < nx; i++) for (let k = 0; k < nz; k++) {
      for (let j = 0; j < ny; j++) { const c = j * nx + i; load(j, okc[c] ? c * nz + k : -1) }
      for (let j = 0; j < ny - 1; j++) { const a = ids[j], b = ids[j + 1]; if (a < 0 || b < 0) continue; const ka = kc[a], kb = kc[b], c = j * nx + i;
        link(j, dt * 2 * ka * kb / (ka + kb) * Math.min(dzc[c], dzc[c + nx]) * wx[i] / dy) }
      if (ids[0] >= 0) hold(0, dt * kc[ids[0]] * dzc[i] * wx[i] / (dy / 2), Tb);
      if (ids[ny - 1] >= 0) hold(ny - 1, dt * kc[ids[ny - 1]] * dzc[(ny - 1) * nx + i] * wx[i] / (dy / 2), Ta);
      dE += solve(ny) }
    return dE;
  }
  function sweepZ(dt) {
    let dE = 0; const Tair = o.Tair || 293, h0 = mat.M.hAir;
    for (let c = 0; c < NC; c++) { if (!okc[c]) continue; const i = c % nx, Ar = wx[i] * dy, dz = dzc[c];
      for (let k = 0; k < nz; k++) load(k, c * nz + k);
      for (let k = 0; k < nz - 1; k++) { const a = c * nz + k, ka = kc[a], kb = kc[a + 1]; link(k, dt * 2 * ka * kb / (ka + kb) * Ar / dz) }
      if (o.losses) for (const m of [0, nz - 1]) { const Tc = T[c * nz + m]; hold(m, dt * (h0 + mat.epsOf(Tc) * SIG * (Tc * Tc + Tair * Tair) * (Tc + Tair)) * Ar, Tair) }
      dE += solve(nz) }
    return dE;
  }
  S.conduct = dt => { prep(); S.inEdge += sweepX(dt) + sweepY(dt); S.lost -= sweepZ(dt) };
  // the window's heat, J (relative to 0 K... per the e table's zero at 200 K)
  S.energy = () => { let s = 0; for (let id = 0; id < N; id++) { const c = (id / nz) | 0; if (zt[c] - zb[c] > 1e-6) s += e[id] * rho * S.vol(id) } return s };
  // one step: the arc's heat, conduction, the hottest each cell has been
  // ---- iron boiling off the hottest steel (Langmuir, with iron's vapour pressure by Clausius-Clapeyron): it takes its heat of vaporisation
  // with it, which is what holds a real pool's surface near 2,500 C however hard the arc pushes, and the iron it carries off is the welding fume.
  // m'' = pv(T) sqrt(M / (2 pi R T)), pv = 101325 exp(-(Lv M / R)(1/T - 1/Tb)); Fe: Tb 3134 K, Lv 6.09e6 J/kg, M 0.05585 kg/mol
  // At one atmosphere most of the vapour falls back (a Knudsen layer, and the gas over the pool slows it): the net flux is a small part of
  // Langmuir's vacuum rate. A stated model: o.evapF (0.03 by default) is chosen so a 1/8 in stick root boils off a few mg of iron a second,
  // the iron share of a stick rod's measured fume (research/weld_physics.md), and the pool's surface peaks near 2,400 to 2,600 K.
  const FE = { Tb: 3134, Lv: 6.09e6, M: .05585 }, LVR = FE.Lv * FE.M / 8.314, EVF = o.evapF == null ? .03 : o.evapF;
  S.fume = 0; S.evapE = 0;
  S.evaporate = dt => {
    const etop = mat.eOf(2200);
    for (let c = 0; c < NC; c++) { const th = zt[c] - zb[c]; if (th <= 1e-6) continue; const id = c * nz + nz - 1, Tc = T[id]; if (Tc < 2200) continue;
      const pv = 101325 * Math.exp(-LVR * (1 / Tc - 1 / FE.Tb)), m2 = EVF * pv * Math.sqrt(FE.M / (2 * Math.PI * 8.314 * Tc)) * 1e-6;  // kg/(mm2 s)
      const Ar = wx[c % nx] * dy, V = Ar * th / nz; let E = m2 * FE.Lv * Ar * dt; const room = (e[id] - etop) * rho * V; if (E > room) E = Math.max(0, room);
      e[id] -= E / (rho * V); T[id] = mat.TOf(e[id]); S.evapE += E; S.fume += E / FE.Lv }
  };
  S.step = (dt, arc) => {
    if (arc) { S.follow(arc.y); S.heat(arc, dt) }
    S.evaporate(dt);
    S.conduct(dt);
    for (let id = 0; id < N; id++) if (T[id] > Tmax[id]) Tmax[id] = T[id];
    S.time += dt;
  };
  // the temperature at a point of the window (x across, yp pipe position, layer k, top by default), bilinear across columns
  S.Tat = (x, yp, k) => {
    k = k == null ? nz - 1 : k; const yl = (yp - S.Y0) / dy - .5, j = Math.max(0, Math.min(ny - 2, Math.floor(yl))), fy = Math.max(0, Math.min(1, yl - j));
    let i = 0; while (i < nx - 2 && xc[i + 1] < x) i++; const fx = Math.max(0, Math.min(1, (x - xc[i]) / (xc[i + 1] - xc[i])));
    const g = (jj, ii) => T[(jj * nx + ii) * nz + k];
    return (g(j, i) * (1 - fx) + g(j, i + 1) * fx) * (1 - fy) + (g(j + 1, i) * (1 - fx) + g(j + 1, i + 1) * fx) * fy;
  };
  return S;
}

const API = { create, material, STEEL, DETAIL, SIG };
if (typeof module !== 'undefined' && module.exports) module.exports = API; else window.WELDPHYS = API;
})();
