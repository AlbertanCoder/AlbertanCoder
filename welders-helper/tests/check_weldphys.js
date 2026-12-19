// The welding engine's physics checks (play/weldphys.js; ROADMAP Chapter 1 job 3, Stage B). Physics, not looks.
//   node tests/check_weldphys.js [--only=rosenthal,energy,time] [--detail=medium]
// Step 1, heat:
//   rosenthal  a flat 6.35 mm plate, constant properties, no latent heat, no losses, 1500 W spread through the thickness, moving at 4 mm/s:
//              the isotherms 500 and 900 K above the plate must match Rosenthal's thin-plate answer (T - T0 = q/(2 pi k t) e^(-v xi/2a) K0(v r/2a))
//              in half-width and trailing length within 15%, at two detail levels
//   energy     a still arc on a bevelled joint, real steel with latent heat and losses: the heat in the window changes by exactly
//              what the arc put in, minus what left by the edges, the air and radiation (within 0.5%)
//   pool       a moving root: the hottest steel and the iron boiled off, against real stick pools and fume
//   time       ms per step of the real joint at each detail level (PC first; noted, not failed)
'use strict';
const path = require('path');
const W = require(path.join(__dirname, '..', 'concepts', 'site', 'play', 'weldphys.js'));
const arg = k => (process.argv.find(a => a.startsWith('--' + k + '=')) || '').split('=')[1];
const ONLY = arg('only') ? arg('only').split(',') : null, run = n => !ONLY || ONLY.includes(n);
const fails = []; const ok = (c, t) => { console.log((c ? 'PASS ' : 'FAIL ') + t); if (!c) fails.push(t) };

// K0, the modified Bessel function of the second kind (Abramowitz and Stegun 9.8.5 and 9.8.6)
function K0(x) {
  if (x <= 2) { const t = x / 2, t2 = t * t, u = x / 3.75, u2 = u * u;
    const I0 = 1 + u2 * (3.5156229 + u2 * (3.0899424 + u2 * (1.2067492 + u2 * (.2659732 + u2 * (.0360768 + u2 * .0045813)))));
    return -Math.log(t) * I0 + (-.57721566 + t2 * (.4227842 + t2 * (.23069756 + t2 * (.0348859 + t2 * (.00262698 + t2 * (.0001075 + t2 * .0000074)))))) }
  const z = 2 / x; return Math.exp(-x) / Math.sqrt(x) * (1.25331414 + z * (-.07832358 + z * (.02189568 + z * (-.01062446 + z * (.00587872 + z * (-.0025154 + z * .00053208))))));
}
// isotherm sizes of a field f(x, xi) (x across >= 0, xi along, + ahead): half-width and how far behind the arc it reaches
function iso(f, level) {
  let w = 0, back = 0;
  for (let xi = -40; xi <= 10; xi += .1) for (let x = 0; x <= 15; x += .05) { if (f(x, xi) >= level) { if (x > w) w = x; if (-xi > back) back = -xi } }
  return { w, back };
}

if (run('rosenthal')) {
  const k = 30, cp = 650, rho = 7.8e-6, t = 6.35, Q = 1500, v = 4, T0 = 293;
  const props = Object.assign({}, W.STEEL, { T: [200, 4200], cp: [cp, cp], k: [k, k], L: 0, Ts: 9000, Tl: 9001, kLiq: 1 });
  const a = k * 1e-3 / (rho * cp), q = Q / (2 * Math.PI * k * 1e-3 * t), m = v / (2 * a);
  const ros = (x, xi) => { const r = Math.max(.05, Math.hypot(x, xi)); return q * Math.exp(-m * xi) * K0(m * r) };
  for (const det of [arg('detail') || 'medium', 'low']) {
    const S = W.create({ detail: det, joint: 'plate', t, losses: false, props, behind: 45, ahead: 15, xf: 12, xmax: 70, T0 });
    let y = 0; const dt = 1 / 60; for (let s = 0; s < 22 * 60; s++) { y += v * dt; S.step(dt, { x: 0, y, Q, r: .5, line: true }) }
    // the plate's depth-average at a point (line source: every layer the same in the ideal; average them)
    const sim = (x, xi) => { let s = 0; for (let kk = 0; kk < S.nz; kk++) s += S.Tat(x, y + xi, kk); return s / S.nz - T0 };
    for (const lv of [500, 900]) {
      const A = iso(ros, lv), B = iso(sim, lv), ew = Math.abs(B.w - A.w) / A.w, eb = Math.abs(B.back - A.back) / A.back;
      ok(ew < .15 && eb < .15, `rosenthal (${det}): the ${lv} K isotherm, half-width ${B.w.toFixed(2)} mm (Rosenthal ${A.w.toFixed(2)}), behind the arc ${B.back.toFixed(1)} mm (Rosenthal ${A.back.toFixed(1)})`);
    }
  }
}

