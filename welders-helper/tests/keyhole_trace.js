// M5's keyhole (research/weldphys_design.md): runs the engine's root with a steady hand and prints, every half second, the gap's centre line
// from 3 mm behind the rod's tip to 3 mm ahead (the metal's thickness there, ~ where its top is liquid), where the arc's root sits, and the
// arc's share over an opening (S.through; a keyhole the core's size gives about 0.45).
//   node tests/keyhole_trace.js [--amps=90] [--v=4] [--arc=1.6] [--secs=3] [--lean=15] [--tipz=2.6] (hold the tip at that height, the
//   coating riding the bevels, instead of holding the arc's length) [--o={"bridge":true}] (engine options, JSON) [--ro={"rootJump":.2}] (rod options, JSON)
//   [--kliq=2.5] (the liquid's raised conductivity, STEEL.kLiq) [--melt] (round 3: also each land edge's melt line, the furthest ahead of the
//   tip its top is over the melting range's middle (top) and its bottom too (through), and the front of the metal in the gap's centre)
const path = require('path'), W = require(path.join(__dirname, '..', 'concepts', 'site', 'play', 'weldphys.js'));
const arg = (k, d) => { const a = process.argv.find(x => x.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d };
const amps = +arg('amps', 90), v = +arg('v', 4), arcL = +arg('arc', 1.6), secs = +arg('secs', 3), tipz = arg('tipz', null);
const kliq = arg('kliq', null), props = kliq == null ? undefined : Object.assign({}, W.STEEL, { kLiq: +kliq });
const S = W.create(Object.assign({ detail: 'medium', joint: 'vee', T0: 293, gap: 2, land: 1.6 }, props ? { props } : {}, JSON.parse(arg('o', '{}'))));
const R = W.rod(S, '6010-1/8', { amps, dig: .3 }, Object.assign({ seed: 5 }, JSON.parse(arg('ro', '{}'))));
const th = +arg('lean', 15) * Math.PI / 180, d = [0, -Math.sin(th), -Math.cos(th)], dt = 1 / 60; let y = 0, t = 0, tz = arcL;
let i0 = 0, b = 1e9; for (let i = 0; i < S.nx; i++) if (Math.abs(S.xc[i]) < b) { b = Math.abs(S.xc[i]); i0 = i }
const near = x => { let k = 0, bb = 1e9; for (let i = 0; i < S.nx; i++) if (Math.abs(S.xc[i] - x) < bb) { bb = Math.abs(S.xc[i] - x); k = i } return k };
const Tm = (W.STEEL.Ts + W.STEEL.Tl) / 2, half = 1 + S.dx / 2, eL = near(-half), eR = near(half), melt = process.argv.includes('--melt');
// the furthest row ahead of the tip (within 6 mm) where test(c) holds, as mm ahead of the tip ('-' if none within 3 mm behind)
const lead = (y, i, test) => { for (let yy = y + 6; yy >= y - 3; yy -= S.dy) { const j = Math.floor((yy - S.Y0) / S.dy), c = j * S.nx + i; if (j >= 0 && j < S.ny && test(c)) return (yy - y).toFixed(2) } return '-' };
const top = c => S.zt[c] - S.zb[c] > 1e-9 && S.T[c * S.nz + S.nz - 1] >= Tm, thru = c => S.zt[c] - S.zb[c] > 1e-9 && S.T[c * S.nz] >= Tm, filled = c => S.zt[c] - S.zb[c] > 1e-9;
while (t < secs) { y += v * dt; t += dt;
  if (t >= .1) { if (R.state === 'arc') tz += .25 * (arcL - R.La); else if (R.state === 'short' || R.state === 'stuck') tz += .08; else tz -= .1; tz = Math.max(0, Math.min(12, tz)) }
  if (tipz != null && t >= .1) tz = +tipz; const tip = t < .1 ? [1.2, y, 1.5] : [0, y, tz];
  R.step(dt, { h: [tip[0] - d[0] * R.L, tip[1] - d[1] * R.L, tip[2] - d[2] * R.L], d, g: [0, 0, -1] });
  if (Math.round(t * 60) % 30 === 0) { let s = ''; for (let yy = y - 3; yy <= y + 3.01; yy += .5) { const j = Math.floor((yy - S.Y0) / S.dy), c = j * S.nx + i0, liq = S.T[c * S.nz + S.nz - 1] >= 1773; s += ` ${(yy - y).toFixed(1)}:${(S.zt[c] - S.zb[c]).toFixed(1)}${liq ? '~' : ''}` }
    console.log(`${t.toFixed(1)} s ${R.state}, tip z ${R.tip[2].toFixed(2)}, arc's root ${R.root ? (R.root[1] - y).toFixed(2) + ' along, z ' + R.root[2].toFixed(2) : '-'} |${s} | through the root ${(R.pk0 || 0).toFixed(3)}, dripped ${S.dripV.toFixed(1)} mm3`);
    if (melt) console.log(`      melt line ahead of the tip: left top ${lead(y, eL, top)} through ${lead(y, eL, thru)}, right top ${lead(y, eR, top)} through ${lead(y, eR, thru)}; the gap's metal reaches ${lead(y, i0, filled)}`) } }
