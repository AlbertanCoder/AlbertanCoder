// scratch: the root's inside bead (-zb at the centre) and its top's shape behind the arc, by travel speed
const path = require('path'), W = require(path.join(process.argv[2], 'concepts', 'site', 'play', 'weldphys.js'));
const v = +process.argv[3], amps = +(process.argv[4] || 90), secs = 4.5;
const S = W.create(Object.assign({ detail: 'medium', joint: 'vee', T0: 293, gap: 2, land: 1.6 }, JSON.parse(process.argv[5] || '{}')));
const R = W.rod(S, '6010-1/8', { amps, dig: .3 }, { seed: 5 });
const th = 15 * Math.PI / 180, d = [0, -Math.sin(th), -Math.cos(th)], dt = 1 / 60; let y = 0, t = 0, tz = 1.6;
while (t < secs) { y += v * dt; t += dt;
  if (t >= .1) { if (R.state === 'arc') tz += .25 * (1.6 - R.La); else if (R.state === 'short' || R.state === 'stuck') tz += .08; else tz -= .1; tz = Math.max(0, Math.min(12, tz)) }
  const tip = t < .1 ? [1.2, y, 1.5] : [0, y, tz];
  R.step(dt, { h: [tip[0] - d[0] * R.L, tip[1] - d[1] * R.L, tip[2] - d[2] * R.L], d, g: [0, 0, -1] }) }
const near = x => { let k = 0, bb = 1e9; for (let i = 0; i < S.nx; i++) if (Math.abs(S.xc[i] - x) < bb) { bb = Math.abs(S.xc[i] - x); k = i } return k };; let out = [];
const tops = [], bots = [], xsx = [-4,-3,-2.5,-2,-1.5,-1.25,-1,-.75,-.5,0,.5,.75,1,1.25,1.5,2,2.5,3,4];
{ const yy = y - 6, j = Math.floor((yy - S.Y0) / S.dy); for (const x of xsx) { const c = j * S.nx + near(x), orig = Math.abs(x) <= 1 ? 0 : Math.min(6.35, 1.6 + (Math.abs(x) - 1) / Math.tan(Math.PI / 6)); out.push(x + ": melted to " + (S.mlow[c] > 1e8 ? "never" : S.mlow[c].toFixed(2)) + " base " + S.base[c].toFixed(2) + ", top " + S.zt[c].toFixed(2) + " (steel was " + orig.toFixed(2) + "), bottom " + S.zb[c].toFixed(2)) } }


console.log(`v ${v} mm/s, ${amps} A:`, out.join(' | '));
