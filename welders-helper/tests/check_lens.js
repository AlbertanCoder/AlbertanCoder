// The lens and the eye (play/weldfx.js; Shad's step 2, and M3 of his digital twin plan, research/digital_twin_plan.md). Numbers, not looks.
//   node tests/check_lens.js
// shade     each shade number darker passes 10^(3/7) = 2.68 times less light (ANSI Z87.1's formula), shade 10.33 = 0.01%
// eye       the eye meters the puddle it watches and adapts only partly (Ferwerda's cone threshold curve): the puddle near middle grey at
//           shade 9, mid-range at 10, about a sixth of shade 9's at 13; the arc clips to white at every shade
// joint     the joint ahead, lit only by the arc (25 mm off, at a slant): some of it at shade 9, faded at 11, black at 13 (under the eye's floor)
// puddle    Shad's plan doc's table: the puddle's edge (1,780 K) seen through 11, going at 12; its core (2,500 K) still seen at 13
// glare     the eye's glare function puts about a quarter of the light past 0.1 degrees (CIE 146:2002); the five-level fit carries the
//           energy past 0.3 degrees; a clean camera lens scatters a tenth of that
// adapt     the eye settles within about a second (95% of the way, in log)
// tint      a true-colour lens changes no colour; green glass makes a 6500 K white greener than it is red or blue, more so at a darker
//           shade; the eye's gains take most of it back (CIECAM02's D)
'use strict';
global.window = {}; global.THREE = { Vector2: function () {}, Vector3: function () {} };
require(require('path').join(__dirname, '..', 'concepts', 'site', 'play', 'weldfx.js'));
const { SPEC, OBS, gsf, glareFit, whiteFor } = window.WELDFX.lens;
let fails = 0;
const ok = (c, msg) => { console.log((c ? 'ok    ' : 'FAIL  ') + msg); if (!c) fails++ };
const Y = c => .2126 * c[0] + .7152 * c[1] + .0722 * c[2];

// shade
const r = SPEC.shadeT(9) / SPEC.shadeT(10);
ok(Math.abs(r - Math.pow(10, 3 / 7)) < 1e-9 && Math.abs(r - 2.683) < .01, `shade: one shade darker passes ${r.toFixed(3)} times less light`);
ok(Math.abs(SPEC.shadeT(10 + 1 / 3) - 1e-4) < 1e-6, `shade: 10.33 passes ${(SPEC.shadeT(10 + 1 / 3) * 100).toFixed(4)}% (0.01%)`);

// eye: a root puddle's mean glow (bare liquid, emissivity 0.4, about 2,000 K mean) and the arc (Okuno's 1e8 cd/m2)
const eye = OBS.eye, Lp = .4 * Y(SPEC.glow(2000)), La = S => Lp * SPEC.shadeT(S), Larc = Y(SPEC.arc(6500, 1.05e5));
const v = S => La(S) / whiteFor(eye, La(S));
console.log(`      puddle ${Lp.toExponential(2)} cd/m2 bare, arc ${Larc.toExponential(2)}; through the lens and as shown (1 = white):`);
for (const S of [9, 10, 11, 12, 13]) console.log(`      shade ${S}: puddle ${La(S).toFixed(2)} cd/m2, white ${whiteFor(eye, La(S)).toFixed(1)}, puddle shows at ${v(S).toFixed(3)}, arc at ${(Larc * SPEC.shadeT(S) / whiteFor(eye, La(S))).toFixed(0)}`);
ok(v(9) > .12 && v(9) <= .18, `eye: shade 9's puddle near middle grey (${v(9).toFixed(3)})`);
ok(v(10) > .08 && v(10) < .18, `eye: shade 10's puddle mid-range (${v(10).toFixed(3)})`);
ok(v(13) / v(9) < .3 && v(13) / v(9) > .08, `eye: shade 13's puddle a sixth or so of shade 9's (${(v(13) / v(9)).toFixed(2)})`);
ok([9, 10, 11, 12, 13].every(S => Larc * SPEC.shadeT(S) / whiteFor(eye, La(S)) > 5), 'eye: the arc clips to white at every shade (over 5 times white, past where the film curve shows pure white)');
ok([9, 10, 11, 12].every(S => v(S + 1) < v(S)), 'eye: every shade darker shows the puddle dimmer');

