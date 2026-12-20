# Is the sound between the big pops hiss (Gaussian) or fine crackle (many small clicks)? And how are pop sizes spread?
import sys, pathlib, numpy as np
sys.path.insert(0, str(pathlib.Path(sys.argv[1]) / "tests")); import sound_ear as E
from scipy.stats import kurtosis
from scipy.ndimage import minimum_filter1d, maximum_filter1d
SR = E.SR
def m(x):
    out = {}
    for lo, hi in ((600, 2000), (2000, 6000), (6000, 14000)):
        y = E.band(x, lo, hi); n = int(.010*SR); W = np.array([y[i:i+n] for i in range(0, len(y)-n, n)]); r = np.sqrt((W**2).mean(1))
        q = W[r < np.percentile(r, 50)]   # the quieter half of 10 ms windows
        out[f"floorK{lo//1000}k"] = float(np.median(kurtosis(q, axis=1)))
    # pops of every size: local peaks of the 0.5 ms level above 2 kHz and how far they stand over their 10 ms floor
    y = E.band(x, 2000, 14000); e = np.sqrt(np.convolve(y*y, np.ones(16)/16, "same"))[::8]; L = 20*np.log10(e+1e-12)   # 0.25 ms hop
    pk = (L == maximum_filter1d(L, 5)); st = L - minimum_filter1d(L, 41)
    for th in (3, 6, 10, 15, 20): out[f">{th}dB/s"] = float(((st >= th) & pk).sum()/(len(x)/SR))
    return out
rows = {}
for sp in sys.argv[2:]:
    lab, _, f = sp.partition("="); rows[lab] = m(E.load(f))
ks = list(next(iter(rows.values())).keys()); print(f"{'':12}" + "".join(f"{k:>10}" for k in ks))
for lab, v in rows.items(): print(f"{lab[:12]:12}" + "".join(f"{v[k]:10.2f}" for k in ks))
