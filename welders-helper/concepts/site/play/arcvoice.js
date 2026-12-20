'use strict';
// play/arcvoice.js: M6 of Shad's digital twin (research/digital_twin_plan.md), the arc's sound made from the engine (play/weldphys.js). Nothing
// recorded, no loops. An arc is a small source of sound whose pressure goes as the rate of change of its power, p ~ d(V I)/dt (Cayo and Alfaro);
// the engine logs V I every sub-step (R.pw, about 2,000 a second), so every change it makes (a drop bursting or leaving and the arc's length
// jumping, a short and its relight, the arc shortening as the drop grows) is heard. What the engine can't resolve is stated here:
//  - when inside a sub-step a change happens (the engine says only that it did): at a random moment in it;
//  - how fast the arc's power follows a change (rise, s): the drop's neck breaking and the arc re-rooting, stated 20 microseconds (it was 0.3 ms,
//    which rounded every pop off above about 500 Hz: Shad heard hiss, not crackle; a real root's pops are clicks right up to 14 kHz);
//  - the arc's root jumping about for a moment after each change (a 6010's hydrogen arc is unsteady): the power swinging by kick times the
//    change, as noise dying over dec seconds;
//  - its fry: the power flickering by fry (a fraction of itself), the plasma's own unsteadiness; the arc rides on the drop hanging off the
//    tip, so the fry grows with the drop (in proportion to its radius over rd0, stated) and falls back each time one goes; it rides on the
//    coating's gas surges too (the engine's R.pg, to the power gx), so the crackle comes in clumps and lulls as a real root's does; and the
//    column's unsteadiness grows with its length (the fry in proportion to the arc's length over la0, the root's tight 1.6 mm it was fitted
//    at), and a long column wanders: the fry swells and dips at a few tens of hertz (wander, by how far past la0 it is, stated);
//  - what's between the arc and your ear (the hood, the air): one fixed filter, twelve half-octave bands, measured once against a real 8 inch
//    root heard close (Weld.com's downhill root, TwvLku46I7k 7:15 to 8:30, research/sound_ear.md; until 19 Dec, night, it was fitted to one
//    filmed from metres back, which made it dull and hissy: Shad graded that 4 to 5);
//  - the pipe, measured on that same root: its wall rings as each pop strikes it (ring: notes standing about 4 dB proud at 1,133, 2,750,
//    3,830, 6,110 and 7,180 Hz; 1.1 kHz shows on the same joint's later passes too), and its inside returns the part of the arc that plays
//    through the root (tube: the root's sound comes back 2.2 to 2.7 ms later and again near 5 ms, each repeat about a quarter of the last;
//    on the same joint's hot pass, fill and cap only 0.1, so the rest of it is the pipe through the open root). The repeats are driven by the
//    arc's share through the root (the engine's R.pk), at full strength when that share is a keyhole the core's size (k0: 3.2 mm across under
//    the root's arc, pressure width 1.46 mm, takes 1 - exp(-1.6^2 / (2 1.46^2)) = 0.45 of it); their delays scale with the pipe's inside
//    diameter (pipe, mm; 202.7 for 8 inch standard wall). With no share given, the keyhole is taken as open (keyhole 1).
// kick, dec, fry and the filter were set against the close real root's measures (tests/twin_sound.py --check, tests/sound_ear.py, 19 Dec,
// night): crackle (hits, how far they stand out, how spiky, the share of the sound in pops), tone (every band within 3 dB, the centre about
// 5.5 kHz), the tube (the repeat near 2.4 ms) and the rhythm (the 50 ms level's spread, the clumping).
// render(pw, hs, o, pd, pa, pk, pg) -> Float32Array: pw the power each sub-step (W), hs each sub-step's length (s), pd the drop's radius then
// (mm), pa the arc's length then (mm), pk the arc's share through the root then (0 to 1), pg the coating's gas surge then (about 1).
(function () {
const rng = s => () => (s = s * 16807 % 2147483647) / 2147483647;
// the hood and air for a root, fitted once by tests/twin_sound.py --fit (dB, half-octave bands from 250 Hz to 16 kHz); the pipe's wall notes
// (Hz, quality, dB: 6 dB stands them about 4.5 dB proud, as on the real root) and its inside's repeats (ms on an 8 inch pipe, each one's weight)
const ROOT = { eq: [9.5, 8.5, 4.9, 1.6, 5.0, -2.2, -5.4, -3.1, -1.6, -6.7, -0.7, -15.2], ring: [[1133, 30, 6], [2750, 30, 6], [3830, 25, 6], [6110, 30, 6], [7180, 30, 6]], tube: { d: [2.22, 2.44, 2.69], w: [.14, .17, .14] } };
const ED = [250, 355, 500, 710, 1000, 1400, 2000, 2800, 4000, 5600, 8000, 11000, 16000];
function render(pw, hs, o, pd, pa, pk, pg) {
  o = Object.assign({ sr: 44100, rise: 2e-5, kick: .15, dec: 1e-3, fry: .0018, rd0: .6, fl: 0, thr: 10, ref: 1.275e5, la0: 1.6, wander: .5, wf: 25, seed: 7, gx: 1, eq: ROOT.eq, ring: ROOT.ring, tube: ROOT.tube, pipe: 202.7, keyhole: 1, k0: .45 }, o || {});
  const sr = o.sr, r = rng(o.seed), T = hs.reduce((a, b) => a + b, 0), n = Math.ceil(T * sr) + 2;
  const gauss = () => Math.sqrt(-2 * Math.log(r() + 1e-12)) * Math.cos(2 * Math.PI * r());
  // the power at audio rate. Small changes (under thr watts a sub-step: the drop growing, the tip burning back) are the engine sampling a
  // smooth change, so they're joined smoothly (linear between sub-step centres; held as steps they'd buzz at the engine's own rate). Bigger
  // ones are events: a step taken up at a random moment inside its sub-step, followed with the arc's rise time, and setting the root jumping
  // (kick times the change, dying over dec)
  const ev = [], sm = new Float64Array(pw.length); let t = 0, off = 0;
  for (let k = 0; k < pw.length; k++) { const d = k ? pw[k] - pw[k - 1] : 0; if (Math.abs(d) > o.thr) { ev.push([t + r() * hs[k], d]); off += d } sm[k] = pw[k] - off; t += hs[k] }
  const P = new Float64Array(n), a = 1 - Math.exp(-1 / (sr * o.rise)), ad = Math.exp(-1 / (sr * o.dec));
  const kf = pk ? new Float64Array(n) : null, ak = 1 - Math.exp(-1 / (sr * .005));   // the keyhole's drive each sample, eased over 5 ms (the engine's is per frame)
  let tc = hs[0] / 2, k = 0, e = 0, stp = 0, cur = 0, amp = 0, wn = 0, kv = pk ? (pk[0] || 0) / o.k0 : 0; const aw = 1 - Math.exp(-2 * Math.PI * o.wf / sr), gw = Math.sqrt(2 * sr / (2 * Math.PI * o.wf));
  for (let s = 0; s < n; s++) { const ts = s / sr;
    while (k < pw.length - 1 && tc + (hs[k] + hs[k + 1]) / 2 < ts) { tc += (hs[k] + hs[k + 1]) / 2; k++ }
    const u = k < pw.length - 1 ? Math.min(1, Math.max(0, (ts - tc) / ((hs[k] + hs[k + 1]) / 2))) : 0, base = sm[k] + (k < pw.length - 1 ? (sm[k + 1] - sm[k]) * u : 0);
    while (e < ev.length && ev[e][0] <= ts) { stp += ev[e][1]; amp += o.kick * Math.abs(ev[e][1]); e++ }
    cur += (stp - cur) * a; amp *= ad;
    wn += (gauss() * gw - wn) * aw; const la = pa ? pa[k] || 0 : o.la0, long = Math.max(0, la - o.la0) / o.la0;
    const fr = o.fry * (pd ? o.fl + (pd[k] || 0) / o.rd0 : 1) * (pg ? Math.pow(pg[k] || 1, o.gx) : 1) * (la / o.la0) * Math.max(0, 1 + o.wander * long * wn), Pt = base + cur; P[s] = Pt * (1 + fr * gauss()) + amp * gauss();
    if (kf) { kv += ((pk[k] || 0) / o.k0 - kv) * ak; kf[s] = kv } }
  // pressure: the rate of change of the power
  let x = new Float64Array(n); for (let s = 1; s < n; s++) x[s] = (P[s] - P[s - 1]) * sr;
  // between the arc and the ear: the fitted bands (gains blended smoothly between band centres, in the frequency domain) and the pipe's notes
  x = shape(x, sr, o.eq);
  // the pipe's wall rings as each pop strikes it (every pass), and its inside returns the part of the arc that plays through the root
  for (const [f, q, gdb] of o.ring) { const g = Math.pow(10, gdb / 20) - 1; if (g <= 0) continue; const y = reson(x, sr, f, q); for (let s = 0; s < n; s++) x[s] += g * y[s] }
  if (o.keyhole > 0 && o.tube) { const xin = kf ? x.map((v, s) => v * kf[s] * o.keyhole) : x.map(v => v * o.keyhole), r = tube(xin, sr, o.tube.d.map(ms => ms * o.pipe / 202.7), o.tube.w);
    for (let s = 0; s < n; s++) x[s] += r[s] }
  // one fixed scale (o.ref: the pressure the 90 A root makes shows at 0.1), so a louder arc is louder
  let m = 0; for (let s = 0; s < n; s++) m += x[s] * x[s]; m = Math.sqrt(m / n);
  const out = new Float32Array(n); for (let s = 0; s < n; s++) out[s] = x[s] / o.ref * .1; out.rms = m; return out;
}
// the pipe's inside as repeats: r = sum of w_i (x + r) d_i ms earlier (the root's sound coming back out of the pipe, and back again)
function tube(x, sr, d, w) { const D = d.map(ms => Math.max(1, Math.round(ms * 1e-3 * sr))), r = new Float64Array(x.length);
  for (let s = 0; s < x.length; s++) { let a = 0; for (let i = 0; i < D.length; i++) { const k = s - D[i]; if (k >= 0) a += w[i] * (x[k] + r[k]) } r[s] = a } return r }
// a two-pole resonator at f Hz, quality q, peak gain 1
function reson(x, sr, f, q) { const w = 2 * Math.PI * f / sr, al = Math.sin(w) / (2 * q), b0 = al, a0 = 1 + al, a1 = -2 * Math.cos(w), a2 = 1 - al, y = new Float64Array(x.length);
  let x1 = 0, x2 = 0, y1 = 0, y2 = 0; for (let s = 0; s < x.length; s++) { const v = (b0 * x[s] - b0 * x2 - a1 * y1 - a2 * y2) / a0; x2 = x1; x1 = x[s]; y2 = y1; y1 = v; y[s] = v } return y }
// gains in dB at the twelve bands' centres (log-spaced), interpolated in log frequency, flat outside; done with one big FFT
function shape(x, sr, eq) {
  if (!eq || eq.every(v => !v)) return x;
  let N = 1; while (N < x.length) N <<= 1; const re = new Float64Array(N), im = new Float64Array(N); re.set(x); fft(re, im, false);
  const cs = eq.map((_, j) => Math.log(Math.sqrt(ED[j] * ED[j + 1])));
  for (let k = 0; k <= N / 2; k++) { const f = k * sr / N, lf = Math.log(Math.max(f, 1)); let g;
    if (lf <= cs[0]) g = eq[0]; else if (lf >= cs[cs.length - 1]) g = eq[eq.length - 1]; else { let j = 0; while (cs[j + 1] < lf) j++; const u = (lf - cs[j]) / (cs[j + 1] - cs[j]); g = eq[j] * (1 - u) + eq[j + 1] * u }
    const G = Math.pow(10, g / 20); re[k] *= G; im[k] *= G; if (k > 0 && k < N / 2) { re[N - k] *= G; im[N - k] *= G } }
  fft(re, im, true); return re.slice(0, x.length);
}
function fft(re, im, inv) { const N = re.length;
  for (let i = 1, j = 0; i < N; i++) { let b = N >> 1; for (; j & b; b >>= 1) j ^= b; j ^= b; if (i < j) { [re[i], re[j]] = [re[j], re[i]]; [im[i], im[j]] = [im[j], im[i]] } }
  for (let len = 2; len <= N; len <<= 1) { const ang = 2 * Math.PI / len * (inv ? 1 : -1), wr = Math.cos(ang), wi = Math.sin(ang);
    for (let i = 0; i < N; i += len) { let cr = 1, ci = 0; for (let k = 0; k < len / 2; k++) { const a = i + k, b = a + len / 2, tr = re[b] * cr - im[b] * ci, ti = re[b] * ci + im[b] * cr;
      re[b] = re[a] - tr; im[b] = im[a] - ti; re[a] += tr; im[a] += ti; const nr = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = nr } } }
  if (inv) for (let i = 0; i < N; i++) { re[i] /= N; im[i] /= N } }
const API = { render, ROOT, ED, tube };
if (typeof module !== 'undefined' && module.exports) module.exports = API; else window.ARCVOICE = API;
})();
