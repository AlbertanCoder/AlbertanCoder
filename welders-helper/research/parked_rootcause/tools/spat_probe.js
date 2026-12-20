// scratch: where the engine's stuck spatter rests (soft splat vs loose ball; on the bevel walls, in the root, on the plate)
const path = require('path'), W = require(path.join(process.argv[2], 'concepts', 'site', 'play', 'weldphys.js'));
const S = W.create({ detail: 'medium', joint: 'vee', T0: 293, gap: 2, land: 1.6 });
const R = W.rod(S, '6010-1/8', { amps: 90, dig: .3 }, { seed: 5 });
const th = 15 * Math.PI / 180, d = [0, -Math.sin(th), -Math.cos(th)], dt = 1 / 60; let y = 0, t = 0, tz = 1.6;
while (t < 4) { y += 2.5 * dt; t += dt;
  if (t >= .1) { if (R.state === 'arc') tz += .25 * (1.6 - R.La); else if (R.state === 'short' || R.state === 'stuck') tz += .08; else tz -= .1; tz = Math.max(0, Math.min(12, tz)) }
  const tip = t < .1 ? [1.2, y, 1.5] : [0, y, tz];
  R.step(dt, { h: [tip[0] - d[0] * R.L, tip[1] - d[1] * R.L, tip[2] - d[2] * R.L], d, g: [0, 0, -1] }) }
const L = S.stuck, half = 1 + 4.75 * Math.tan(Math.PI / 6);   // groove half-width at the top
const cnt = { looseWall: 0, softWall: 0, looseFloor: 0, softFloor: 0, loosePlate: 0, softPlate: 0 }; const rs = [];
for (const k of L) { const ax = Math.abs(k.p[0]), where = ax < 1.6 ? 'Floor' : ax <= half ? 'Wall' : 'Plate'; cnt[(k.loose ? 'loose' : 'soft') + where]++; rs.push(k.r) }
rs.sort((a, b) => a - b);
console.log('stuck', L.length, JSON.stringify(cnt), 'median r', rs.length ? rs[rs.length >> 1].toFixed(3) : '-', 'acc', JSON.stringify(S.spkAcc, (k, v) => typeof v === 'number' ? +v.toExponential(2) : v), 'weld mm', y.toFixed(1));
