# mean RGB in a small box (x,y,half) for each listed point
import sys
import numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert("RGB"), np.int32)
for s in sys.argv[2:]:
    x, y, h = map(int, s.split(","))
    print(s, np.round(a[y - h:y + h + 1, x - h:x + h + 1].reshape(-1, 3).mean(0)).astype(int))
