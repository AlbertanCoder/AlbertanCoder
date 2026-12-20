// The welding engine's physics checks (play/weldphys.js; ROADMAP Chapter 1 job 3, Stage B). Physics, not looks.
//   node tests/check_weldphys.js [--only=rosenthal,energy,time] [--detail=medium]
// Step 1, heat:
//   rosenthal  a flat 6.35 mm plate, constant properties, no latent heat, no losses, 1500 W spread through the thickness, moving at 4 mm/s:
//              the isotherms 500 and 900 K above the plate must match Rosenthal's thin-plate answer (T - T0 = q/(2 pi k t) e^(-v xi/2a) K0(v r/2a))
//              in half-width and trailing length within 15%, at two detail levels
//   energy     a still arc on a bevelled joint, real steel with latent heat and losses: the heat in the window changes by exactly
//              what the arc put in, minus what left by the edges, the air and radiation (within 0.5%)
//   rod        burn-off against the makers' figures, volts against working volts, mass, spatter, the crackle at a tight arc, going out
//              when pulled long, sticking when jammed in
//   pool       a moving root: the hottest steel and the iron boiled off, against real stick pools and fume
//   gas        a 6010's weld metal hydrogen and nitrogen against the books; no pores at a 3 mm arc, a few per cent at 6 mm; every bit of gas
//              accounted for (add --pores to list each pore: where, size, when, and how it formed)
//   gaslevels  the gas the same at Low and Medium detail
//   slag       the slag balance; blown back off the arc onto the bead as a crust; buried when liquid runs over frozen slag (cold over
//              left slag; pushing the rod)
//   crater     breaking the arc leaves crater pores
//   shrink     thin-plate cooling against the engine; a root's shrinkage; the gap ahead closing as the weld behind cools; cold rows ahead re-shaped
//   particles  a spark's fall against drag; spatter's books and where it sticks; the flame's height; the smoke rising and spreading
//   ripples    ripples on flat liquid against the real wave rule, with and without the smoothing of the shortest; the sub-steps it saves
//   liquid     a root's pool size, penetration, fusion; too hot drips through, too cold doesn't fuse, overhead sucks back
//   blow       arc blow: the foot off the rod's line by residual magnetism (20, 40, 60 G), its direction, amps, arc length, the ground clamp
//   time       ms per step of the real joint at each detail level (PC first; noted, not failed)
'use strict';
const path = require('path');
const W = require(path.join(__dirname, '..', 'concepts', 'site', 'play', 'weldphys.js'));
const arg = k => (process.argv.find(a => a.startsWith('--' + k + '=')) || '').split('=')[1];
// required from another script (experiments): no checks run, runRoot is handed over
const LIB = require.main !== module, ONLY = arg('only') ? arg('only').split(',') : null, run = n => !LIB && (!ONLY || ONLY.includes(n));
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

// the hottest steel in real metal (columns at least 0.05 mm thick; empty and trace columns hold no metal)
const hottest = S => { let m = 0; for (let c = 0; c < S.nx * S.ny; c++) { if (S.zt[c] - S.zb[c] < .05) continue; for (let k = 0; k < S.nz; k++) m = Math.max(m, S.T[c * S.nz + k]) } return m };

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
  const Tm = hottest(S);
  ok(err < .005, `energy: heat in the window changed ${(E1 - E0).toFixed(1)} J; arc ${S.Q.toFixed(1)} J + edges ${S.inEdge.toFixed(1)} J - air and radiation ${S.lost.toFixed(1)} J - iron boiled off ${S.evapE.toFixed(1)} J (${(S.fume * 1e6).toFixed(1)} mg of fume) = ${want.toFixed(1)} J (off by ${(err * 100).toFixed(3)}%); hottest ${(Tm - 273).toFixed(0)} C`);
}

if (run('pool')) {
  // a run on 6.35 mm plate at 1500 W, 2.5 mm/s (no rod: a run with no filler on an open root starves and isn't a real pass): the pool's surface must peak where real stick pools do (about 2,300 to 2,800 K, held there by
  // iron boiling off), and the iron boiled off must be a few mg a second (the iron share of a stick rod's measured fume)
  const S = W.create({ detail: arg('detail') || 'medium', joint: 'plate', t: 6.35, T0: 393 }); let y = 0, f0 = 0; const dt = 1 / 60;
  for (let s = 0; s < 240; s++) { y += 2.5 * dt; S.step(dt, { x: 0, y, Q: 1500, r: 1.6 }); if (s === 119) f0 = S.fume }
  const Tm = hottest(S); const mg = (S.fume - f0) * 1e6 / 2;
  ok(Tm > 2300 && Tm < 2800 && mg > .1 && mg < 10, `pool: a moving arc's hottest steel ${Tm.toFixed(0)} K (real stick pools about 2,300 to 2,800), iron boiled off by the pool ${mg.toFixed(1)} mg a second (0.1 to 10: most of a stick rod's fume comes off the tip and the droplets, step 7)`);
}