// joint: steel 25 mm from an arc of 0.6 mm radius, lit at a slant (cos .5), albedo .1 (machined, lightly oxidised)
const E = Larc * Math.PI * .6 * .6 / (25 * 25) * .5, Lj = .1 * E / Math.PI;
const jv = S => Lj * SPEC.shadeT(S) / whiteFor(eye, La(S)), fl = S => eye.Ld / whiteFor(eye, La(S));
for (const S of [9, 11, 13]) console.log(`      shade ${S}: the joint ahead ${(Lj * SPEC.shadeT(S)).toFixed(3)} cd/m2, shows at ${jv(S).toExponential(2)} against the floor ${fl(S).toExponential(2)}`);
ok(jv(9) > fl(9), 'joint: some of it seen at shade 9 (over the floor)');
ok(jv(11) < .5 * fl(11), 'joint: faded at shade 11 (under half the floor)');
ok(jv(13) < .25 * fl(13), 'joint: black at shade 13 (under a quarter of the floor)');

// puddle: edge and core, emissivity .35 as in the doc
{ const Le = .35 * Y(SPEC.glow(1780)), Lc = .35 * Y(SPEC.glow(2500)), sv = (L, S) => L * SPEC.shadeT(S) / whiteFor(eye, La(S)) / fl(S);
  for (const S of [9, 10, 11, 12, 13]) console.log(`      shade ${S}: puddle edge ${(Le * SPEC.shadeT(S)).toFixed(2)} cd/m2 (${sv(Le, S).toFixed(1)} times the floor), core ${(Lc * SPEC.shadeT(S)).toFixed(1)} (${sv(Lc, S).toFixed(0)} times)`);
  ok(sv(Le, 11) > 1 && sv(Le, 12) < 1.2, 'puddle: its edge seen through shade 11, going at 12');
  ok(sv(Lc, 13) > 3, 'puddle: its core still seen at shade 13') }

// view: the eye adapting to what it sees round the arc (step 9c, 20 Dec), each spot saturating at white (eyeWhite). A view from 40 cm, the
// fovea's adapting field 1 degree across (Ward Larson, Rushmeier and Piatko 1997: foveal adaptation over 1 degree; a Gaussian of that FWHM,
// 7 mm across at 40 cm) round the arc: the arc a 0.6 mm disc; the pool 6 by 9 mm, 2,500 K at its middle to 1,780 K at its edge
// (emissivity .35, the doc's); the steel round it lit only by the arc (as the joint above). The old meter (unclipped) let the arc set the white,
// so every shade looked alike; saturated, the arc stays white and the rest follows the doc's table
{ const d = .2, n = 251, rgb = new Float64Array(n * n * 3), wt = new Float64Array(n * n), sg = Math.tan(Math.PI / 180) * 400 / 2.355, A = SPEC.arc(6500, 1.05e5),
    Lst = (dd, al) => al * Y(A) * Math.PI * .6 * .6 / (dd * dd) * .5 / Math.PI;
  const at = (x, y) => { const r = Math.hypot(x, y); if (r <= .6) return A;
    const u = Math.hypot(x / 3, (y + 1) / 4.5); if (u <= 1) return SPEC.glow(2500 - 720 * u).map(v => .35 * v);
    const L = Lst(Math.max(r, 1), .1); return [L, L, L] };
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const x = (i - 125) * d, y = (j - 125) * d, q = j * n + i, c = at(x, y);
    rgb.set(c, q * 3); wt[q] = Math.exp(-(x * x + y * y) / (2 * sg * sg)) }
  const shown = { }, rows = [];
  for (const S of [9, 10, 11, 12, 13]) { const T = SPEC.shadeT(S), r = rgb.map(v => v * T), e = window.WELDFX.lens.eyeWhite(eye, r, wt, 1);
    let ws = 0, m = 0; for (let q = 0; q < wt.length; q++) { ws += wt[q]; m += wt[q] * Y([r[q * 3], r[q * 3 + 1], r[q * 3 + 2]]) } const wOld = whiteFor(eye, m / ws);
    let pm = 0, pw = 0; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const x = (i - 125) * d, y = (j - 125) * d; if (Math.hypot(x, y) > .6 && Math.hypot(x / 3, (y + 1) / 4.5) <= 1) { const q = j * n + i; pm += Y([r[q * 3], r[q * 3 + 1], r[q * 3 + 2]]); pw++ } }
    const s = { pool: pm / pw / e.w, coreB: .35 * SPEC.glow(2500)[2] * T / e.w, arc: Y(A) * T / e.w, core: .35 * Y(SPEC.glow(2500)) * T / e.w, edge: .35 * Y(SPEC.glow(1780)) * T / e.w, joint: Lst(25, .1) * T / e.w, floor: eye.Ld / e.w, coreOld: .35 * Y(SPEC.glow(2500)) * T / wOld };
    shown[S] = s; rows.push(`      shade ${S}: white ${e.w.toFixed(1)} cd/m2 (adapted to ${e.La.toFixed(1)}); arc ${s.arc.toFixed(0)}, the pool ${s.pool.toFixed(3)} (its core ${s.core.toFixed(3)}, the core's blue ${s.coreB.toFixed(3)}), edge ${(s.edge / s.floor).toFixed(1)} times the floor, the joint 25 mm ahead ${(s.joint / s.floor).toFixed(2)}; the old meter's core ${s.coreOld.toFixed(4)}`) }
  rows.forEach(l => console.log(l));
  ok([9, 10, 11, 12, 13].every(S => shown[S].arc > 5), 'view: the arc stays white at every shade (over 5 times white)');
  ok([9, 10, 11, 12].every(S => shown[S + 1].core < shown[S].core), 'view: every shade darker shows the pool dimmer');
  ok(shown[13].core / shown[9].core > .08 && shown[13].core / shown[9].core < .35, `view: shade 13's pool core a sixth or so of shade 9's (${(shown[13].core / shown[9].core).toFixed(2)})`);
  ok(shown[10].pool > .1 && shown[10].pool < .6, `view: shade 10's pool in the middle of the range (the doc's "the puddle lives in the middle of the range": ${shown[10].pool.toFixed(2)})`);
  ok(shown[10].coreB < 1, `view: shade 10's pool core keeps its colour (its blue ${shown[10].coreB.toFixed(2)}, under white)`);
  ok(shown[9].joint > shown[9].floor && shown[11].joint < .5 * shown[11].floor && shown[13].joint < .25 * shown[13].floor, 'view: the joint ahead seen at 9, faded at 11, black at 13');
  ok(shown[11].edge > shown[11].floor && shown[12].edge < 1.2 * shown[12].floor, 'view: the pool\'s edge seen through 11, going at 12');
  ok(shown[13].core > 3 * shown[13].floor, 'view: the pool\'s core still seen at 13');
  ok(Math.abs(shown[11].coreOld / shown[9].coreOld - 1) < .05, `view: the old meter (the arc unclipped) flattened the shades: its core the same at 9, 10 and 11 (${shown[9].coreOld.toFixed(3)}, ${shown[10].coreOld.toFixed(3)}, ${shown[11].coreOld.toFixed(3)})`) }

