"""Ear-like measures of an arc's sound, for Shad's four complaints about the twin's root (19 Dec, graded 4 to 5): hiss not crackle, no pipe or
tube sound, too even (no rhythm), wrong pitch. tests/arc_texture.py's ruler passed and his ear didn't, so these look at what it misses.
Usage: python -I tests/sound_ear.py label=file[@start:seconds] [...] [--png=out.png] [--json=out.json]
Measures (32 kHz mono, over the whole clip):
  crackle   pops/s     1 ms bursts over twice the middle level, above 400 Hz (arc_texture's hits)
            pop dB     how far the median pop's peak stands over the quiet floor (the 10th percentile of the 1 ms level)
            pop share  the share of the sound above 400 Hz carried by the 1 ms moments over 3 times the middle level (crackle; hiss is low)
            floor tilt the quiet moments' (under the middle level) top (4 to 11 kHz) over their middle (0.5 to 2 kHz), dB: hiss is high
  tube      ring ms    how long a big pop takes to die 20 dB (300 Hz to 3 kHz, the median of the top tenth of pops): a hollow tube rings
            peaky dB   how far the long-run spectrum's fine detail stands off its third-octave smooth (300 Hz to 4 kHz): resonances
            echo       the strongest repeat of the 300 Hz to 3 kHz sound 0.7 to 6 ms later (a tube's reflections), 0 to 1
  rhythm    swell dB   the spread of the 50 ms level; slow 2-8 / fast 8-30: the share of the 10 ms level's wobble at those rates (%)
            dips       the share of 20 ms moments over 10 dB under the middle level (pauses, the arc thinning)
  tone      centroid   the spectrum's centre (100 Hz to 14 kHz), Hz; body: 100 to 300 Hz over 1 to 4 kHz, dB
            bands      eight octaves from 125 Hz to 16 kHz, dB against their own average
--png draws each clip's spectrogram (3 s), its 1 ms level and a 0.25 s close look at the sound above 400 Hz, one row a clip, to look at."""
import sys, json, subprocess, numpy as np
SR = 32000
def load(spec):
    f, _, r = spec.partition("@"); a = ["ffmpeg", "-nostdin", "-v", "error"]
    if r: s, d = r.split(":"); a += ["-ss", s, "-t", d]
    x = np.frombuffer(subprocess.run(a + ["-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(np.float64)
    return x - x.mean()
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(np.where((f >= lo) & (f < hi), X, 0), len(x))
def env(y, n): return np.sqrt(np.convolve(y * y, np.ones(n) / n, "same"))
def measure(x):
    m = {}; y = band(x, 400, 15000); e = env(y, 32)[::16]; md = np.median(e) + 1e-12; on = e > 2 * md; st = np.flatnonzero(on[1:] & ~on[:-1])
    m["pops/s"] = len(st) / (len(x) / SR); pk = [e[i:i + 6].max() for i in st]; m["pop dB"] = 20 * np.log10(np.median(pk) / (np.percentile(e, 10) + 1e-12)) if pk else 0
    m["pop share"] = (e[e > 3 * md] ** 2).sum() / (e ** 2).sum()
    # quiet moments' spectrum: 512-sample frames whose level is under the middle
    n = 512; F = np.array([x[i:i + n] * np.hanning(n) for i in range(0, len(x) - n, n // 2)]); S = np.abs(np.fft.rfft(F, axis=1)) ** 2; fq = np.fft.rfftfreq(n, 1 / SR)
    lvl = S[:, (fq >= 400)].sum(1); q = S[lvl < np.median(lvl)].mean(0); lo = q[(fq >= 500) & (fq < 2000)].mean(); hi = q[(fq >= 4000) & (fq < 11000)].mean()
    m["floor tilt"] = 10 * np.log10(hi / lo); ld = S[lvl > np.percentile(lvl, 90)].mean(0); m["pop tilt"] = 10 * np.log10(ld[(fq >= 4000) & (fq < 11000)].mean() / ld[(fq >= 500) & (fq < 2000)].mean())
    # ring: big pops in 300 Hz to 3 kHz, 0.25 ms level, time from the peak to 20 dB under it
    z = band(x, 300, 3000); ez = env(z, 8); mz = np.median(ez); P = []
    i = 0
    while i < len(ez) - 1:
        if ez[i] > 4 * mz:
            j = i + int(.002 * SR); p = i + int(np.argmax(ez[i:j])); k = p
            while k < len(ez) - 1 and ez[k] > ez[p] / 10 and k - p < .03 * SR: k += 1
            P.append((ez[p], (k - p) / SR * 1000)); i = k + int(.001 * SR)
        else: i += 1
    P.sort(reverse=True); top = P[:max(1, len(P) // 10)]; m["ring ms"] = float(np.median([d for _, d in top])) if P else 0
    # peaky: fine spectrum (4 Hz) against its third-octave smooth, 300 Hz to 4 kHz
    N = 8192; Pw = np.zeros(N // 2 + 1)
    for i in range(0, len(x) - N, N // 2): Pw += np.abs(np.fft.rfft(x[i:i + N] * np.hanning(N))) ** 2
    fN = np.fft.rfftfreq(N, 1 / SR); L = 10 * np.log10(Pw + 1e-20); sel = np.flatnonzero((fN >= 300) & (fN < 4000)); sm = np.array([L[(fN >= f / 1.12) & (fN < f * 1.12)].mean() for f in fN[sel]])
    fine = np.convolve(L, np.ones(5) / 5, "same")[sel]; m["peaky dB"] = float(np.std(fine - sm))
    # echo: normalized autocorrelation of the 300 Hz to 3 kHz sound, best between 0.7 and 6 ms
    Z = np.fft.rfft(z, 2 * len(z)); ac = np.fft.irfft(np.abs(Z) ** 2)[:int(.007 * SR)]; ac /= ac[0]; m["echo"] = float(ac[int(.0007 * SR):int(.006 * SR)].max())
    # rhythm
    l50 = 10 * np.log10(np.array([np.mean(x[i:i + 1600] ** 2) for i in range(0, len(x) - 1600, 800)]) + 1e-20); m["swell dB"] = float(np.std(l50))
    e10 = env(x, 320)[::160]; ee = e10 - e10.mean(); E = np.abs(np.fft.rfft(ee * np.hanning(len(ee)))) ** 2; fm = np.fft.rfftfreq(len(ee), 160 / SR); tot = E[(fm >= .5) & (fm < 50)].sum()
    m["slow 2-8"] = 100 * E[(fm >= 2) & (fm < 8)].sum() / tot; m["fast 8-30"] = 100 * E[(fm >= 8) & (fm < 30)].sum() / tot
    l20 = 10 * np.log10(np.array([np.mean(x[i:i + 640] ** 2) for i in range(0, len(x) - 640, 640)]) + 1e-20); m["dips"] = float(np.mean(l20 < np.median(l20) - 10))
    m.update(texture(x))
    # tone
    sp = Pw; t = (fN >= 100) & (fN < 14000); m["centroid"] = float((fN[t] * sp[t]).sum() / sp[t].sum())
    m["body dB"] = 10 * np.log10(sp[(fN >= 100) & (fN < 300)].sum() / sp[(fN >= 1000) & (fN < 4000)].sum())
    oc = [125 * 2 ** k for k in range(8)]; b = np.array([10 * np.log10(sp[(fN >= f / 1.414) & (fN < f * 1.414)].sum() + 1e-20) for f in oc]); m["bands"] = np.round(b - b.mean(), 1).tolist()
    return m
def texture(x):
    """The crackle's texture (9e, 20 Dec; research/parked_rootcause/sound.md): what lies between the pops, and the pops by size. A filter can't
    move a click in time, so these hold across cameras and distances where the tone (the colour) swings.
      pops 10/s, pops 20/s  peaks of the 0.25 ms level above 2 kHz (none bigger within 0.5 ms) standing 10 dB, or 20 dB, over the median of the
                            10 ms around them: the crackle's density by size
      sizzle    the spikiness (excess kurtosis: 0 is smooth hiss, a few is tiny separate clicks) of the 6 to 14 kHz sound in the quiet 10 ms
                moments (the sound above 400 Hz under its median level): the fine crackle between the big pops
      roar      the same for 600 Hz to 2 kHz in the quiet moments: a smooth rush under the pops reads near 0
      gap cv    the spread of the times between 10 dB pops over their mean (1 is random, under 1 more even, over 1 clumped)"""
    from scipy.ndimage import median_filter, maximum_filter1d
    from scipy.stats import kurtosis
    m = {}; T = len(x) / SR
    e = env(band(x, 2000, 15000), 8)[::4]; bg = median_filter(e, 81, mode="nearest") + 1e-12; L = 20 * np.log10(e / bg + 1e-12)   # 8 kHz, 10 ms around
    pk = (e == maximum_filter1d(e, 9)) & (L >= 10); t = np.flatnonzero(pk) / (SR / 4)
    m["pops 10/s"] = len(t) / T; m["pops 20/s"] = int(((e == maximum_filter1d(e, 9)) & (L >= 20)).sum()) / T
    d = np.diff(t); m["gap cv"] = float(d.std() / d.mean()) if len(d) > 2 else 0
    n = 320; y = band(x, 400, 15000); lv = np.array([np.mean(y[i:i + n] ** 2) for i in range(0, len(x) - n, n)]); q = np.flatnonzero(lv < np.median(lv))
    for k, (lo, hi) in (("sizzle", (6000, 14000)), ("roar", (600, 2000))):
        z = band(x, lo, hi); m[k] = float(np.median([kurtosis(z[i * n:(i + 1) * n]) for i in q]))
    return m
def draw(rows, out):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(len(rows), 3, figsize=(16, 2.3 * len(rows)), gridspec_kw={"width_ratios": [3, 2, 2]}, squeeze=False)
    for r, (lab, x) in enumerate(rows):
        s = x[:3 * SR]; n = 512; F = np.array([s[i:i + n] * np.hanning(n) for i in range(0, len(s) - n, 128)]); S = 10 * np.log10(np.abs(np.fft.rfft(F, axis=1)) ** 2 + 1e-20).T
        S -= np.percentile(S, 99.5); a = ax[r][0]; a.imshow(S, origin="lower", aspect="auto", vmin=-60, vmax=0, cmap="magma", extent=[0, len(s) / SR, 0, SR / 2000]); a.set_ylim(0, 14)
        a.set_ylabel("kHz"); a.set_title(lab, loc="left", fontsize=9)
        y = band(s, 400, 15000); e = 20 * np.log10(env(y, 32)[::16] + 1e-9); e -= np.median(e); a = ax[r][1]; a.plot(np.arange(len(e)) / 2000, e, lw=.4); a.set_ylim(-20, 25); a.set_xlim(0, 1.5); a.set_title("1 ms level over the middle, dB (1.5 s)", fontsize=8)
        a = ax[r][2]; w = y[int(.5 * SR):int(.75 * SR)]; a.plot(np.arange(len(w)) / SR * 1000, w / (np.abs(w).max() + 1e-12), lw=.3); a.set_title("0.25 s close look, above 400 Hz", fontsize=8); a.set_xlabel("ms")
    fig.tight_layout(); fig.savefig(out, dpi=72); plt.close(fig)
if __name__ == "__main__":
    specs = [a for a in sys.argv[1:] if not a.startswith("--")]; opt = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
    rows = []; res = {}
    for sp in specs:
        lab, _, f = sp.partition("="); x = load(f); rows.append((lab, x)); res[lab] = measure(x)
    keys = [k for k in res[next(iter(res))] if k != "bands"]
    print(f"{'':14}" + "".join(f"{k:>11}" for k in keys) + "   bands 125 Hz to 16 kHz")
    for lab, m in res.items(): print(f"{lab[:14]:14}" + "".join(f"{m[k]:11.2f}" for k in keys) + "   " + " ".join(f"{v:5.1f}" for v in m["bands"]))
    if opt.get("png"): draw(rows, opt["png"]); print("picture:", opt["png"])
    if opt.get("json"): open(opt["json"], "w").write(json.dumps(res, indent=1))