// ---- step 2: the rod and the arc
// a hand that keeps the tip a set height above a flat plate, feeding the rod as it burns, tilted back 15 degrees along travel
function runRod(type, amps, La, v, secs, o) {
  o = o || {}; const S = W.create({ detail: 'low', joint: 'plate', t: 8, T0: 293 }), R = W.rod(S, type, { amps, dig: o.dig == null ? .3 : o.dig }, { seed: o.seed || 3, spread: 4 });
  const th = 15 * Math.PI / 180, d = [0, Math.sin(th), -Math.cos(th)], dt = 1 / 60; let y = 0, t = 0, Vs = 0, Is = 0, n = 0, out = -1, stuck = -1;
  while (t < secs && R.L > 30) { y += v * dt; t += dt; const hgt = t < .1 ? -.05 : typeof La === 'function' ? La(t) : La, tip = [0, y, 8 + hgt / Math.cos(th) * Math.cos(th)];
    R.step(dt, { h: [tip[0] - d[0] * R.L, tip[1] - d[1] * R.L, tip[2] - d[2] * R.L], d });
    if (R.state === 'arc' && t >= (o.avgFrom || 0)) { Vs += R.V; Is += R.I; n++ } if (out < 0 && t > .5 && R.state === 'out') out = t; if (stuck < 0 && R.state === 'stuck') stuck = t }
  return { R, t, mmps: (R.spec.len - R.spec.grip - R.L) / Math.max(1e-6, R.arcOn), V: Vs / Math.max(1, n), I: Is / Math.max(1, n), out, stuck, shorts: R.shorts / Math.max(1e-6, R.arcOn) };
}
if (run('rod')) {
  // burn-off against the makers' deposition figures (ESAB, research/weld_physics.md): consumed = deposit / efficiency, per mm of rod
  for (const [type, amps, want, eff] of [['6010-1/8', 100, 4.4, .763], ['6010-1/8', 130, 5.5, .688], ['6010-5/32', 140, 4.23, .736], ['6010-5/32', 170, 4.86, .641], ['7018-1/8', 120, 5.4, .716]]) {
    const r = runRod(type, amps, type[0] === '6' ? 3 : 1.6, 4, 400); const err = Math.abs(r.mmps - want) / want;
    ok(err < .15, `rod burn-off: ${type} at ${amps} A burns ${r.mmps.toFixed(2)} mm of rod a second (from ESAB's figures ${want}), a whole rod in ${r.R.arcOn.toFixed(0)} s; the rod ends at ${(r.R.Trod - 273).toFixed(0)} C`);
    const mass = Math.abs(r.R.melted - r.R.deposited - r.R.spatM - r.R.dropV * 7.8e-6) / r.R.melted;
    // ESAB's efficiency is the deposit over the whole rod burned, coating and all; over the core alone it's eff / (1 - the coating's share), and
    // the rest of the core is lost (spatter and fume): about 10% at 100 A on a 1/8 rod, 25% at 170 A on a 5/32
    const sp = r.R.spatM / r.R.melted, coatF = r.R.spec.coatG / (r.R.spec.coatG + Math.PI * (r.R.spec.d / 2) ** 2 * 7.85e-3), loss = 1 - eff / (1 - coatF);
    ok(mass < 1e-9 && Math.abs(sp - loss) < .07, `rod mass: melted = landed + spatter + the drop on the tip (off by ${mass.toExponential(1)}); spatter ${(100 * sp).toFixed(1)}% (ESAB's figures lose ${(100 * loss).toFixed(1)}% of the core)`);
    if (type === '6010-1/8' && amps === 100) ok(r.V > 28 && r.V < 32, `rod volts: 6010 at a 3 mm arc runs ${r.V.toFixed(1)} V (working volts 28 to 32)`);
    if (type === '7018-1/8') ok(r.V > 25 && r.V < 28, `rod volts: 7018 at a 1.6 mm arc runs ${r.V.toFixed(1)} V (working volts 25 to 28)`);
  }
  // the crackle: a tight 6010 arc shorts often, a 3 mm one hardly at all
  const tight = runRod('6010-1/8', 100, 1.2, 4, 15), open = runRod('6010-1/8', 100, 3, 4, 15);
  ok(tight.shorts > 5 && open.shorts < 2, `rod crackle: 6010 shorts ${tight.shorts.toFixed(1)} times a second at a 1.2 mm arc, ${open.shorts.toFixed(1)} at 3 mm`);
  // pulling it long puts it out, somewhere past two or three rod widths
  const pull = runRod('6010-1/8', 100, t => 2 + 3 * t, 4, 6);
  ok(pull.out > 0 && 2 + 3 * pull.out > 6 && 2 + 3 * pull.out < 14, `rod pulled long: the arc goes out at ${(2 + 3 * pull.out).toFixed(1)} mm`);
  // jam the tip in and hold: it sticks; more dig holds it off longer
  const jam0 = runRod('6010-1/8', 90, t => t < .6 ? 2 : -.8, 0, 4, { dig: 0 }), jam1 = runRod('6010-1/8', 90, t => t < .6 ? 2 : -.8, 0, 4, { dig: 1 });
  ok(jam0.stuck > .6 && jam0.stuck < 1.5 && (jam1.stuck < 0 || jam1.stuck > jam0.stuck), `rod jammed in: sticks ${(jam0.stuck - .6).toFixed(2)} s after it's pushed in with no dig, ${jam1.stuck < 0 ? 'never' : (jam1.stuck - .6).toFixed(2) + ' s'} with full dig`);
  // M1 of Shad's digital twin (research/digital_twin_plan.md), its own checks: 130 A and a 3 mm arc reads 24 to 30 V; a 2 mm longer arc costs a few
  // amps by a real machine's droop (TWI: about 8 A for 5 V at 150 A; the doc's "about 3 A" assumed 1 to 2 V a mm, but a 6010 needs about 3.5 V a mm
  // to reach its working volts, S9, so the dip is bigger); and a rod pushed into the work and held there sticks with no dig and burns free with it
  const m3 = runRod('6010-1/8', 130, 3, 4, 3), m5 = runRod('6010-1/8', 130, t => t < .5 ? 3 : 5, 4, 3, { avgFrom: .7 }), Im3 = m3.I, Im5 = m5.I, twi = 130 * 8 / 150 / 5 * (m5.V - m3.V);
  ok(m3.V >= 24 && m3.V <= 30 && Math.abs(Im3 - 130) < 8, `M1 volts: 130 A on the dial and a 3 mm arc reads ${m3.V.toFixed(1)} V at ${Im3.toFixed(0)} A (the doc: 24 to 30 V)`);
  ok(Im3 - Im5 > 2 && Math.abs((Im3 - Im5) - twi) < 1.5, `M1 droop: 2 mm longer, the volts rise ${(m5.V - m3.V).toFixed(1)} V and the current dips ${(Im3 - Im5).toFixed(1)} A (TWI's slope gives ${twi.toFixed(1)} A)`);
  const push = (dig, depth) => { const S = W.create({ detail: 'low', joint: 'plate', t: 8, T0: 293 }), R = W.rod(S, '6010-1/8', { amps: 130, dig }, { seed: 5, spread: 4 });
    const th = 15 * Math.PI / 180, d = [0, Math.sin(th), -Math.cos(th)], dt = 1 / 60, at = tip => [tip[0] - d[0] * R.L, tip[1] - d[1] * R.L, tip[2] - d[2] * R.L];
    let t = 0, h = null, stuck = -1, relit = -1;
    while (t < 3) { t += dt; if (t < .6) R.step(dt, { h: at([0, 0, 8 + (t < .1 ? -.05 : 3)]), d }); else { if (!h) h = at([0, 0, 8 - depth]); R.step(dt, { h, d }) }
      if (t > .6 && stuck < 0 && R.state === 'stuck') stuck = t - .6; if (t > .65 && stuck < 0 && relit < 0 && R.state === 'arc') relit = t - .6 }
    return { stuck, relit } };
  const p0 = push(0, .5), p1 = push(1, .5), q0 = push(0, 1), q1 = push(1, 1);
  ok(p0.stuck > 0 && q0.stuck > 0 && p1.stuck < 0 && p1.relit > 0 && q1.stuck < 0 && q1.relit > 0, `M1 dig: pushed 0.5 or 1 mm into the work and held, it sticks in ${p0.stuck.toFixed(2)} s with no dig; with full dig it burns free and relights in ${p1.relit.toFixed(2)} and ${q1.relit.toFixed(2)} s`);
  // M4 of Shad's twin: a 5/32 rod at 130 A (Lincoln: about a rod a minute on a root; ESAB's measured 4.0 mm figures give about 70 s at 140 A), and
  // the drops leaving at tens to a hundred-plus a second (the doc: 30 to 150), counting bursts, falls and shorts
  { const r = runRod('6010-5/32', 130, t => Math.min(4, 1 + 10 * t), 4, 400), ev = (r.R.bursts + r.R.falls + r.R.shorts) / r.R.arcOn, r8 = runRod('6010-1/8', 90, 3, 4, 20), ev8 = (r8.R.bursts + r8.R.falls + r8.R.shorts) / r8.R.arcOn;
    ok(r.R.arcOn > 55 && r.R.arcOn < 85 && ev > 30 && ev < 150 && ev8 > 30 && ev8 < 150, `M4 rod life: a 5/32 rod at 130 A burns to its stub in ${r.R.arcOn.toFixed(0)} s (Lincoln: about a minute; ESAB's figures about 75); drops leave ${ev.toFixed(0)} a second (1/8 at 90 A: ${ev8.toFixed(0)}; the doc: 30 to 150)`) }
  { let n = 0, sw = 0; const R = tight.R; for (let k = 1; k < R.pw.length; k++) { sw += Math.abs(R.pw[k] - R.pw[k - 1]) } n = R.pw.length;
    ok(n >= 30 && R.subH > 0 && R.subH <= 1e-3, `M1 power: the arc's power logged ${n} times a step (${(1 / R.subH).toFixed(0)} a second) for the sound`) }
}