// glare: the energy in the CIE function from 0.1 to 100 degrees, and the fit at 960 x 540, 30 degrees high
const ring = (ob, a, b) => { let e = 0; const N = 4000; for (let k = 0; k < N; k++) { const th = a * Math.pow(b / a, (k + .5) / N), dth = th * Math.log(b / a) / N; e += ob.scatter * gsf(th, ob.age, ob.pig) * 2 * Math.PI * Math.sin(th * Math.PI / 180) * dth * Math.PI / 180 } return e };
const eTot = ring(eye, .1, 100), eFar = ring(eye, .33, 100);
ok(eTot > .18 && eTot < .35, `glare: the eye scatters ${(eTot * 100).toFixed(1)}% past 0.1 degrees (about a quarter)`);
const w = 960, h = 540; let rx = Math.round(w / 2), s2 = 0; const sig = [];
[3, 5, 7, 9, 11].forEach(kr => { const t = w / rx; s2 += (kr * t) ** 2; sig.push(Math.sqrt(s2 + t * t / 3)); rx = Math.round(rx / 2) });
const f = glareFit(h / 30, sig, eye, Math.hypot(w, h)), fw = f.w.reduce((s, x) => s + x, 0);
ok(Math.abs(fw - eFar) / eFar < .35, `glare: the fit carries ${(fw * 100).toFixed(1)}% against ${(eFar * 100).toFixed(1)}% past 0.33 degrees (the first level's width)`);
const fc = glareFit(h / 30, sig, OBS.camera, Math.hypot(w, h)), fcw = fc.w.reduce((s, x) => s + x, 0);
ok(fcw / fw > .05 && fcw / fw < .12, `glare: a clean camera lens scatters ${(fcw / fw).toFixed(2)} of the eye's`);
// at a welder's true angles (the lab's 30 degree view from 28 mm is about 2.15 degrees from 40 cm) the fit keeps its light outside 0.1 degrees:
// the five levels together add no more than the function's own share (it carries under a third), and next to nothing inside 0.1 degrees
{ const sg = [6.11, 21.0, 59.9, 156.2, 385.4], ppd = 540 / 2.15, f = glareFit(ppd, sg, OBS.eye, Math.hypot(960, 540)), tot = f.w.reduce((a, b) => a + b, 0),
    inner = f.w.reduce((a, w, k) => a + w * (1 - Math.exp(-((.1 * ppd) ** 2) / (2 * sg[k] * sg[k]))), 0);
  let e12 = 0; for (let m = 0; m < 200; m++) { const th = .1 * Math.pow(2, (m + .5) / 200), dth = .1 * Math.pow(2, (m + .5) / 200) * Math.log(2) / 200; e12 += gsf(th, 30, .5) * 2 * Math.PI * th * dth * (Math.PI / 180) ** 2 }
  ok(tot < .35 && inner < e12, `glare at the eye's angles: the levels carry ${(100 * tot).toFixed(1)}% in all, ${(100 * inner).toFixed(1)}% inside 0.1 degrees (under the ${(100 * e12).toFixed(1)}% the function itself puts from 0.1 to 0.2)`) }

