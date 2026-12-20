// The twin's step 8, the full root round the pipe (research/weldphys_design.md, "Step 8"). Job 1, gravity by clock: the same steady hand
// run at fixed places on a level (5G) pipe, travelling downhill, to see the pool behave by position (flat on top, running ahead down the
// side, hanging underneath). Gravity in the window frame at clock angle th (0 at 12, 90 degrees at 3): [0, sin th, -cos th].
//   node tests/full_root.js                                  the hand at 12, 2, 3, 4, 5 and 6 o'clock
//   node tests/full_root.js --check                          job 1's checks: the pool by its place (top, side, underneath)
//   node tests/full_root.js --check2                         job 2's checks: a welder round the pipe (play/pipewelder.js); --round to watch one
//   node tests/full_root.js --at=0,3,6 --amps=90 --v=2.5 --arc=1.6 --lean=15 --secs=10 --rod=6010-1/8 --detail=low
// Prints per place: the metal run ahead into the open gap (its height at the gap's centre 2 to 5 mm ahead of the tip, mean and most),
// the pool's front and tail along the joint from the rod's tip (mm, the furthest liquid either way, averaged over the
// run's second half), its width, how far it runs ahead of the arc's root, the root's inside bead (mm proud of the inside surface at the
// gap's centre, frozen rows 8 to 20 mm behind the arc, plus its least) and the outside's height there, metal dripped, and the inspector.
const path = require('path'), W = require(path.join(__dirname, '..', 'concepts', 'site', 'play', 'weldphys.js'));
const arg = (k, d) => { const a = process.argv.find(x => x.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d };
const gAt = c => { const th = c * Math.PI / 6; return [0, Math.sin(th), -Math.cos(th)] };
function run(o) {
  o = Object.assign({ detail: 'low', amps: 90, v: 2.5, arc: 1.6, secs: 10, rod: '6010-1/8', gap: 2, land: 1.6, lean: 15, at: 0 }, o);
  const S = W.create({ detail: o.detail, joint: 'vee', T0: 293, gap: o.gap, land: o.land }), R = W.rod(S, o.rod, { amps: o.amps, dig: .3 }, { seed: 5 });
  const th = o.lean * Math.PI / 180, d = [0, -Math.sin(th), -Math.cos(th)], dt = 1 / 60, g = gAt(o.at), Tl = W.STEEL.Tl;
  let i0 = 0, b = 1e9; for (let i = 0; i < S.nx; i++) if (Math.abs(S.xc[i]) < b) { b = Math.abs(S.xc[i]); i0 = i }
  let y = 0, t = 0, tz = o.arc, on = 0, n = 0; const acc = { k: 0, front: 0, tail: 0, width: 0, ahead: 0, run: 0, runMax: 0, rn: 0 };
  while (t < o.secs) { y += o.v * dt; t += dt;
    if (t >= .1) { if (R.state === 'arc') tz += .25 * (o.arc - R.La); else if (R.state === 'short' || R.state === 'stuck') tz += .08; else tz -= .1; tz = Math.max(0, Math.min(12, tz)) }
    const tip = t < .1 ? [1.2, y, 1.5] : [0, y, tz]; R.step(dt, { h: [tip[0] - d[0] * R.L, tip[1] - d[1] * R.L, tip[2] - d[2] * R.L], d, g }); n++; if (R.state === 'arc') on++;
    if (t > o.secs / 2) { let fr = -1e9, tl = 1e9, wd = 0;
      for (let j = 0; j < S.ny; j++) { let xa = 1e9, xb = -1e9; for (let i = 0; i < S.nx; i++) { const c = j * S.nx + i; if (Math.abs(S.xc[i]) > 8 || S.zt[c] - S.zb[c] <= 1e-6 || S.T[c * S.nz + S.nz - 1] < Tl) continue;
          xa = Math.min(xa, S.xc[i]); xb = Math.max(xb, S.xc[i]) }
        if (xb >= xa) { const yy = S.yOfRow(j) - y; fr = Math.max(fr, yy); tl = Math.min(tl, yy); wd = Math.max(wd, xb - xa + S.dx) } }
      { let sr = 0, kr = 0; for (let yy = y + 2; yy <= y + 5.01; yy += S.dy) { const j = Math.floor((yy - S.Y0) / S.dy); if (j < 0 || j >= S.ny) continue; sr += S.zt[j * S.nx + i0]; kr++ }
        if (kr) { acc.run += sr / kr; acc.runMax = Math.max(acc.runMax, sr / kr); acc.rn++ } }
      if (fr > -1e9) { acc.k++; acc.front += fr; acc.tail += tl; acc.width += wd; acc.ahead += fr - (R.root ? R.root[1] - y : 0) } } }
  // the root's inside and outside at the gap's centre, frozen rows 8 to 20 mm behind the tip
  let sIn = 0, mIn = 1e9, sOut = 0, k = 0; for (let j = 0; j < S.ny; j++) { const yy = S.yOfRow(j) - y; if (yy < -20 || yy > -8) continue; const c = j * S.nx + i0;
    sIn += -S.zb[c]; mIn = Math.min(mIn, -S.zb[c]); sOut += S.zt[c]; k++ }
  const a = acc.k || 1;
  if (process.argv.includes('--trace')) for (const xq of [0, 1.5, 2.5]) { let k2 = 0, bb = 1e9; for (let i = 0; i < S.nx; i++) if (Math.abs(S.xc[i] - xq) < bb) { bb = Math.abs(S.xc[i] - xq); k2 = i }
    let s = ''; for (let yy = y - 7; yy <= y + 5.01; yy += .5) { const j = Math.floor((yy - S.Y0) / S.dy), c = j * S.nx + k2, T = S.T[c * S.nz + S.nz - 1]; s += ` ${(yy - y).toFixed(1)}:${S.zt[c].toFixed(1)}${T >= Tl ? '~' : T >= 1500 ? '+' : ''}` }
    console.log(`   x ${S.xc[k2].toFixed(2)} top (~ liquid, + wets):${s}`) }
  return { o, front: acc.front / a, tail: acc.tail / a, width: acc.width / a, ahead: acc.ahead / a, run: acc.run / (acc.rn || 1), runMax: acc.runMax, inside: k ? sIn / k : NaN, insideMin: mIn, outside: k ? sOut / k : NaN, drip: S.dripV, f: S.inspect(4, y - 10), on: on / n };
}
const hr = c => { const h = Math.floor(c), m = Math.round((c - h) * 60); return `${h === 0 ? 12 : h}:${String(m).padStart(2, '0')}` };
const show = r => { const f = r.f, m = v => v.toFixed(2);
  console.log(`${hr(r.o.at).padStart(5)}  pool ${m(r.front)} ahead of the tip to ${m(-r.tail)} behind, ${m(r.width)} wide, ${m(r.ahead)} ahead of the arc's root | metal in the gap 2 to 5 mm ahead ${m(r.run)} high (most ${m(r.runMax)}) | inside bead ${m(r.inside)} proud (least ${m(r.insideMin)}), outside at ${m(r.outside)} | dripped ${r.drip.toFixed(1)} mm3 | ` +
    `burn-through ${f.burn.toFixed(1)}, root not fused ${f.rootL.toFixed(1)}/${f.rootR.toFixed(1)}, cold lap ${f.cold.toFixed(1)}, undercut ${f.uc.toFixed(1)}, sag max ${f.sagMax.toFixed(2)} | arc on ${(100 * r.on).toFixed(0)}%`) };
const base = { amps: +arg('amps', 90), v: +arg('v', 2.5), arc: +arg('arc', 1.6), lean: +arg('lean', 15), secs: +arg('secs', 10), rod: arg('rod', '6010-1/8'), detail: arg('detail', 'low'), gap: +arg('gap', 2) };
// job 2: a welder down one side, 12 to 6 (play/pipewelder.js). --round [--c0=0 --c1=6 --amps=130 --v=4.5 --push=.6 --drop=10 --detail=low]
function round(po) {
  const P = require(path.join(__dirname, '..', 'concepts', 'site', 'play', 'pipewelder.js'));
  const S = W.create({ detail: po.detail || 'low', joint: 'vee', T0: 293, gap: 2, land: 1.6 }), me = P.create(W, S, po), dt = 1 / 60;
  const t0 = Date.now(); let n = 0; while (me.state !== 'done' || me.st < 1) { me.step(dt); n++; if (n > 60 * 400) break }
  const f = (a, b) => S.inspect(a, b), parts = [], ends = me.stops.filter(s => !s.end);
  let a = 4; for (const s of ends) { parts.push([a, s.y - 3]); a = s.y + 8 } parts.push([a, me.y - 10]);
  const sum = parts.map(([p, q]) => f(p, q)).reduce((A, B) => { const o = {}; for (const k of ['len', 'burn', 'rootL', 'rootR', 'cold', 'uc', 'ucIn']) o[k] = (A[k] || 0) + B[k]; o.sagMax = Math.max(A.sagMax || 0, B.sagMax); o.pores = (A.pores || 0) + B.pores; return o }, {});
  const tie = ends.map(s => f(s.y - 3, s.y + 8));
  return { me, S, sum, tie, whole: f(4, me.y - 10), wall: (Date.now() - t0) / 1000 };
}
const hrs = c => { const h = Math.floor(c + 1e-9), m = Math.round((c - h) * 60); return `${h === 0 ? 12 : h}:${String(m).padStart(2, '0')}` };
function showRound(r) { const me = r.me, m = v => v.toFixed(2);
  console.log(`${me.o.rod || '6010-5/32'} round the pipe, ${hrs(me.o.c0 || 0)} to ${hrs(me.o.c1 || 6)}: ${me.rods} rods, ${me.t.toFixed(1)} s, ${r.wall.toFixed(0)} s to run`);
  let last = -1; for (const l of me.log) { if (Math.floor(l.c * 2) === last) continue; last = Math.floor(l.c * 2);
    console.log(`  ${hrs(l.c).padStart(5)} rod ${l.rod} ${l.amps} A, drag ${l.lean.toFixed(0)}, arc ${m(l.La)} (aim ${m(l.aim)}), ${m(l.v)} mm/s | puddle ${m(l.w)} wide, gap metal ahead ${m(l.run)} | at ${hrs(l.cBehind)} the inside ${m(l.inside)} proud, outside ${m(l.outside)}`) }
  for (const s of me.stops) console.log(`  ${s.end ? 'finished' : 'rod out'} at ${hrs(s.c)} (${s.t.toFixed(1)} s)`); for (const s of me.starts) console.log(`  new rod struck at ${hrs(s.c)} (${s.t.toFixed(1)} s)`);
  const q = r.sum; console.log(`  inspector, ${q.len.toFixed(0)} mm (strike and tie-ins left out): burn-through ${q.burn.toFixed(1)}, root not fused ${q.rootL.toFixed(1)}/${q.rootR.toFixed(1)}, cold lap ${q.cold.toFixed(1)}, undercut ${q.uc.toFixed(1)}, inside ${q.ucIn.toFixed(1)}, sag max ${q.sagMax.toFixed(2)}, pores ${q.pores}`);
  const hours = []; for (let h = Math.floor(me.o.c0 || 0); h < (me.o.c1 || 6); h++) { const q = r.S.inspect(Math.max(4, me.yAt(h)), Math.min(me.y - 10, me.yAt(h + 1))); hours.push(`${hrs(h)} burn ${q.burn.toFixed(1)} unfused ${(q.rootL + q.rootR).toFixed(1)} cold ${q.cold.toFixed(1)} uc ${q.uc.toFixed(1)}`) }
  console.log('  by hour: ' + hours.join(' | '));
  r.tie.forEach((q, i) => console.log(`  tie-in ${i + 1}: burn-through ${q.burn.toFixed(1)}, root not fused ${q.rootL.toFixed(1)}/${q.rootR.toFixed(1)}, cold lap ${q.cold.toFixed(1)}, pores ${q.pores}`)) }
if (process.argv.includes('--round')) {
  const po = {}; for (const k of ['c0', 'c1', 'amps', 'v', 'push', 'drop', 'arc', 'kw', 'kr', 'stub', 'holdMax']) if (arg(k, null) != null) po[k] = +arg(k); if (arg('rod', null)) po.rod = arg('rod'); po.detail = arg('detail', 'low'); if (process.argv.includes('--stiff')) po.stiff = true;
  showRound(round(po)); process.exit(0);
}
if (process.argv.includes('--check2')) {
  // job 2's checks: a welder who changes his hand round the pipe lays a clean side; the 12 o'clock hand carried down doesn't
  const good = round({}), stiff = round({ stiff: true }), chg = round({ stub: 170 }); [good, stiff, chg].forEach(showRound);
  let bad = 0; const ok = (c, msg) => { console.log(`${c ? 'PASS' : 'FAIL'}  ${msg}`); if (!c) bad++ }, m = v => v.toFixed(2), q = good.sum, s2 = stiff.sum;
  const vAt = (r, c) => { let b = null; for (const l of r.me.log) if (!b || Math.abs(l.c - c) < Math.abs(b.c - c)) b = l; return b.v };
  ok(q.burn < .5 && q.rootL + q.rootR < 1 && q.cold < 1 && q.pores === 0, `the welder lays a clean side, 12 to 6 (burn-through ${m(q.burn)}, unfused ${m(q.rootL + q.rootR)}, cold lap ${m(q.cold)}, pores ${q.pores})`);
  ok(s2.cold >= q.cold + 2, `the 12 o'clock hand carried down leaves cold lap (${m(s2.cold)} mm against ${m(q.cold)})`);
  const v12 = vAt(good, .5), v3 = vAt(good, 3), v55 = vAt(good, 5.5);
  ok(v3 > v12 + .5 && v55 < v3 - .5, `he carries more speed down the side and less underneath (${m(v12)} mm/s at 12:30, ${m(v3)} at 3, ${m(v55)} at 5:30)`);
  const amps = [130, ...good.me.calls.map(k => k.amps)];
  ok(amps[0] === 130 && amps[amps.length - 1] === 120 && amps.every((a, i) => !i || amps[i - 1] - a === 2), `he calls the amps down by twos for the bottom (${amps.join(', ')}; from ${hrs(good.me.calls[0].c)} to ${hrs(good.me.calls[good.me.calls.length - 1].c)})`);
  ok(chg.me.rods === 2 && chg.tie[0].burn < .5 && chg.tie[0].rootL + chg.tie[0].rootR < 1, `a rod change at ${hrs(chg.me.stops[0].c)} ties in fused (tie-in cold lap ${m(chg.tie[0].cold)}, pores ${chg.tie[0].pores}: step 8 job 4's)`);
  console.log(bad ? `${bad} FAILED` : 'all pass'); process.exit(bad ? 1 : 0);
}
if (process.argv.includes('--check')) {
  // job 1's checks: the pool behaves by its place on the pipe. Hands: good (the game's 5/32 at 130 A, 4.5 mm/s), hot and slow (1/8 at 125 A,
  // 1.5 mm/s), slow (5/32 at 130 A, 3 mm/s)
  const G = { rod: '6010-5/32', amps: 130, v: 4.5, secs: 8 }, H = { rod: '6010-1/8', amps: 125, v: 1.5, secs: 12 }, L = { rod: '6010-5/32', amps: 130, v: 3, secs: 8 };
  const at = (h, c) => { const r = run(Object.assign({}, base, h, { at: c })); show(r); return r };
  const g12 = at(G, 0), g3 = at(G, 3), g6 = at(G, 6), h12 = at(H, 0), h6 = at(H, 6), l12 = at(L, 0), l3 = at(L, 3);
  let bad = 0; const ok = (c, msg) => { console.log(`${c ? 'PASS' : 'FAIL'}  ${msg}`); if (!c) bad++ }, m = v => v.toFixed(2);
  ok(h12.drip > 50 && h6.drip < 1, `on top too hot drips through the root (${h12.drip.toFixed(0)} mm3 at 12), underneath it doesn't (${h6.drip.toFixed(0)} at 6)`);
  ok(g3.run > g12.run + .3 && l3.run > l12.run + .5, `down the side the metal runs ahead into the gap: good hand ${m(g12.run)} at 12, ${m(g3.run)} at 3; slow ${m(l12.run)} at 12, ${m(l3.run)} at 3`);
  ok(l3.run - l12.run > g3.run - g12.run, `slower runs further ahead at 3 (${m(l3.run - l12.run)} against ${m(g3.run - g12.run)} more than at 12)`);
  ok(g6.inside < 0 && g6.inside < g12.inside - .3, `underneath the root's inside sucks back: ${m(g12.inside)} proud at 12, ${m(g6.inside)} at 6`);
  ok(h6.inside < -.8 && h6.outside > h12.outside + 1, `too hot underneath sucks back deeper (${m(h6.inside)}) and the outside hangs (${m(h6.outside)} against ${m(h12.outside)} at 12)`);
  ok([g12, g3, g6].every(r => r.f.burn < .5 && r.f.rootL < 1 && r.f.rootR < 1 && r.f.cold < 1), `the good hand fuses clean at 12, 3 and 6 (no burn-through, root faces fused, no cold lap)`);
  console.log(bad ? `${bad} FAILED` : 'all pass'); process.exit(bad ? 1 : 0);
}
console.log(`${base.rod} at ${base.amps} A, ${base.v} mm/s, arc ${base.arc} mm, ${base.lean} degrees drag, ${base.detail}`);
for (const c of arg('at', '0,2,3,4,5,6').split(',').map(Number)) show(run(Object.assign({}, base, { at: c })));
