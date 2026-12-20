import sys, wave, numpy as np
w = wave.open(sys.argv[1]); x = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float)/32768; sr = w.getframerate()
a, b = float(sys.argv[2]), float(sys.argv[3]); x = x[int(a*sr):int(b*sr)]; n = int(.05*sr)
L = np.array([10*np.log10(np.mean(x[i:i+n]**2)+1e-15) for i in range(0, len(x)-n, n)])
print(sys.argv[2], sys.argv[3], "50ms levels min/p10/med/p90/max", np.round(np.percentile(L,[0,10,50,90,100]),1))
low = np.flatnonzero(L < np.median(L)-8); print("windows >8 dB under middle at s:", np.round(a+low*.05,2)[:40])
