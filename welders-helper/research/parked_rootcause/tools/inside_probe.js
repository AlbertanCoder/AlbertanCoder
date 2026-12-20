// scratch: the root's inside bead (-zb at the centre) and its top's shape behind the arc, by travel speed
const path = require('path'), W = require(path.join(process.argv[2], 'concepts', 'site', 'play', 'weldphys.js'));
const v = +process.argv[3], amps = +(process.argv[4] || 90), secs = 4.5;
const S = W.create({ detail: 'medium', joint: 'vee', T0: 293, gap: 2, land: 1.6 });
const R = W.rod(S, '6010-1/8', { amps, dig: .3 }, { seed: 5 });
const th = 15 * Math.PI / 180, d = [0, -Math.sin(th), -Math.cos(th)], dt = 1 / 60; let y = 0, t = 0, tz = 1.6;
while (t < secs) { y += v * dt; t += dt;
  if (t >= .1) { if (R.state === 'arc') tz += .25 * (1.6 - R.La); else if (R.state === 'short' || R.state === 'stuck') tz += .08; else tz -= .1; tz = Math.max(0, Math.min(12, tz)) }
  const tip = t < .1 ? [1.2, y, 1.5] : [0, y, tz];
  R.step(dt, { h: [tip[0] - d[0] * R.L, tip[1] - d[1] * R.L, tip[2] - d[2] * R.L], d, g: [0, 0, -1] }) }
const near = x => { let k = 0, bb = 1e9; for (let i = 0; i < S.nx; i++) if (Math.abs(S.xc[i] - x) < bb) { bb = Math.abs(S.xc[i] - x); k = i } return k };
const i0 = near(0), iL = near(-1.75), iR = near(1.75); let out = [];
for (const back of [2, 4, 6, 8]) { const yy = y - back, j = Math.floor((yy - S.Y0) / S.dy); if (j < 0) continue; const c = j * S.nx + i0;
  const liq = S.T[c * S.nz] >= 1773 ? '~' : '';
  out.push(`${back} mm back: inside ${(-S.zb[c]).toFixed(2)}${liq} top ${S.zt[c].toFixed(2)} (at +-1.75: ${S.zt[j * S.nx + iL].toFixed(2)}, ${S.zt[j * S.nx + iR].toFixed(2)})`) }
console.log(`v ${v} mm/s, ${amps} A:`, out.join(' | '));
