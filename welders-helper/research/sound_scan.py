"""Find stretches of real arc with nobody talking in downloaded real welding audio (research/ref/sound/<id>.m4a, gitignored), by the sound
itself and the captions' word times (<id>.en-orig.json3, from yt-dlp --write-auto-subs). Saves each video's window table to <id>_scan.npz
and prints the arc-only stretches of 3 s or more: start, length, hits a second, level, how voice-like.
Usage: python -I research/sound_scan.py [<id> ...] [--min=3]
How a window (1 s, every 0.5 s) is judged:
  arc     hard hits (1 ms bursts over twice the middle level, above 400 Hz; tests/arc_texture.py's count) 15 a second or more, most of the
          energy above 1 kHz, and at least 12 dB over the file's quiet floor
  voice   a caption word inside it (with half a second either side), or a strong pitch (cepstrum peak for 80 to 400 Hz) in most of its frames
"""
import sys, json, subprocess, pathlib, numpy as np
D = pathlib.Path(__file__).resolve().parent / "ref" / "sound"; SR = 32000; W = SR; HOP = SR // 2
MIN = float(next((a[6:] for a in sys.argv if a.startswith("--min=")), 3))
fr = np.fft.rfftfreq(W, 1 / SR)
def talk_spans(vid):
    f = D / f"{vid}.en-orig.json3"
    if not f.exists(): f = D / f"{vid}.en.json3"
    if not f.exists(): return []
    sp = []
    for e in json.loads(f.read_text(encoding="utf-8")).get("events", []):
        txt = "".join(s.get("utf8", "") for s in e.get("segs", []) or []).strip()
        if not txt or txt.startswith("[") and txt.endswith("]"): continue
        t0 = e.get("tStartMs", 0) / 1000; segs = e.get("segs", [])
        offs = [t0 + s.get("tOffsetMs", 0) / 1000 for s in segs if s.get("utf8", "").strip()]
        for o in offs: sp.append((o - .4, o + .8))   # each word: a little before and after
    return sp
def feats(x):
    X = np.fft.rfft(x); P = np.abs(X) ** 2; tot = P[(fr >= 80) & (fr < 12000)].sum() + 1e-20
    hf = P[(fr >= 1000) & (fr < 12000)].sum() / tot
    y = np.fft.irfft(np.where(fr >= 400, X, 0), W); e = np.sqrt(np.convolve(y * y, np.ones(32) / 32, "same"))[::16]
    md = np.median(e) + 1e-12; on = e > 2 * md; hits = len(np.flatnonzero(on[1:] & ~on[:-1]))
    # pitch strength: 64 ms frames, cepstrum of the log spectrum (80 Hz to 3 kHz), peak for 80 to 400 Hz over the frame's spread there
    n = 2048; f2 = np.fft.rfftfreq(n, 1 / SR); band = (f2 >= 80) & (f2 < 3000); ps = []
    for i in range(0, W - n + 1, n):
        S = np.log(np.abs(np.fft.rfft(x[i:i + n] * np.hanning(n))) + 1e-9); S = np.where(band, S - S[band].mean(), 0)
        c = np.abs(np.fft.irfft(S)); q = c[int(SR / 400):int(SR / 80)]; ps.append(q.max() / (np.median(q) + 1e-12))
    return 10 * np.log10(x.var() + 1e-20), hf, hits, float(np.mean(np.array(ps) > 4.5))
def scan(vid):
    f = D / f"{vid}.m4a"
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE)
    buf = np.zeros(0, np.float32); rows = []; t = 0.0
    while True:
        raw = p.stdout.read(HOP * 4 * 8)
        if raw: buf = np.concatenate([buf, np.frombuffer(raw, "<f4")])
        while len(buf) >= W:
            x = buf[:W].astype(np.float64); rows.append((t, *feats(x - x.mean()))); buf = buf[HOP:]; t += HOP / SR
        if not raw: break
    p.wait(); R = np.array(rows); np.savez(D / f"{vid}_scan.npz", R=R); return R
for vid in [a for a in sys.argv[1:] if not a.startswith("--")] or sorted(p.stem for p in D.glob("*.m4a")):
    R = scan(vid); t, lv, hf, hits, pv = R.T; floor = np.percentile(lv, 5); sp = talk_spans(vid)
    talk = np.array([any(a < ti + 1 and b > ti for a, b in sp) for ti in t]) | (pv > .5)
    arc = (hits >= 15) & (hf > .5) & (lv > floor + 12); ok = arc & ~talk
    print(f"== {vid}: {t[-1] / 60:.1f} min, arc {arc.mean() * 100:.0f}% of windows, arc with no voice {ok.mean() * 100:.0f}%, caption words {len(sp)}")
    runs = []; i = 0
    while i < len(ok):
        if ok[i]:
            j = i
            while j + 1 < len(ok) and ok[j + 1]: j += 1
            L = t[j] + 1 - t[i]
            if L >= MIN: runs.append((t[i], L, np.median(hits[i:j + 1]), np.median(lv[i:j + 1]) - floor, np.mean(pv[i:j + 1])))
            i = j + 1
        else: i += 1
    for a, L, h, l, v in runs: print(f"  {int(a) // 60:2d}:{a % 60:04.1f}  {L:5.1f} s  hits {h:4.0f}/s  {l:4.1f} dB over floor  voice-like {v:.2f}")
