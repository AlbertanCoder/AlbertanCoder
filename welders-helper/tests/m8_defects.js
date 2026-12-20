// M8: what the engine's inspector (S.inspect) finds in a root run by a steady hand, for a few hands at once.
//   node tests/m8_defects.js                      the standard set (good, cold and fast, hot and slow, long arc, hot and fast)
//   node tests/m8_defects.js --amps=90 --v=2.5 --arc=1.6 --secs=10 --rod=6010-1/8 --gap=2 --detail=low
// Judged from 4 mm (past the strike) to 10 mm behind the arc (the pool and its tail are still to freeze).
const W = require('../concepts/site/play/weldphys.js');
const arg = (k, d) => { const a = process.argv.find(s => s.startsWith('--' + k + '=')); return a ? a.split('=')[1] : d };
function run(o) {
  o = Object.assign({ detail: 'low', amps: 90, v: 2.5, arc: 1.6, secs: 0, rod: '6010-1/8', gap: 2, g: [0, 0, -1], lean: 15 }, o);
  const S = W.create({ detail: o.detail, joint: 'vee', T0: 293, gap: o.gap, land: 1.6 }), R = W.rod(S, o.rod, { amps: o.amps, dig: .3 }, { seed: 5 });
  if (!o.secs) o.secs = Math.max(10, 30 / o.v);
  const th = o.lean * Math.PI / 180, d = [0, -Math.sin(th), -Math.cos(th)], dt = 1 / 60; let y = 0, t = 0, tz = Math.min(o.arc, 3), on = 0, n = 0;
  while (t < o.secs) { y += o.v * dt; t += dt;
    const aim = o.arc <= 3 ? o.arc : Math.min(o.arc, 3 + (o.arc - 3) * Math.max(0, t - .1) / 1.5);
    if (t >= .1) { if (R.state === 'arc') tz += .25 * (aim - R.La); else if (R.state === 'short' || R.state === 'stuck') tz += .08; else tz -= .1; tz = Math.max(0, Math.min(12, tz)) }
    const tip = t < .1 ? [1.2, y, 1.5] : [0, y, tz]; R.step(dt, { h: [tip[0] - d[0] * R.L, tip[1] - d[1] * R.L, tip[2] - d[2] * R.L], d, g: o.g }); n++; if (R.state === 'arc') on++ }
  return { f: S.inspect(4, y - 10), on: on / n, y };
}
const show = (nm, r) => { const f = r.f, m = v => v.toFixed(1);
  console.log(`${nm.padEnd(26)} ${m(f.len)} mm judged, arc on ${(100 * r.on).toFixed(0)}%: burn-through ${m(f.burn)} (holes ${m(f.holes)}, sag up to ${f.sagMax.toFixed(2)}), root not fused L ${m(f.rootL)} R ${m(f.rootR)}, cold lap ${m(f.cold)}, ` +
    `undercut ${m(f.uc)} (deepest ${f.ucMax.toFixed(2)}), inside ${m(f.ucIn)} (${f.ucInMax.toFixed(2)}), pores ${f.pores} (largest ${f.poreMax.toFixed(2)}), slag ${f.slag} (${f.slagV.toFixed(4)} mm3)`) };
if (process.argv.some(a => a.startsWith('--amps') || a.startsWith('--v=') || a.startsWith('--arc'))) {
  const o = { amps: +arg('amps', 90), v: +arg('v', 2.5), arc: +arg('arc', 1.6), secs: +arg('secs', 0), rod: arg('rod', '6010-1/8'), gap: +arg('gap', 2), detail: arg('detail', 'low') };
  show(`${o.amps} A ${o.v} mm/s arc ${o.arc}`, run(o));
} else {
  for (const [nm, o] of [['good (90 A, 2.5 mm/s)', {}], ['cold, fast (70 A, 5 mm/s)', { amps: 70, v: 5 }], ['hot, slow (125 A, 1.5 mm/s)', { amps: 125, v: 1.5 }],
    ['long arc (6 mm)', { arc: 6 }], ['hot, fast (125 A, 5 mm/s)', { amps: 125, v: 5 }], ['wide gap (4 mm)', { gap: 4 }]]) show(nm, run(o));
}
