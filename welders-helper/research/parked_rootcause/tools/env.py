import sys, wave, numpy as np
w = wave.open(sys.argv[1]); x = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float)/32768; sr = w.getframerate()
h = sr//4
for i in range(0, len(x)-h, h):
    s = x[i:i+h]; print(f"{i/sr:5.2f} rms {20*np.log10(np.sqrt((s**2).mean())+1e-9):6.1f} dBFS  peak {20*np.log10(np.abs(s).max()+1e-9):6.1f}")
