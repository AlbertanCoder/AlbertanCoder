// Probe for step 9a(2) try 3: spatter burning in the air and bursting (play/weldphys.js, PK and step 7). Numbers only, nothing drawn.
//   node tests/spatter_burn.js [--fit]          one fine drop at rest in still air: its temperature as it burns, and with no burning
//   node tests/spatter_burn.js --root[=secs]     a 90 A root: bursts a second, pieces, their sizes, speeds and temperatures, where they burst
//   --fit prints the eta that makes a 50 um drop's burning temperature 2,500 K (the measured burning iron particle in air)
const W = require(require('path').join(__dirname, '..', 'concepts', 'site', 'play', 'weldphys.js')), PK = W.PK;
const A = process.argv.slice(2), arg = (k, d) => { const a = A.find(x => x === '--' + k || x.startsWith('--' + k + '=')); return a == null ? d : a.includes('=') ? a.split('=')[1] : true };
const mat = W.material(W.STEEL), SB = 5.67e-14, Ta = 293;
if (arg('fit')) {
  // at rest (Re 0, Nu 2), the burning temperature T: heat in eta hc As Yo2 QO / cp equals radiation plus convection
  for (const d of [.03, .05, .1, .3]) { const r = d / 2, T = 2500, Tf = (T + Ta) / 2, kA = PK.kA * (Tf / 293) ** .8, hc = 2 * kA / d, As = 4 * Math.PI * r * r;
    const loss = (PK.eps * SB * (T ** 4 - Ta ** 4) + hc * (T - Ta)) * As, gain1 = hc * As * PK.Yo2 / PK.cp * PK.QO;
    console.log(`${(d * 1000).toFixed(0)} um at rest: eta for a 2,500 K burn ${(loss / gain1).toFixed(3)} (radiation's share of the loss ${(PK.eps * SB * (T ** 4 - Ta ** 4) * As / loss * 100).toFixed(0)}%)`) }
}
// one drop, launched at 2,500 K, alone in still air far from anything; returns its temperature every ms and when it burnt out
const one = (d, v, eta) => { const keep = PK.eta; if (eta != null) PK.eta = eta;
  const S = W.create({ detail: 'low', joint: 'vee', T0: 293 }); S.g = [0, 0, 0]; S.draft = [0, 0, 0];
  const r = d / 2; S.addSpatter([{ p: [0, 0, 20000], v: [v, 0, 0], r, T: 2500 }]); const k = S.spk[0]; k.xO = Infinity;
  const out = []; let tOut = null, Tmax = 0;
  for (let i = 0; i < 400 && S.spk.length; i++) { S.partStep(1e-3); if (!S.spk[0]) break; const q = S.spk[0]; out.push(q.T); Tmax = Math.max(Tmax, q.T); if (tOut == null && q.fe <= 0) tOut = (i + 1) }
  PK.eta = keep; return { out, tOut, Tmax, left: S.spk.length } };
for (const [d, v] of [[.05, 0], [.05, 3000], [.1, 3000], [.3, 4000]]) {
  const b = one(d, v), c = one(d, v, 0), at = ms => (b.out[ms - 1] || 0).toFixed(0), atc = ms => (c.out[ms - 1] || 0).toFixed(0);
  console.log(`${(d * 1000).toFixed(0)} um at ${(v / 1000).toFixed(1)} m/s: burning ${at(1)} ${at(5)} ${at(20)} ${at(50)} ${at(100)} K at 1, 5, 20, 50, 100 ms, peak ${b.Tmax.toFixed(0)}, iron gone at ${b.tOut == null ? '-' : b.tOut + ' ms'}${b.left ? '' : ' (gone)'}; not burning ${atc(1)} ${atc(5)} ${atc(20)} ${atc(50)} K`) }
const RS = arg('root'); if (RS) {
  const secs = RS === true ? 4 : +RS, S = W.create({ detail: 'low', joint: 'vee', T0: 293, gap: 2, land: 1.6 }), R = W.rod(S, '6010-1/8', { amps: 90, dig: .3 }, { seed: 5 });
  const th = 15 * Math.PI / 180, d = [0, -Math.sin(th), -Math.cos(th)], dt = 1 / 60; let y = 0, t = 0, tz = 1.6;
  const seen = new Set(), pieces = [], bursts = []; let lastB = 0;
  while (t < secs) { y += 2.5 * dt; t += dt;
    if (t >= .1) { if (R.state === 'arc') tz += .25 * (1.6 - R.La); else if (R.state === 'short' || R.state === 'stuck') tz += .08; else tz -= .1; tz = Math.max(0, Math.min(12, tz)) }
    const tip = t < .1 ? [1.2, y, 1.5] : [0, y, tz]; R.step(dt, { h: [tip[0] - d[0] * R.L, tip[1] - d[1] * R.L, tip[2] - d[2] * R.L], d, g: [0, 0, -1] });
    const arc = R.root || R.tip;
    if (S.spkAcc.bursts > lastB && arc) { // where the new bursts' pieces are now (just born this frame: within a frame of the burst point)
      for (const k of S.spk) if (k.c === 0 && k.t < dt && !seen.has(k)) { seen.add(k); pieces.push({ d: 2 * k.r, v: Math.hypot(...k.v), T: k.T, dist: Math.hypot(k.p[0] - arc[0], k.p[1] - arc[1], k.p[2] - arc[2]) }) }
      bursts.push(S.spkAcc.bursts - lastB); lastB = S.spkAcc.bursts }
    for (const k of S.spk) if (k.c === 0 && seen.has(k)) { /* tracked */ } }
  const a = S.spkAcc, bal = S.spkBalance(), med = (l, f) => { const s = l.map(f).sort((x, y) => x - y); return s.length ? s[s.length >> 1] : NaN }, pct = (l, f, q) => { const s = l.map(f).sort((x, y) => x - y); return s.length ? s[Math.floor(q * (s.length - 1))] : NaN };
  console.log(`root ${secs} s at 90 A: ${a.bursts} bursts (${(a.bursts / secs).toFixed(1)} a second) throwing ${a.pieces} pieces; launched ${(a.launched * 1e6).toFixed(1)} mg, oxygen burnt in ${(a.ox * 1e6).toFixed(2)} mg, dust ${(a.dust * 1e6).toFixed(2)} mg; books off by ${((bal.sum - bal.launched) / bal.launched).toExponential(1)}; in the air now ${S.spk.length}`);
  console.log(`pieces just born: diameter median ${(med(pieces, p => p.d) * 1000).toFixed(0)} um (10% ${(pct(pieces, p => p.d, .1) * 1000).toFixed(0)}, 90% ${(pct(pieces, p => p.d, .9) * 1000).toFixed(0)}), speed median ${(med(pieces, p => p.v) / 1000).toFixed(2)} m/s, temperature median ${med(pieces, p => p.T).toFixed(0)} K, bursting ${med(pieces, p => p.dist).toFixed(1)} mm from the arc (10% ${pct(pieces, p => p.dist, .1).toFixed(1)}, 90% ${pct(pieces, p => p.dist, .9).toFixed(1)})`);
  const near = pieces.filter(p => p.dist < 15).length; console.log(`pieces born within 15 mm of the arc: ${near} (${(near / secs).toFixed(0)} a second)`);
}
