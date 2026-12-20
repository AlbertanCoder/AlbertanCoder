// 9f: the root's cross-section behind the arc (research/weldphys_design.md, "9f"): a steady hand with the rod's coating riding the bevels
// (the tip held at --tipz) or holding the arc's length (--arc), then, at several distances behind the tip, the inside bead (how far the
// underside hangs below the inside surface at the gap's centre), the top there and at +-1.75 mm, the open share of the gap's centre line
// near the arc (the keyhole), holes left behind, drips, and the lands' fusion (lowest each land edge melted to).
//   node tests/root_section.js [--amps=90] [--v=2] [--secs=6] [--lean=15] [--tipz=2.8 | --arc=1.6] [--o={"jet":true,...}] [--ro={...}]
const path = require('path'), W = require(path.join(__dirname, '..', 'concepts', 'site', 'play', 'weldphys.js'));
const arg = (k, d) => { const a = process.argv.find(x => x.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d };
const amps = +arg('amps', 90), v = +arg('v', 2), secs = +arg('secs', 6), tipz = arg('tipz', null), arcL = +arg('arc', 1.6);
const S = W.create(Object.assign({ detail: 'medium', joint: 'vee', T0: 293, gap: 2, land: 1.6 }, JSON.parse(arg('o', '{}'))));
const R = W.rod(S, '6010-1/8', { amps, dig: .3 }, Object.assign({ seed: 5 }, JSON.parse(arg('ro', '{}'))));
const th = +arg('lean', 15) * Math.PI / 180, d = [0, -Math.sin(th), -Math.cos(th)], dt = 1 / 60; let y = 0, t = 0, tz = arcL, ks = 0, kn = 0;
const near = x => { let k = 0, bb = 1e9; for (let i = 0; i < S.nx; i++) if (Math.abs(S.xc[i] - x) < bb) { bb = Math.abs(S.xc[i] - x); k = i } return k };
const i0 = near(0), iL = near(-1.75), iR = near(1.75), eL = near(-1.1), eR = near(1.1);
while (t < secs) { y += v * dt; t += dt;
  if (t >= .1) { if (R.state === 'arc') tz += .25 * (arcL - R.La); else if (R.state === 'short' || R.state === 'stuck') tz += .08; else tz -= .1; tz = Math.max(0, Math.min(12, tz)) }
  if (tipz != null && t >= .1) tz = +tipz; const tip = t < .1 ? [1.2, y, 1.5] : [0, y, tz];
  R.step(dt, { h: [tip[0] - d[0] * R.L, tip[1] - d[1] * R.L, tip[2] - d[2] * R.L], d, g: [0, 0, -1] });
  if (t > 1.5) { kn++; ks += R.pk0 || 0 } }
const out = [];
for (const back of [3, 5, 7, 9]) { const yy = y - back, j = Math.floor((yy - S.Y0) / S.dy); if (j < 0) continue; const c = j * S.nx + i0;
  const liq = S.T[c * S.nz] >= 1773 ? '~' : '', open = S.zt[c] - S.zb[c] <= 1e-9;
  out.push(`${back} mm back: ${open ? 'OPEN' : `inside ${(-S.zb[c]).toFixed(2)}${liq} top ${S.zt[c].toFixed(2)}`} (+-1.75: ${S.zt[j * S.nx + iL].toFixed(2)}, ${S.zt[j * S.nx + iR].toFixed(2)}; land edges fused down to z ${fus(j, eL)}, ${fus(j, eR)})`) }
function fus(j, i) { const m = S.mlow[j * S.nx + i]; return m > 1e8 ? 'never' : m.toFixed(2) }
let holes = 0, rows = 0; for (let yy = y - 12; yy < y - 3; yy += S.dy) { const j = Math.floor((yy - S.Y0) / S.dy); if (j < 0) continue; rows++; if (S.zt[j * S.nx + i0] - S.zb[j * S.nx + i0] <= 1e-9) holes++ }
console.log(`${amps} A, ${v} mm/s, ${secs} s, lean ${arg('lean', 15)}: keyhole share (mean after 1.5 s) ${(ks / Math.max(1, kn)).toFixed(3)}, open rows 3-12 mm back ${holes}/${rows}, dripped ${S.dripV.toFixed(1)} mm3`);
console.log(out.join('\n'));
if (process.argv.includes('--line')) { let s = ''; for (let back = 1; back <= 10.01; back += .5) { const j = Math.floor((y - back - S.Y0) / S.dy), c = j * S.nx + i0; const open = S.zt[c] - S.zb[c] <= 1e-9;
  s += `\n  ${back.toFixed(1)} back: ${open ? 'open' : `zb ${S.zb[c].toFixed(2)} zt ${S.zt[c].toFixed(2)} bottom ${S.T[c * S.nz].toFixed(0)} K top ${S.T[c * S.nz + S.nz - 1].toFixed(0)} K`}` }
  console.log('the centre line behind the tip (zb below 0 is the inside bead):' + s, '\n  the rim force', (S.rimF || 0).toFixed(3), 'mN, the arc force', S.arcP ? S.arcP.F.toFixed(3) : '-') }
