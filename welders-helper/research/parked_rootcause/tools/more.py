# extra ear measures beyond tests/sound_ear.py: pop height spread, interval regularity, band kurtosis, low roar, pop width
import sys, pathlib, numpy as np
sys.path.insert(0, str(pathlib.Path(sys.argv[1]) / "tests")); import sound_ear as E
from scipy.ndimage import minimum_filter1d, maximum_filter1d
from scipy.stats import kurtosis
SR = E.SR
def pops(x):
    y = E.band(x, 400, 15000); e = np.sqrt(np.convolve(y*y, np.ones(32)/32, "same"))[::16]; L = 20*np.log10(e+1e-12)   # 0.5 ms hop
    idx = np.flatnonzero((L == maximum_filter1d(L, 5)) & (L - minimum_filter1d(L, 41) >= 8)); return idx/2000., L[idx], L
def more(x):
    m = {}; t, h, L = pops(x); m["pk/s"] = len(t)/(len(x)/SR)
    hh = h - np.median(L); m["ht med"] = np.median(hh); m["ht 90-10"] = np.percentile(hh, 90)-np.percentile(hh, 10)
    m["top10 over med"] = np.percentile(hh, 95) - np.median(hh)
    iv = np.diff(t); m["iv CV"] = iv.std()/iv.mean() if len(iv) > 2 else 0
    m["crest99"] = np.percentile(L, 99.5) - np.median(L)
    for lo, hi in ((150, 600), (600, 2000), (2000, 6000), (6000, 14000)):
        y = E.band(x, lo, hi); n = SR//20; m[f"k{lo//100}"] = float(np.median([kurtosis(y[i:i+n]) for i in range(0, len(y)-n, n)]))
    X = np.abs(np.fft.rfft(x))**2; f = np.fft.rfftfreq(len(x), 1/SR); bl = lambda a, b: X[(f >= a) & (f < b)].sum()
    m["roar dB"] = 10*np.log10(bl(80, 400)/bl(1000, 4000)); m["hi dB"] = 10*np.log10(bl(6000, 14000)/bl(1000, 4000))
    return m
segs = [a for a in sys.argv[2:]]
rows = {}
for sp in segs:
    lab, _, f = sp.partition("="); x = E.load(f); a = E.measure(x); b = more(x); rows[lab] = (a, b)
keys_a = ["pop share", "pop tilt", "pops/s", "centroid", "echo", "ring ms", "swell dB", "slow 2-8", "floor tilt", "body dB"]
keys_b = list(rows[next(iter(rows))][1].keys())
print(f"{'':12}" + "".join(f"{k[:9]:>10}" for k in keys_a))
for lab, (a, b) in rows.items(): print(f"{lab[:12]:12}" + "".join(f"{a[k]:10.2f}" for k in keys_a))
print(); print(f"{'':12}" + "".join(f"{k[:9]:>10}" for k in keys_b))
for lab, (a, b) in rows.items(): print(f"{lab[:12]:12}" + "".join(f"{b[k]:10.2f}" for k in keys_b))
print(); print("octave bands 125..16k (dB vs own mean)")
for lab, (a, b) in rows.items(): print(f"{lab[:12]:12}" + " ".join(f"{v:5.1f}" for v in a["bands"]))