// adapt: tau .3 s, in log steps from shade 13's white to shade 9's
{ let lw = whiteFor(eye, La(13)); const want = whiteFor(eye, La(9)), dt = 1 / 60; let t = 0;
  while (Math.log(want / lw) > .05 * Math.log(want / whiteFor(eye, La(13)))) { lw *= Math.pow(want / lw, 1 - Math.exp(-dt / .3)); t += dt }
  ok(t > .6 && t < 1.2, `adapt: settles 95% of the way in ${t.toFixed(2)} s (about a second)`) }

// tint
{ const n = SPEC.arcT(6500, 1.05e5, null), g10 = SPEC.arcT(6500, 1.05e5, SPEC.tint('green', 10)), g13 = SPEC.arcT(6500, 1.05e5, SPEC.tint('green', 13));
  const ch = c => [c[0] / Y(c), c[1] / Y(c), c[2] / Y(c)];
  ok(SPEC.tint('true', 10) === null, 'tint: a true-colour lens changes no colour');
  ok(ch(g10)[1] > ch(n)[1] && ch(g10)[0] < ch(n)[0] && ch(g10)[2] < ch(n)[2], `tint: green glass greens the arc's white (g/r ${(g10[1] / g10[0]).toFixed(2)} against ${(n[1] / n[0]).toFixed(2)})`);
  ok(g13[1] / g13[0] > g10[1] / g10[0], `tint: greener at shade 13 (g/r ${(g13[1] / g13[0]).toFixed(2)})`);
  const gw = SPEC.wb(SPEC.tint('green', 10), 20), cw = ch(g10.map((x, k) => x * gw[k]));
  ok(Math.abs(cw[1] / cw[0] - 1) < Math.abs(ch(g10)[1] / ch(g10)[0] - 1) * .3, `tint: the eye takes most of it back (g/r ${(cw[1] / cw[0]).toFixed(2)} after adapting)`) }

// spatter (M4): a streak keeps the drop's light; a stuck ball cools into the steel through its weld patch
{ const { SPAT } = window.WELDFX, WP = require(require('path').join(__dirname, '..', 'concepts', 'site', 'play', 'weldphys.js')), mat = WP.material(WP.STEEL);
  // light kept: the streak's mean radiance times its area (2 r wide, v te long) is the drop's (pi r^2) over the whole exposure
  const r = .15, v = 3000, te = 1 / 60, kept = SPAT.keep(r, v, te) * 2 * r * v * te / (Math.PI * r * r);
  ok(Math.abs(kept - 1) < 1e-9, `spatter: a streak keeps the drop's light (${kept.toFixed(4)} of it)`);
  ok(SPAT.keep(r, 0, te) === 1, 'spatter: a drop standing still is drawn at its own radiance');
  // the eye's comet (exp(-s / te), drawn back 4 te) holds all but 2% of the light
  const kc = 1 - Math.exp(-4); ok(kc > .98, `spatter: the eye's trail drawn back 4 te holds ${(kc * 100).toFixed(1)}% of the light`);
  // cooling: a 0.3 mm ball landing at 2,490 K on cold steel stops glowing (under Draper's 798 K) within 0.1 s; a 0.6 mm one takes longer;
  // one on steel at 1,300 K (beside the pool) stays at 1,300 K
  const tDark = (rr, Tb) => { let e = mat.eOf(2490), t = 0; while (t < 2) { const c = SPAT.cool(mat, rr, e, Tb, 1e-3, .03); e = c[0]; t += 1e-3; if (c[1] < 798) return t } return 99 };
  const t3 = tDark(.15, 293), t6 = tDark(.3, 293), hot = SPAT.cool(mat, .15, mat.eOf(2490), 1300, 1, .03)[1];
  ok(t3 < .1, `spatter: a 0.3 mm ball on cold steel stops glowing in ${(t3 * 1000).toFixed(0)} ms`);
  ok(t6 > t3 * 2, `spatter: a 0.6 mm ball takes longer (${(t6 * 1000).toFixed(0)} ms)`);
  ok(Math.abs(hot - 1300) < 5, `spatter: one on 1,300 K steel beside the pool stays at ${hot.toFixed(0)} K`) }

console.log(fails ? `${fails} FAILED` : 'all pass');
process.exit(fails ? 1 : 0);