if (run('energy')) {
  const S = W.create({ detail: arg('detail') || 'medium', joint: 'vee', T0: 393 });
  const E0 = S.energy(); S.Q = 0; S.lost = 0; S.inEdge = 0; S.evapE = 0; S.fume = 0; const dt = 1 / 60;
  for (let s = 0; s < 120; s++) S.step(dt, { x: 0, y: 0, Q: 1700, r: 1.2 });   // a still arc for 2 s (the window doesn't move)
  const E1 = S.energy(), want = S.Q + S.inEdge - S.lost - S.evapE, err = Math.abs((E1 - E0) - want) / S.Q;
  let Tm = 0; for (let i = 0; i < S.T.length; i++) Tm = Math.max(Tm, S.T[i]);
  ok(err < .005, `energy: heat in the window changed ${(E1 - E0).toFixed(1)} J; arc ${S.Q.toFixed(1)} J + edges ${S.inEdge.toFixed(1)} J - air and radiation ${S.lost.toFixed(1)} J - iron boiled off ${S.evapE.toFixed(1)} J (${(S.fume * 1e6).toFixed(1)} mg of fume) = ${want.toFixed(1)} J (off by ${(err * 100).toFixed(3)}%); hottest ${(Tm - 273).toFixed(0)} C`);
}

if (run('pool')) {
  // a root at 1500 W into the joint, 2.5 mm/s: the pool's surface must peak where real stick pools do (about 2,300 to 2,800 K, held there by
  // iron boiling off), and the iron boiled off must be a few mg a second (the iron share of a stick rod's measured fume)
  const S = W.create({ detail: arg('detail') || 'medium', joint: 'vee', T0: 393 }); let y = 0, f0 = 0; const dt = 1 / 60;
  for (let s = 0; s < 240; s++) { y += 2.5 * dt; S.step(dt, { x: 0, y, Q: 1500, r: 1.6 }); if (s === 119) f0 = S.fume }
  let Tm = 0; for (let i = 0; i < S.T.length; i++) Tm = Math.max(Tm, S.T[i]); const mg = (S.fume - f0) * 1e6 / 2;
  ok(Tm > 2300 && Tm < 2800 && mg > 1 && mg < 10, `pool: a moving root's hottest steel ${Tm.toFixed(0)} K (real stick pools about 2,300 to 2,800), iron boiled off ${mg.toFixed(1)} mg a second (a few)`);
}

if (run('time')) {
  for (const det of ['low', 'medium', 'high', 'ultra']) {
    const S = W.create({ detail: det, joint: 'vee' }); let y = 0; const dt = 1 / 60, n = det === 'ultra' ? 20 : 60;
    for (let s = 0; s < 10; s++) { y += 4 * dt; S.step(dt, { x: 0, y, Q: 1700, r: 1.2 }) }
    const t0 = process.hrtime.bigint(); for (let s = 0; s < n; s++) { y += 4 * dt; S.step(dt, { x: 0, y, Q: 1700, r: 1.2 }) }
    const ms = Number(process.hrtime.bigint() - t0) / 1e6 / n;
    console.log(`time: ${det}, ${S.nx} x ${S.ny} columns x ${S.nz} layers (${S.nx * S.ny * S.nz} cells): ${ms.toFixed(2)} ms a step`);
  }
}
console.log(fails.length ? 'FAILED ' + JSON.stringify(fails) : 'ALL PASS []'); process.exit(fails.length ? 1 : 0);
