# For each frame: thin faint line pixels in the dark part of the frame (residual over a 15px median, 6..60 levels, background under 50)
import sys, pathlib
import numpy as np
from PIL import Image, ImageFilter
d = pathlib.Path(sys.argv[1]); fs = sorted(d.glob("*.jpg"))
for f in fs:
    im = Image.open(f).convert("L").resize((960, 540))
    a = np.asarray(im, dtype=np.float32)
    bg = np.asarray(im.filter(ImageFilter.MedianFilter(15)), dtype=np.float32)
    r = a - bg
    m = (r > 6) & (r < 60) & (bg < 50)
    # ignore a disc round the brightest area (the arc's glare)
    ys, xs = np.nonzero(a > 240)
    if len(ys):
        cy, cx = ys.mean(), xs.mean(); Y, X = np.mgrid[0:540, 0:960]; m &= ((Y - cy) ** 2 + (X - cx) ** 2) > 150 ** 2
    print(f.name, int(m.sum()), "floor", int(np.percentile(a, 20)), "med", int(np.median(a)))
