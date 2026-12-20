# per band: how steady is it? the median 10 ms level against the mean power (dB): near -1.5 for a steady roar or hiss, far under for clicks
import sys, pathlib, numpy as np
sys.path.insert(0, str(pathlib.Path(sys.argv[1]) / "tests")); import sound_ear as E
SR = E.SR; B = ((150, 600), (600, 2000), (2000, 6000), (6000, 14000))
print(f"{'':12}" + "".join(f"{f'{a}-{b}':>12}" for a, b in B) + "   (median 10 ms level minus mean, dB)")
for sp in sys.argv[2:]:
    lab, _, f = sp.partition("="); x = E.load(f); v = []
    for lo, hi in B:
        y = E.band(x, lo, hi); n = SR // 100; p = np.array([np.mean(y[i:i+n]**2) for i in range(0, len(y)-n, n)]); v.append(10*np.log10(np.median(p)/p.mean()))
    print(f"{lab[:12]:12}" + "".join(f"{q:12.1f}" for q in v))
