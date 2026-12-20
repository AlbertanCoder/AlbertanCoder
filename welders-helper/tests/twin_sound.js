// M6 of Shad's digital twin: runs the engine (play/weldphys.js) on a root with a steady hand, as the weld lab does, and makes the arc's sound
// from its power log (play/arcvoice.js). Writes a 16-bit WAV. Measured by tests/twin_sound.py.
//   node tests/twin_sound.js <out.wav> [--arc=1.6] [--amps=90] [--secs=7] [--rod=6010-1/8] [--gap=2.0] [--land=1.6] [--v=2.5] (travel, mm/s) [--keyhole] (the pipe's notes from the engine's own opening, not taken as open) [--pk=0.45] (a stand-in opening: that share, steady) [--o={"fry":.003}] (arcvoice settings, JSON)
//   [--push=3 --pushAt=3] (about to stick: from pushAt seconds the hand pushes the rod in at push mm/s and never backs off; writes <out>.json
//   with the engine's shorts each quarter second and when it stuck, timed from the sound's start)
//   [--hand=0.4 --tremor=0.1] a real hand: the arc length it aims for wanders slowly and shakes (mm, spread); steady by default
//   [--log=f.json] save the engine's log (power, sub-steps, drop, arc length, share through the root); [--from=f.json] make the sound from a saved
//   log without running the engine (for trying arcvoice settings quickly)
const path = require('path'), fs = require('fs');
const W = require(path.join(__dirname, '..', 'concepts', 'site', 'play', 'weldphys.js')), V = require(path.join(__dirname, '..', 'concepts', 'site', 'play', 'arcvoice.js'));
const arg = (k, d) => { const a = process.argv.find(x => x.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d };
const out = process.argv[2], arcL = +arg('arc', 1.6), amps = +arg('amps', 90), secs = +arg('secs', 7), o = JSON.parse(arg('o', '{}'));
const S = W.create({ detail: arg('detail', 'medium'), joint: 'vee', T0: 293, gap: +arg('gap', 2.0), land: +arg('land', 1.6) });
const R = W.rod(S, arg('rod', '6010-1/8'), { amps, dig: .3 }, Object.assign({ seed: +arg('seed', 5) }, arg('surge', null) != null ? { surge: +arg('surge') } : {}, arg('burstRand', null) != null ? { burstRand: +arg('burstRand') } : {}));
const th = 15 * Math.PI / 180, d = [0, -Math.sin(th), -Math.cos(th)], dt = 1 / 60;
// a real hand (--hand=mm, --tremor=mm): the arc length it aims for wanders slowly (0.6 to 2.6 Hz, the hand's own corrections, spread hand mm)
// and shakes (a hand's tremor, about 9.5 Hz, spread tremor mm); steady by default
const hand = +arg('hand', 0), trem = +arg('tremor', 0), HF = [[.6, 1.3], [1.1, 4.0], [1.7, 2.2], [2.6, 5.1]];
const aim = t => Math.max(.4, arcL + hand * Math.SQRT2 / 2 * HF.reduce((a, [f, p]) => a + Math.sin(2 * Math.PI * f * t + p), 0) + trem * Math.SQRT2 * Math.sin(2 * Math.PI * 9.5 * t + .7) * (1 + .3 * Math.sin(2 * Math.PI * .7 * t)));
const v = +arg('v', 2.5), push = +arg('push', 0), pushAt = +arg('pushAt', 3), tl = { win: .25, shorts: [], stuckAt: null }; let y = 0, t = 0, tz = arcL; const pw = [], hs = [], pd = [], pa = [], pk = [], pg = [], pf = [], st = { shorts: 0, bursts: 0, falls: 0 }, s0 = {};
const from = arg('from', null); if (from) { const L = JSON.parse(fs.readFileSync(from, 'utf8')); pw.push(...L.pw); hs.push(...L.hs); pd.push(...L.pd); pa.push(...L.pa); pk.push(...L.pk); if (L.pg) pg.push(...L.pg); if (L.pf) pf.push(...L.pf); t = secs; s0.t = 0; Object.assign(R, { bursts: 0, shorts: 0, falls: 0 }); Object.assign(s0, { bursts: 0, shorts: 0, falls: 0 }); t = L.T }
while (!from && t < secs) { if (!(push && tl.stuckAt != null)) y += v * dt; t += dt;
  if (push && t >= pushAt) { if (tl.stuckAt == null) tz = Math.max(0, tz - push * dt) }   // once it sticks the hand freezes, as a welder's does
  else if (t >= .1) { if (R.state === 'arc') tz += .25 * (aim(t) - R.La); else if (R.state === 'short' || R.state === 'stuck') tz += .08; else tz -= .1; tz = Math.max(0, Math.min(12, tz)) }
  const tip = t < .1 ? [1.2, y, 1.5] : [0, y, tz];
  if (t > 1 && !s0.t) Object.assign(s0, { t, shorts: R.shorts, bursts: R.bursts, falls: R.falls });
  R.step(dt, { h: [tip[0] - d[0] * R.L, tip[1] - d[1] * R.L, tip[2] - d[2] * R.L], d, g: [0, 0, -1] });
  if (t > 1) { for (let q = 0; q < R.pw.length; q++) { pw.push(R.pw[q]); hs.push(R.subH); pd.push(R.pd[q]); pa.push(R.pa[q]); pk.push(R.pk[q]); pg.push(R.pg[q]); pf.push(R.pf[q]) }
    const w = Math.floor((t - s0.t) / tl.win); tl.shorts[w] = (tl.shorts[w] || 0) + R.shorts - (tl.last == null ? s0.shorts : tl.last); tl.last = R.shorts;
    if (R.state === 'stuck' && tl.stuckAt == null) tl.stuckAt = +(t - s0.t).toFixed(3) } }
const pkc = arg('pk', null), x = V.render(pw, hs, o, pd, pa, pkc != null ? pk.map(() => +pkc) : process.argv.includes('--keyhole') ? pk : null, pg.length ? pg : null, pf.length ? pf : null), b = Buffer.alloc(44 + x.length * 2), sr = o.sr || 44100;
b.write('RIFF', 0); b.writeUInt32LE(36 + x.length * 2, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22); b.writeUInt32LE(sr, 24); b.writeUInt32LE(sr * 2, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(x.length * 2, 40);
for (let i = 0; i < x.length; i++) b.writeInt16LE(Math.max(-32767, Math.min(32767, Math.round(x[i] * 32000))), 44 + i * 2);
fs.writeFileSync(out, b); if (arg('log', null)) fs.writeFileSync(arg('log'), JSON.stringify({ pw, hs, pd, pa, pk, pg, pf, T: t - s0.t })); if (push) fs.writeFileSync(out.replace(/\.wav$/, '') + '.json', JSON.stringify({ win: tl.win, shorts: Array.from(tl.shorts, v => v || 0), stuckAt: tl.stuckAt, state: R.state }));
const T = t - s0.t; console.log(`wrote ${out}: ${(x.length / sr).toFixed(1)} s; the engine: ${((R.bursts - s0.bursts) / T).toFixed(0)} bursts, ${((R.shorts - s0.shorts) / T).toFixed(0)} shorts, ${((R.falls - s0.falls) / T).toFixed(0)} drops falling a second; mean ${(pw.reduce((a, v) => a + v, 0) / pw.length).toFixed(0)} W, the drop up to ${Math.max(...pd).toFixed(2)} mm; through the root ${(pk.reduce((a, v) => a + v, 0) / pk.length).toFixed(3)} of the arc`);