// ---- step 8 job 3, arc blow (M1's leftover): a field across the arc bends it against its own stiffness, so its foot lands off the rod's line.
// A 1/8 6010 on a plate, the tip held a set height over it, dragged 15 degrees along travel; the foot measured from where the rod's line meets
// the plate, over 2 s of arc. The real limits: specs cap residual magnetism in the gap at 15 to 25 G (DNV-OS-F101 20 average); a district-heating
// study saw the arc unsettle at about 20 G and deflect at about 40 (Energiforsk 2023:982); TWI warns from about 50. Lincoln's first cure: a short arc.
function blowRun(amps, La, blow) {
  const S = W.create({ detail: 'low', joint: 'plate', t: 8, T0: 293 }), R = W.rod(S, '6010-1/8', { amps, dig: .3 }, { seed: 4, spread: 4, blow });
  const th = 15 * Math.PI / 180, d = [0, Math.sin(th), -Math.cos(th)], dt = 1 / 60; let y = 0, t = 0, ox = 0, oy = 0, n = 0, deg = 0, Ls = 0;
  while (t < 2.5) { y += 4 * dt; t += dt; const tip = [0, y, 8 + (t < .1 ? -.05 : La)];
    R.step(dt, { h: [tip[0] - d[0] * R.L, tip[1] - d[1] * R.L, tip[2] - d[2] * R.L], d });
    if (t > .5 && R.state === 'arc' && R.root) { const tp = R.tip, q = (tp[2] - 8) / -d[2]; ox += R.root[0] - (tp[0] + d[0] * q); oy += R.root[1] - (tp[1] + d[1] * q); n++; Ls += R.La; if (R.blow) deg += R.blow.deg } }
  return { x: ox / Math.max(1, n), y: oy / Math.max(1, n), deg: deg / Math.max(1, n), La: Ls / Math.max(1, n), n };
}
if (run('blow')) {
  const b0 = blowRun(100, 3, null), r20 = blowRun(100, 3, { Br: [20, 0] }), r40 = blowRun(100, 3, { Br: [40, 0] }), r60 = blowRun(100, 3, { Br: [60, 0] }), m40 = blowRun(100, 3, { Br: [-40, 0] });
  const d20 = Math.hypot(r20.x - b0.x, r20.y - b0.y), d40 = Math.hypot(r40.x - b0.x, r40.y - b0.y), d60 = Math.hypot(r60.x - b0.x, r60.y - b0.y);
  ok(r20.deg > 8 && r20.deg < 20 && d20 > .3 && d20 < 1.1, `blow at 20 G (specs' limit; the arc unsettles): a 3 mm arc at 100 A tilts ${r20.deg.toFixed(1)} degrees, its foot ${d20.toFixed(2)} mm off the rod's line`);
  ok(r40.deg > 18 && r40.deg < 35 && d40 > .8 && d40 > 1.6 * d20, `blow at 40 G (the arc deflects): ${r40.deg.toFixed(1)} degrees, the foot ${d40.toFixed(2)} mm off, half a root gap or more; 60 G ${r60.deg.toFixed(1)} degrees, ${d60.toFixed(2)} mm`);
  ok(Math.abs(r40.y - b0.y) > 4 * Math.abs(r40.x - b0.x) && Math.sign(r40.y - b0.y) === -Math.sign(m40.y - b0.y), `blow's direction: a field across the gap moves the foot along the joint (${(r40.y - b0.y).toFixed(2)} mm along, ${(r40.x - b0.x).toFixed(2)} across), the other way when the field turns round (${(m40.y - b0.y).toFixed(2)})`);
  const a40 = blowRun(100, 3, { Br: [0, 40] });
  ok(Math.abs(a40.x - b0.x) > 4 * Math.abs(a40.y - b0.y), `blow's direction: a field along the joint moves the foot across it, into a bevel (${(a40.x - b0.x).toFixed(2)} mm across, ${(a40.y - b0.y).toFixed(2)} along)`);
  const h40 = blowRun(130, 3, { Br: [40, 0] }), l40 = blowRun(80, 3, { Br: [40, 0] });
  ok(h40.deg < r40.deg && r40.deg < l40.deg, `blow and amps: at 40 G the arc stiffens faster than the push grows (its jet as I squared, the push as I): 80 A tilts ${l40.deg.toFixed(1)}, 100 A ${r40.deg.toFixed(1)}, 130 A ${h40.deg.toFixed(1)} degrees`);
  const k0 = blowRun(100, 4.5, null), k40 = blowRun(100, 4.5, { Br: [40, 0] }), dk = Math.hypot(k40.x - k0.x, k40.y - k0.y);
  ok(dk > 1.6 * d40, `blow and arc length (Lincoln: hold a short arc): at 40 G a 4.5 mm arc's foot moves ${dk.toFixed(2)} mm, a 3 mm one ${d40.toFixed(2)}`);
  const c1 = blowRun(100, 3, { clamp: { side: 1 } }), c2 = blowRun(100, 3, { clamp: { side: -1 } });
  ok(c1.deg > .3 && c1.deg < 3 && c1.x - b0.x < 0 && c2.x - b0.x > 0, `blow from the ground clamp on the pipe: about a degree (${c1.deg.toFixed(2)}), away from the clamp (on the +x pipe the foot moves ${(c1.x - b0.x).toFixed(3)} mm, on the -x pipe ${(c2.x - b0.x).toFixed(3)})`);
  ok(b0.n > 60 && !blowRun(100, 3, undefined).deg, `blow off by default: no field, no tilt (${b0.n} frames of arc measured)`);
}
// ---- steps 3 and 4: the liquid and the root's underside. A welder's hand: strikes on the bevel, then keeps the arc at its length by feel
// (closer when it's long, back off on a short), dragging at 15 degrees (lean: degrees of drag, less than 0 pushes), at a steady travel. g: gravity in the
// joint's frame (top of the pipe [0,0,-1]). pre(S): done to the joint before the strike (slag left on it). each(S, R, t): after every frame. stop: when (s) the hand breaks the arc.
function runRoot(o) {
  o = Object.assign({ detail: 'low', amps: 90, v: 2.5, arc: 1.6, secs: 8, g: [0, 0, -1], rod: '6010-1/8', seed: 5, gap: 2.0 }, o);
  const S = W.create({ detail: o.detail, joint: 'vee', T0: 293, gap: o.gap, land: 1.6 }), R = W.rod(S, o.rod, { amps: o.amps, dig: .3 }, { seed: o.seed });
  if (o.pre) o.pre(S);
  const V0 = S.volume(), th = (o.lean == null ? 15 : o.lean) * Math.PI / 180, d = [0, -Math.sin(th), -Math.cos(th)], dt = 1 / 60; let y = 0, t = 0, tz = Math.min(o.arc, 3), ms = 0, n = 0, arcF = 0;
  while (t < o.secs) { y += o.v * dt; t += dt;
    // a long arc is stretched out from a working one over a second and a half, as a welder would (jump straight to it and it goes out)
    const aim = o.arc <= 3 ? o.arc : Math.min(o.arc, 3 + (o.arc - 3) * Math.max(0, t - .1) / 1.5);
    if (o.stop != null && t >= o.stop) { tz += .5; y -= o.v * dt }   // breaking the arc: the hand stops and pulls straight back (30 mm/s)
    else if (t >= .1) { if (R.state === 'arc') tz += .25 * (aim - R.La); else if (R.state === 'short' || R.state === 'stuck') tz += .08; else tz -= .1; tz = Math.max(0, Math.min(12, tz)) }
    const tip = t < .1 ? [1.2, y, 1.5] : [0, y, tz]; const t0 = process.hrtime.bigint();
    R.step(dt, { h: [tip[0] - d[0] * R.L, tip[1] - d[1] * R.L, tip[2] - d[2] * R.L], d, g: o.g }); ms += Number(process.hrtime.bigint() - t0) / 1e6; n++; if (R.state === 'arc') arcF++; if (o.each) o.each(S, R, t) }
  // the finished root 6 to 9 mm behind the arc (frozen): its top and underside at the centre, fusion into each land, metal on unmelted steel
  const row = yy => (Math.floor((yy - S.Y0) / S.dy)), res = { S, R, V0, ms: ms / n, arcOn: arcF / n, top: 0, under: 0, fusedL: 0, fusedR: 0, lof: 0, holes: 0, rows: 0 };
  for (let yy = y - 9; yy <= y - 6; yy += S.dy) { const j = row(yy); if (j < 0) continue; res.rows++;
    let cmin = 0, best = 1e9; for (let i = 0; i < S.nx; i++) if (Math.abs(S.xc[i]) < best) { best = Math.abs(S.xc[i]); cmin = i }
    const c = j * S.nx + cmin; res.top += S.zt[c]; res.under += S.zb[c]; if (S.zt[c] - S.zb[c] < .05) res.holes++;
    for (let i = 0; i < S.nx; i++) { const x = S.xc[i], cc = j * S.nx + i; if (Math.abs(x) < o.gap / 2 + .05 || Math.abs(x) > 3.5) continue;
      if (S.mlow[cc] < S.base[cc] - .05) { if (x < 0) res.fusedL++; else res.fusedR++ } else if (S.zt[cc] > S.base[cc] + .05) res.lof++ } }
  res.top /= res.rows; res.under /= res.rows;
  // the pool now: liquid top cells
  let px0 = 1e9, px1 = -1e9, py0 = 1e9, py1 = -1e9;
  for (let j = 0; j < S.ny; j++) for (let i = 0; i < S.nx; i++) { const c = j * S.nx + i; if (S.zt[c] - S.zb[c] < .05 || S.T[c * S.nz + S.nz - 1] < 1773) continue; px0 = Math.min(px0, S.xc[i]); px1 = Math.max(px1, S.xc[i]); const yy = S.yOfRow(j) - y; py0 = Math.min(py0, yy); py1 = Math.max(py1, yy) }
  res.poolW = px1 - px0; res.poolL = py1 - py0;
  res.massErr = Math.abs(S.volume() + S.outV + S.dripV - (V0 + S.inV + R.deposited / 7.8e-6)) / (R.deposited / 7.8e-6);
  return res;
}
// ---- step 5: gas. The weld metal's hydrogen against the books, pores from a long arc, and every bit of gas accounted for. The finished weld is
// judged from just past the strike (where a 6010 start does leave pores) to 10 mm behind the arc (the pool and its tail are still to freeze)
if (run('gas')) {
  const yEnd = r => 2.5 * 10, inW = (r, y, y0) => y >= y0 && y <= yEnd(r) - 10;
  const wm = (r, y0) => { const S = r.S; let h = 0, n = 0, v = 0; for (let c = 0; c < S.nx * S.ny; c++) if (S.sV[c] > 1e-9 && S.aH[c] === 0 && inW(r, S.yOfRow((c / S.nx) | 0), y0)) { h += S.sHa[c]; n += S.sNa[c]; v += S.sV[c] } return { H: h / v, N: n / v, v } };
  const pores = (r, y0) => r.S.poreList().filter(p => inW(r, p.y, y0)), poreVol = l => l.reduce((a, p) => a + Math.PI / 6 * p.d ** 3, 0);
  const good = runRoot({ arc: 3, secs: 10 }), long = runRoot({ arc: 6, secs: 10 }), g = wm(good, 4), l = wm(long, 6), pg = pores(good, 4), pl = pores(long, 6);
  const start = good.S.poreList().filter(p => p.y < 4).length, pct = (pl, w) => (100 * poreVol(pl) / w.v).toFixed(1);
  console.log(`  3 mm arc: weld metal ${g.H.toFixed(1)} ppm H (${(g.H / .899).toFixed(0)} ml/100 g), ${g.N.toFixed(0)} ppm N, ${pg.length} pores (and ${start} at the strike); ` +
    `6 mm arc: ${l.H.toFixed(1)} ppm H, ${l.N.toFixed(0)} ppm N, ${pl.length} pores, ${pct(pl, l)}% of the weld metal, largest ${Math.max(0, ...pl.map(p => p.d)).toFixed(2)} mm`);
  for (const [nm, r] of [['3 mm', good], ['6 mm', long]]) { const G = r.S.gas, f = x => (100 * x / G.inN).toFixed(0) + '%';
    console.log(`  ${nm} nitrogen in: ${G.inN.toFixed(0)} ppm mm3 (${f(G.dropN)} with the drops); boiled off ${f(G.boilN)}, bubbled at freezing fronts ${f(G.frontN)}, at last liquid ${f(G.lastN)}, into pores ${f(G.poreN)}, arc on ${(100 * r.arcOn).toFixed(0)}%`) }
  console.log(`  weld metal counted: 3 mm arc ${g.v.toFixed(1)} mm3, 6 mm arc ${l.v.toFixed(1)} mm3; pores ${poreVol(pl).toFixed(3)} mm3`);
  if (process.argv.includes('--pores')) for (const [nm, r] of [['3 mm', good], ['6 mm', long]]) for (const p of r.S.poreList())
    console.log(`  ${nm} pore: y ${p.y.toFixed(1)} x ${p.x.toFixed(2)} z ${p.z.toFixed(2)} d ${p.d.toFixed(3)} mm, at ${p.t.toFixed(2)} s, from ${['', 'front', 'last', 'front+last', 'crater', 'front+crater', 'last+crater', 'all'][p.src]}`);
  ok(g.H / .899 >= 30 && g.H / .899 <= 45, `a 6010 at its working arc: ${(g.H / .899).toFixed(0)} ml of hydrogen per 100 g of weld metal (measured 30 to 45, S13)`);
  ok(pg.length === 0, `a 3 mm arc leaves no pores past the strike (${pg.length})`);
  ok(pl.length > 0 && long.arcOn > .9, `a 6 mm arc (lit ${(100 * long.arcOn).toFixed(0)}% of the time) draws in air and leaves pores (${pl.length})`);
  ok(l.N > g.N + 25, `the long arc's weld metal holds more nitrogen (${l.N.toFixed(0)} against ${g.N.toFixed(0)} ppm; delta iron holds 168 at the bubble pressure)`);
  ok(+pct(pl, l) > .1 && +pct(pl, l) < 10, `the long arc's pores are ${pct(pl, l)}% of its weld metal (a few per cent)`);
  for (const [nm, r] of [['3 mm', good], ['6 mm', long]]) { const b = r.S.gasBalance();
    ok(Math.abs(b.H[0] - b.H[1]) <= 1e-9 * b.H[0] && Math.abs(b.N[0] - b.N[1]) <= 1e-9 * b.N[0], `${nm}: gas in = liquid + weld metal + pores + out (H off ${((b.H[1] - b.H[0]) / b.H[0]).toExponential(1)}, N off ${((b.N[1] - b.N[0]) / b.N[0]).toExponential(1)})`) }
}
// the gas is the same physics at every detail level: a 6 mm arc at Low and at Medium, 8 s, judged 5 to 10 mm in
if (run('gaslevels')) {
  const one = detail => { const r = runRoot({ arc: 6, secs: 8, detail }), S = r.S; let n = 0, h = 0, v = 0;
    for (let c = 0; c < S.nx * S.ny; c++) { const y = S.yOfRow((c / S.nx) | 0); if (S.sV[c] > 1e-9 && y >= 5 && y <= 10) { n += S.sNa[c]; h += S.sHa[c]; v += S.sV[c] } }
    const pv = S.poreList().filter(p => p.y >= 5 && p.y <= 10).reduce((a, p) => a + Math.PI / 6 * p.d ** 3, 0); return { N: n / v, H: h / v, por: 100 * pv / v } };
  const lo = one('low'), md = one('medium'), near = (a, b, f) => Math.abs(a - b) <= f * Math.max(a, b);
  ok(near(lo.N, md.N, .05) && near(lo.H, md.H, .1) && near(lo.por, md.por, .35), `a 6 mm arc at Low and Medium detail: N ${lo.N.toFixed(0)} and ${md.N.toFixed(0)} ppm, H ${lo.H.toFixed(1)} and ${md.H.toFixed(1)} ppm, pores ${lo.por.toFixed(2)}% and ${md.por.toFixed(2)}% of the weld metal`);
}
// ---- M8: the inspector (S.inspect) reads the defects off the engine's own state. Judged from 4 mm (past the strike) to 10 mm behind the arc
if (run('defects')) {
  const look = r => r.S.inspect(4, r.R.tip[1] - 10), say = (nm, f) => `${nm}: ${f.len.toFixed(1)} mm judged; burn-through ${f.burn.toFixed(1)} (sag ${f.sagMax.toFixed(2)}), root not fused ${f.rootL.toFixed(1)} and ${f.rootR.toFixed(1)}, cold lap ${f.cold.toFixed(1)}, toe grooves ${f.uc.toFixed(1)} (${f.ucMax.toFixed(2)} deep), pores ${f.pores}`;
  const good = look(runRoot({ secs: 12 })), cold = look(runRoot({ amps: 70, v: 5, secs: 8 })), hot = look(runRoot({ amps: 125, v: 1.5, secs: 20 })), long = look(runRoot({ arc: 6, secs: 12 }));
  for (const [nm, f] of [['good', good], ['cold, fast', cold], ['hot, slow', hot], ['long arc', long]]) console.log('  ' + say(nm, f));
  ok(good.len > 10 && good.burn + good.rootL + good.rootR + good.cold + good.uc === 0 && good.pores === 0, `a good root (90 A, 2.5 mm/s, 1.6 mm arc) has nothing an inspector would mark over ${good.len.toFixed(1)} mm`);
  ok(cold.rootL + cold.rootR > 1, `a cold fast one (70 A, 5 mm/s) leaves a land's root face unfused (${(cold.rootL + cold.rootR).toFixed(1)} mm)`);
  ok(hot.burn > 0 && hot.sagMax > 3.2 && hot.cold > 1, `a hot slow one (125 A, 1.5 mm/s) sags past 1/8 inch inside (${hot.sagMax.toFixed(2)} mm, a burn-through) and rolls over cold bevel (${hot.cold.toFixed(1)} mm of cold lap)`);
  ok(long.pores > 0 && long.uc > 1, `a 6 mm arc leaves pores (${long.pores}) and grooves its toes (${long.uc.toFixed(1)} mm, up to ${long.ucMax.toFixed(2)} deep)`);
}
// ---- step 5, slag: the coating's slag on the pool, blown back by the arc, laid on the bead as a crust, and buried where liquid runs over
// slag that has frozen. Judged past the strike (a cold start does trap some, as on a real 6010 start)
if (run('slag')) {
  const band = (r, d0, d1) => { const S = r.S, ya = r.R.root ? r.R.root[1] : 0; let v = 0, a = 0, fr = 0;
    for (let j = 0; j < S.ny; j++) { const d = ya - S.yOfRow(j); if (d < d0 || d >= d1) continue;
      for (let i = 0; i < S.nx; i++) { if (Math.abs(S.xc[i]) > 4) continue; const c = j * S.nx + i; v += S.sl[c]; a += S.wx[i] * S.dy; if (S.T[c * S.nz + S.nz - 1] < W.SLAG.Tf) fr += S.sl[c] } }
    return { um: 1000 * v / a, frozen: v > 0 ? fr / v : 1 } };
  const incl = (r, y0, y1) => r.S.inclusionList().filter(q => q.y >= y0 && q.y <= y1), vol = l => l.reduce((a, q) => a + q.v, 0);
  const bal = r => { const b = r.S.slagBalance(); return Math.abs(b.sum - b.made) / b.made };
  const good = runRoot({ secs: 8 }), spot = band(good, -1, 1), ahead = band(good, -4, -1), back = band(good, 6, 9), bead = band(good, 9, 16);
  ok(bal(good) < 1e-9, `slag: made ${good.S.slagBalance().made.toFixed(1)} mm3 = on top + buried + through the gap + out of the window (off by ${bal(good).toExponential(1)})`);
  ok(spot.um < 50 && ahead.um < 50, `the arc keeps the spot under it and the pool's front clear (${spot.um.toFixed(0)} and ${ahead.um.toFixed(0)} microns of slag)`);
  ok(back.um > 100 && bead.um > 100 && bead.um < 800 && bead.frozen > .9, `the slag rolls to the back of the pool (${back.um.toFixed(0)} microns) and lies on the bead as a crust (${bead.um.toFixed(0)} microns, ${(100 * bead.frozen).toFixed(0)}% frozen)`);
  // judged over the welded root, from just past the strike to the arc: steel ahead of it isn't welded yet (the pool melts what lies there)
  const yArc = good.R.root ? good.R.root[1] : 99;
  ok(incl(good, 4, yArc).length === 0, `a normal root buries no slag between the strike and the arc (${incl(good, 4, yArc).length}; ${incl(good, yArc, 99).length} specks lie ahead of it, not yet welded)`);
  // slag left on the joint from 8 to 12 mm, 0.3 mm thick (a tie-in over the last rod's slag, not cleaned)
  const lay = S => { for (let y = 8; y <= 12; y += .2) for (let x = -3; x <= 3; x += .2) S.addSlag(x, y, .3 * .2 * .2, .15) };
  const tn = runRoot({ secs: 8, pre: lay }), tc = runRoot({ secs: 8, pre: lay, amps: 70, v: 5 });
  // M8: an X-ray finds a piece about 2% of the wall across (6.35 mm: a 0.13 mm ball, 0.001 mm3); since molten slag spreads over hot metal,
  // a normal tie-in can leave a speck smaller than that at a toe
  const seen = l => l.filter(q => q.v >= .001);
  ok(seen(incl(tn, 7, 13)).length === 0 && vol(incl(tc, 7, 13)) > .2 && bal(tc) < 1e-9, `over slag left on the joint: a normal root melts it out (${seen(incl(tn, 7, 13)).length} an X-ray could find, ${incl(tn, 7, 13).length - seen(incl(tn, 7, 13)).length} specks, ${vol(incl(tn, 7, 13)).toFixed(4)} mm3), a cold fast one (70 A, 5 mm/s) runs over it and buries ${vol(incl(tc, 7, 13)).toFixed(2)} mm3 (${incl(tc, 7, 13).length} pieces)`);
  // pushing the rod (15 degrees the wrong way) blows the slag ahead of the arc, where the arc then runs over it
  const push = runRoot({ secs: 8, lean: -15 }), pa = band(push, -4, -1);
  ok(pa.um > 3 * Math.max(10, ahead.um), `pushing the rod blows slag ahead of the arc: ${pa.um.toFixed(0)} microns 1 to 4 mm ahead against ${ahead.um.toFixed(0)} dragging; ${incl(push, 4, 99).length} pieces buried past the strike`);
}
// ---- breaking the arc: the hand stops and pulls straight back at 6 s. Unstirred, the crater freezes as Scheil has it, its last liquid
// richest, and the nitrogen a steady weld holds comes out there as crater pores (a 6010 broken off short leaves them; welders fill the crater)
if (run('crater')) {
  const r = runRoot({ arc: 3, secs: 7.5, stop: 6 }), yc = 6 * 2.5, pl = r.S.poreList(), cr = pl.filter(p => p.y > yc - 8 && p.y < yc + 4 && p.t >= 6), b = r.S.gasBalance();
  ok(r.R.state === 'out' && cr.length > 0 && Math.abs(b.N[1] - b.N[0]) <= 1e-9 * b.N[0], `arc broken off at a 3 mm arc: ${cr.length} crater pores, the largest ${Math.max(0, ...cr.map(p => p.d)).toFixed(2)} mm, all after the arc went out (the steady weld before it has none at this arc)`);
}
// ---- step 6, shrinking: each row of weld shrinks across the joint as it cools below 600 C (by the thin-plate cooling of its centreline),
// and the gap ahead closes by the last 50 mm of weld's shrinkage, easing to none at the next tack. Cold rows ahead take the new gap.
if (run('shrink')) {
  const r = runRoot({ secs: 24 }), S = r.S, H = S.heatPerMm();
  const rowT = b => { const j = Math.floor((S.ya - b - S.Y0) / S.dy); let t = 0, n = 0; for (let i = 0; i < S.nx; i++) if (Math.abs(S.xc[i]) < 1) { const c = j * S.nx + i; for (let k = 0; k < S.nz; k++) { t += S.T[c * S.nz + k]; n++ } }
    return { eng: t / n, f: S.coolT(H, S.time - S.arcT.get(Math.round(S.yOfRow(j) / S.dy))) } };
  const t15 = rowT(15), t20 = rowT(20), near = (a, b) => Math.abs(a - b) <= .25 * (a - 293);
  ok(near(t15.eng, t15.f) && near(t20.eng, t20.f), `thin-plate cooling against the engine's own heat, centreline: 15 mm behind ${t15.f.toFixed(0)} K against ${t15.eng.toFixed(0)}, 20 mm behind ${t20.f.toFixed(0)} against ${t20.eng.toFixed(0)} (within a quarter of the rise)`);
  // a root's final shrinkage, from its weld area in the frozen stretch 12 to 20 mm behind the arc
  const sFin = r => { const S = r.S; let v = 0, n = 0; for (let j = 0; j < S.ny; j++) { const b = S.ya - S.yOfRow(j); if (b < 12 || b > 20) continue; n++; for (let i = 0; i < S.nx; i++) v += S.sV[j * S.nx + i] }
    const Aw = v / (n * S.dy); return { Aw, sF: W.SHR.sA * Aw / 6.35 + W.SHR.sD * 2 } };
  const { sF, Aw } = sFin(r);
  ok(sF > .3 && sF < 1.2 && Aw > 10 && Aw < 30, `a root's final shrinkage across the joint ${sF.toFixed(2)} mm from its ${Aw.toFixed(1)} mm2 of weld (a whole 60 degree V butt weld shrinks 1.5 to 3 mm, TWI)`);
  const c0 = S.closure(0), c60 = S.closure(0, S.time + 60), c300 = S.closure(0, S.time + 300), c80 = S.closure(80, S.time + 300);
  ok(c0 < c60 && c60 < c300 && c80 < c300 && c300 < sF, `the gap right ahead closes as the weld behind cools: ${c0.toFixed(3)} mm now, ${c60.toFixed(3)} a minute on, ${c300.toFixed(3)} five minutes on (${c80.toFixed(3)} at 80 mm, towards the next tack)`);
  // two minutes on, the cold rows ahead in the window take the narrower gap; the metal's books still balance
  const steel = () => { const j = S.ny - 2; let v = 0; for (let i = 0; i < S.nx; i++) v += (S.zt[j * S.nx + i] - S.zb[j * S.nx + i]) * S.wx[i]; return v };
  const g0 = steel(); S.time += 120; S.reshapeAhead(); const g1 = steel();
  const merr = Math.abs(S.volume() + S.outV + S.dripV - (r.V0 + S.inV + r.R.deposited / 7.8e-6)) / (r.R.deposited / 7.8e-6);
  ok(g1 > g0 && merr < 1e-6, `two minutes on, the cold joint ahead has closed to a ${S.gapAt(S.yOfRow(S.ny - 2)).toFixed(2)} mm gap: the pipes moved in ${(g1 - g0).toFixed(2)} mm2 of steel per mm of joint at the far row; metal still balances (off by ${merr.toExponential(1)})`);
  const hot = sFin(runRoot({ secs: 18, amps: 110, v: 2 }));
  ok(hot.sF > sF, `a hotter, slower root (110 A, 2 mm/s) makes a bigger weld (${hot.Aw.toFixed(1)} against ${Aw.toFixed(1)} mm2) and shrinks more: ${hot.sF.toFixed(2)} mm against ${sF.toFixed(2)}`);
}
// ---- step 7, particles: spatter flying under gravity and drag, cooling by radiation and the air, sticking where it lands soft; the coating's
// gas rising as a burning parcel (the flame) that takes in air and cools into smoke
if (run('particles')) {
  // drag: a 0.3 mm spark dropped from rest high over the joint settles at the speed where drag equals its weight, sqrt(2 m g / (rho Cd A))
  { const S = W.create({ detail: 'low', joint: 'vee' }), r = .15, m = 7.8e-6 * 4 / 3 * Math.PI * r ** 3, P = W.PK;
    S.addSpatter([{ p: [0, 0, 20000], v: [0, 0, 0], r, T: 293 }]); for (let i = 0; i < 150; i++) S.partStep(1 / 60);
    const k = S.spk[0], vt = Math.sqrt(2 * m * 9810 / (P.rhoA * P.Cd * Math.PI * r * r)), got = k ? Math.abs(k.v[2]) : 0;
    ok(Math.abs(got - vt) / vt < .02, `a 0.3 mm spark falls at ${(got / 1000).toFixed(2)} m/s after 2.5 s, against ${(vt / 1000).toFixed(2)} m/s where drag equals its weight`) }
  // burning (step 9a(2) try 3): a fine drop of liquid iron in still air burns at about the 2,500 K measured for burning iron particles in air
  // (2,300 to 2,800 K), where one that didn't burn would be dull red within 20 ms; it burns until its iron is gone
  { const P = W.PK, fly = (eta, ms) => { const keep = P.eta; P.eta = eta; const S = W.create({ detail: 'low', joint: 'vee', T0: 293 }); S.g = [0, 0, 0]; S.draft = [0, 0, 0];
      S.addSpatter([{ p: [0, 0, 20000], v: [0, 0, 0], r: .025, T: 2500 }]); const k = S.spk[0]; k.xO = Infinity; let gone = null;
      for (let i = 1; i <= ms; i++) { S.partStep(1e-3); if (gone == null && k.fe <= 0) gone = i } P.eta = keep; return { T: k.T, gone } };
    const b = fly(P.eta, 20), c = fly(0, 20), e = fly(P.eta, 150);
    ok(b.T > 2300 && b.T < 2800 && c.T < 1500 && e.gone != null, `a 0.05 mm drop burning in still air holds ${b.T.toFixed(0)} K after 20 ms (burning iron particles: 2,300 to 2,800 K); not burning it falls to ${c.T.toFixed(0)} K; its iron is gone in ${e.gone} ms`) }
  // a burst: the drop's carbon monoxide bursts it into 8 to 24 pieces; metal and momentum kept, the bubble's surface energy given to the pieces
  { const P = W.PK, S = W.create({ detail: 'low', joint: 'vee', T0: 293 }); S.g = [0, 0, 0]; S.draft = [0, 0, 0];
    S.addSpatter([{ p: [0, 0, 20000], v: [3000, 0, 0], r: .2, T: 2500 }]); const k = S.spk[0]; k.xO = 0; const m0 = k.m, p0 = k.m * 3000;
    S.partStep(1e-4); const all = S.spk, m1 = all.reduce((t, q) => t + q.m, 0) - S.spkAcc.ox, px = all.reduce((t, q) => t + q.m * q.v[0], 0), py = all.reduce((t, q) => t + q.m * q.v[1], 0), pz = all.reduce((t, q) => t + q.m * q.v[2], 0);
    const pcs = all.filter(q => q !== k), ke = pcs.reduce((t, q) => t + .5 * q.m * ((q.v[0] - k.v[0]) ** 2 + q.v[1] ** 2 + q.v[2] ** 2), 0), rb = P.xB * .2, Eb = 2 * P.gam / rb * 4 / 3 * Math.PI * rb ** 3;
    ok(pcs.length >= P.xN0 && pcs.length <= P.xN1 && Math.abs(m1 - m0) / m0 < 1e-9 && Math.hypot(px - p0, py, pz) / p0 < 1e-3 && Math.abs(ke - Eb) / Eb < .02 && pcs.every(q => q.c === 0 && q.xO === Infinity) && k.c === 0,
      `a 0.4 mm drop bursts into ${pcs.length} pieces (${(2000 * Math.min(...pcs.map(q => q.r))).toFixed(0)} to ${(2000 * Math.max(...pcs.map(q => q.r))).toFixed(0)} um) at ${Math.sqrt(2 * ke / pcs.reduce((t, q) => t + q.m, 0)).toFixed(0)} mm/s, its metal and momentum kept, the carbon spent`) }
  let flame = [], top = [], old = null;
  const r = runRoot({ secs: 6, each: S => { let fh = 0, tp = 0; for (const k of S.smk) { const z = k.p[2] - k.z0; if (k.T > 1000) fh = Math.max(fh, z); tp = Math.max(tp, z) } flame.push(fh); top.push(tp) } });
  const S = r.S, a = S.spkAcc, b = S.spkBalance(), dist = S.stuck.map(q => Math.abs(q.p[0])).sort((x, y) => x - y);
  ok(Math.abs(b.sum - b.launched) / b.launched < 1e-9 && a.stuck > 0 && a.gone > 0, `spatter's books: ${(a.launched * 1e6).toFixed(0)} mg thrown = ${(a.stuck * 1e6).toFixed(0)} stuck + ${(a.pool * 1e6).toFixed(0)} back in the pool + ${(a.gone * 1e6).toFixed(0)} off the pipe + the rest in the air`);
  // the arc's own drops (since step 9a(2) try 3 a drop that bursts in the air also throws 8 to 24 fine pieces, which fly further: counted apart)
  const own = S.stuck.filter(q => !q.pc).map(q => Math.abs(q.p[0])).sort((x, y) => x - y), pcs = S.stuck.filter(q => q.pc).map(q => Math.abs(q.p[0])).sort((x, y) => x - y);
  const med = own[own.length >> 1], medP = pcs.length ? pcs[pcs.length >> 1] : 0;
  ok(med < 10 && S.stuck.every(q => q.T >= W.PK.Tstick || q.loose), `spatter sticks where it lands still soft, most near the weld: ${own.length} drops from the arc, half within ${med.toFixed(1)} mm of the joint's middle; and ${pcs.length} burst pieces, half within ${medP.toFixed(1)} mm`);
  const fm = flame.slice(-200).sort((x, y) => x - y)[100];
  // (step 9a(3), 20 Dec: the flame is laminar, its length Roper's measured law for a laminar jet flame at the coating's gas flow, about 45 mm
  // at 90 A, as the real 6010 plumes show; it was 3 to 30 mm while it burnt by a turbulent plume's entrainment)
  const lfs = S.smk.map(k => k.Lf).filter(v => v > 0).sort((x, y) => x - y), lf = lfs[lfs.length >> 1] || 0;
  ok(fm > .6 * lf && fm < 1.4 * lf && fm > 20 && fm < 80, `the coating's flame (its gas over 1000 K, burning at its sheet) reaches ${fm.toFixed(1)} mm over the pool (Roper's laminar flame length at its gas flow ${lf.toFixed(1)} mm)`);
  old = S.smk.filter(k => k.t > .5)[0];
  const up = old ? old.p[2] - old.z0 : 0, sp = old ? up / old.t : 0, spread = old ? old.b / up : 0;
  ok(old && sp > 100 && sp < 1000 && spread > .08 && spread < .3, `smoke rises at ${(sp / 1000).toFixed(2)} m/s on average (${up.toFixed(0)} mm in ${old ? old.t.toFixed(2) : '-'} s) and spreads as it goes: radius ${spread.toFixed(2)} of its height (a rising plume's about 0.1 to 0.25)`);
  // without the burning, the gas only cools as it mixes, and there's no flame to speak of
  const keep = W.PK.heat; W.PK.heat = 0; let f0 = []; runRoot({ secs: 3, each: S => { let fh = 0; for (const k of S.smk) if (k.T > 1000) fh = Math.max(fh, k.p[2] - k.z0); f0.push(fh) } }); W.PK.heat = keep;
  const fm0 = f0.slice(-100).sort((x, y) => x - y)[50];
  ok(fm0 < fm / 2, `the flame is the gas burning: with no fuel in it, the hot gas reaches only ${fm0.toFixed(1)} mm (${fm.toFixed(1)} burning)`);
}
// ---- speed: the shortest ripples. A ripple on a flat liquid layer 15 mm wide, in a tank several ripples long, timed against the real rule
// w^2 = (g k + gamma k^3 / rho) tanh(k H) (H the flow's wave depth, 1 mm). Shallow-water flow runs short ripples far too fast and they set
// the step; smoothing them at the grid's scale slows them toward the real rule and cuts the sub-steps, leaving the pool-sized ones alone.
function ripple(detail, lam, reps, noDisp) {
  const S = W.create({ detail, joint: 'plate', T0: 293, noDisp }), mat = W.material(W.STEEL), Tq = mat.M.Tl + 30, eq = mat.eOf(Tq), nz = S.nz;
  const NJ = Math.round(lam * reps / S.dy), ja = (S.ny >> 1) - (NJ >> 1), cols = [], k = 2 * Math.PI * reps / (NJ * S.dy);
  for (let i = 0; i < S.nx; i++) if (Math.abs(S.xc[i]) < 7.5) cols.push(i); const mid = cols.filter(i => Math.abs(S.xc[i]) < 4);
  for (let j = ja; j < ja + NJ; j++) for (const i of cols) { const c = j * S.nx + i; for (let q = 0; q < nz; q++) { S.e[c * nz + q] = eq; S.T[c * nz + q] = Tq } S.zt[c] += .02 * Math.cos(k * (j - ja + .5) * S.dy) }
  const amp = () => { let a = 0; for (let j = ja; j < ja + NJ; j++) for (const i of mid) a += (S.zt[j * S.nx + i] - 6.35) * Math.cos(k * (j - ja + .5) * S.dy); return a };
  const dt = 2e-4, cross = []; let prev = amp(), t = 0, sub = 0;
  for (let f = 0; f < 250; f++) { S.flow(dt); sub += S.flowSteps; t += dt; const a = amp(); if ((prev > 0) !== (a > 0)) cross.push(t - dt * a / (a - prev)); prev = a }
  const real = 2 * Math.PI / Math.sqrt((9810 * k + 1.5 / 7e-6 * k ** 3) * Math.tanh(k));
  return { T: 2 * (cross[cross.length - 1] - cross[0]) / (cross.length - 1), real, sub: sub / 250 / (60 * dt) };
}
if (run('ripples')) {
  const rs = [[4, 4], [2, 6], [1, 10]].map(([lam, reps]) => ({ lam, o: ripple('low', lam, reps, true), n: ripple('low', lam, reps, false) }));
  const line = r => `${r.lam} mm ${(r.o.T * 1e3).toFixed(2)} to ${(r.n.T * 1e3).toFixed(2)} ms (real ${(r.n.real * 1e3).toFixed(2)})`;
  ok(rs.every(r => r.n.T > r.o.T && r.n.T < 1.1 * r.n.real), `smoothing the shortest ripples slows each toward the real rule and not past it by a tenth: ${rs.map(line).join(', ')}`);
  ok(rs[0].n.T / rs[0].o.T < 1.1 && rs[2].n.T / rs[2].o.T > 1.4, `it leaves the pool's size of ripple nearly alone (4 mm: ${(100 * (rs[0].n.T / rs[0].o.T - 1)).toFixed(0)}% slower) and slows the grid's own (1 mm: ${(100 * (rs[2].n.T / rs[2].o.T - 1)).toFixed(0)}%)`);
  ok(rs[0].n.sub < .4 * rs[0].o.sub, `so the flow needs ${rs[0].n.sub.toFixed(0)} sub-steps a 60th of a second at Low, not ${rs[0].o.sub.toFixed(0)}`);
}
if (run('liquid')) {
  const good = runRoot({});
  ok(good.massErr < 1e-6, `liquid mass: metal in the window + left behind + dripped = what was there + what came in + what the rod landed (off by ${good.massErr.toExponential(1)})`);
  ok(good.arcOn > .9 && good.poolW > 3 && good.poolW < 7.5 && good.poolL > 3 && good.poolL < 12,
    `root at 90 A, 2.5 mm/s, 1.6 mm arc: arc on ${(good.arcOn * 100).toFixed(0)}% of the time, pool ${good.poolW.toFixed(1)} mm wide and ${good.poolL.toFixed(1)} long (a root pool's about the rod's size to twice it); ${good.ms.toFixed(1)} ms a frame at Low`);
  ok(good.top > 2 && good.top < 4.5 && good.under < -.05 && good.under > -1.6 && good.holes === 0 && good.fusedL > 0 && good.fusedR > 0 && good.S.dripV === 0,
    `root, finished: top ${good.top.toFixed(2)} mm, inside bead ${(-good.under).toFixed(2)} mm (0.05 to 1.6), fused into both lands (${good.fusedL} and ${good.fusedR} columns), ${good.holes} holes, ${good.S.dripV.toFixed(1)} mm3 dripped through`);
  const hot = runRoot({ amps: 125, v: 1.2 });
  ok(hot.S.dripV > 0 || hot.holes > 0 || hot.under < good.under - .3, `root too hot (125 A, 1.2 mm/s): ${hot.S.dripV.toFixed(1)} mm3 dripped through, ${hot.holes} holes, inside bead ${(-hot.under).toFixed(2)} mm (against ${(-good.under).toFixed(2)})`);
  const cold = runRoot({ amps: 70, v: 5 });
  ok(cold.fusedL + cold.fusedR < good.fusedL + good.fusedR || cold.lof > good.lof || cold.under > -.05,
    `root too cold and fast (70 A, 5 mm/s): fused columns ${cold.fusedL + cold.fusedR} (against ${good.fusedL + good.fusedR}), metal on unmelted steel ${cold.lof} (against ${good.lof}), inside bead ${(-cold.under).toFixed(2)} mm`);
  const over = runRoot({ g: [0, 0, 1] });
  ok(over.under > good.under + .05, `root overhead (6 o'clock): inside bead ${(-over.under).toFixed(2)} mm against ${(-good.under).toFixed(2)} on top (gravity pulls it back out: suck-back)`);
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
if (LIB) module.exports = { runRoot, W }; else { console.log(fails.length ? 'FAILED ' + JSON.stringify(fails) : 'ALL PASS []'); process.exit(fails.length ? 1 : 0) }
