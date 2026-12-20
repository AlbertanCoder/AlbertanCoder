// M8 (slag, cooling and defects; research/digital_twin_plan.md): runs the lab's root (the same steady hand as lab/weld.html) and prints the
// bead behind the rod's tip, every mm back to the window's end: the top's temperature on the gap's centre line and at each toe, the hottest it
// got, the slag's thickness on top (um) and its surface's temperature (K), and the bead's height over the land. Light work, no pictures.
//   node tests/m8_trace.js [--amps=90] [--v=2.5] [--arc=1.6] [--secs=8] [--drag=15] [--detail=medium] [--rod=6010-1/8]
const path = require('path'), W = require(path.join(__dirname, '..', 'concepts', 'site', 'play', 'weldphys.js'));
const arg = (k, d) => { const a = process.argv.find(x => x.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d };
const amps = +arg('amps', 90), v = +arg('v', 2.5), arcL = +arg('arc', 1.6), secs = +arg('secs', 8);
const S = W.create({ detail: arg('detail', 'medium'), joint: 'vee', T0: 293, gap: 2, land: 1.6 });
const R = W.rod(S, arg('rod', '6010-1/8'), { amps, dig: .3 }, { seed: 5 });
const th = +arg('drag', 15) * Math.PI / 180, d = [0, -Math.sin(th), -Math.cos(th)], dt = 1 / 60; let y = 0, t = 0, tz = arcL;
while (t < secs) { y += v * dt; t += dt;
  if (t >= .1) { if (R.state === 'arc') tz += .25 * (arcL - R.La); else if (R.state === 'short' || R.state === 'stuck') tz += .08; else tz -= .1; tz = Math.max(0, Math.min(12, tz)) }
  const tip = t < .1 ? [1.2, y, 1.5] : [0, y, tz];
  R.step(dt, { h: [tip[0] - d[0] * R.L, tip[1] - d[1] * R.L, tip[2] - d[2] * R.L], d, g: [0, 0, -1] }) }
const near = x => { let k = 0, b = 1e9; for (let i = 0; i < S.nx; i++) if (Math.abs(S.xc[i] - x) < b) { b = Math.abs(S.xc[i] - x); k = i } return k };
const i0 = near(0), ty = R.tip ? R.tip[1] : y, top = c => S.T[c * S.nz + S.nz - 1], tmx = c => S.Tmax[c * S.nz + S.nz - 1];
// each toe: the outermost column (within 6 mm) whose top ever melted, on that row
const toe = (j, sgn) => { let k = -1; for (let i = 0; i < S.nx; i++) { const x = S.xc[i]; if (x * sgn <= 0 || Math.abs(x) > 6) continue; if (tmx(j * S.nx + i) >= W.STEEL.Ts && (k < 0 || Math.abs(x) > Math.abs(S.xc[k]))) k = i } return k };
console.log(`${amps} A, ${v} mm/s, ${secs} s: ${R.state}, tip at ${ty.toFixed(1)} mm, rod ${R.L.toFixed(0)} mm. Behind the tip (mm): centre top T (K), its peak, slag (um), slag's surface (K), height over the land (mm); each toe's x, T, slag (um)`);
for (let back = 0; back <= 24; back += 1) {
  const yy = ty - back, j = Math.floor((yy - S.Y0) / S.dy); if (j < 0 || j >= S.ny) continue; const c = j * S.nx + i0;
  const sl = S.sl[c] / (S.wx[i0] * S.dy) * 1000, h = S.zt[c] - S.o.land, tl = toe(j, -1), tr = toe(j, 1);
  const ts = k => k < 0 ? '-' : `${S.xc[k].toFixed(1)}:${top(j * S.nx + k).toFixed(0)}:${(S.sl[j * S.nx + k] / (S.wx[k] * S.dy) * 1000).toFixed(0)}`;
  console.log(`${String(back).padStart(3)}  ${top(c).toFixed(0).padStart(5)}  ${tmx(c).toFixed(0).padStart(5)}  ${sl.toFixed(0).padStart(4)}  ${(S.Tsl ? S.Tsl[c] : 0).toFixed(0).padStart(5)}  ${h.toFixed(2).padStart(5)}   toes ${ts(tl)} ${ts(tr)}`) }
