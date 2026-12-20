# vertical profile (R,G,B) at column x from y0 to y1, and the peak over the median of the profile
import sys
import numpy as np
from PIL import Image
f, x, y0, y1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
a = np.asarray(Image.open(f).convert("RGB"), np.int32)
col = a[y0:y1, x - 1:x + 2].mean(1)   # 3 px wide
lum = col.mean(1); k = int(lum.argmax()); base = np.median(col, 0)
print(f.split("/")[-1], "x", x, "peak at y", y0 + k, "peak RGB", np.round(col[k]).astype(int), "base RGB", np.round(base).astype(int), "over base", np.round(col[k] - base).astype(int))
print("  lum:", " ".join(str(int(v)) for v in lum))
