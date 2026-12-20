# Faint-line stats in dark parts of an image (optionally a crop x0,y0,x1,y1 and a resize width):
# how many line pixels, their brightness over the local background (levels), and their colour over the background
import sys
import numpy as np
from PIL import Image, ImageFilter
f = sys.argv[1]; crop = tuple(map(int, sys.argv[2].split(","))) if len(sys.argv) > 2 and sys.argv[2] != "-" else None
w = int(sys.argv[3]) if len(sys.argv) > 3 else 0
im = Image.open(f).convert("RGB")
if crop: im = im.crop(crop)
if w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
g = im.convert("L"); a = np.asarray(g, np.float32); bg = np.asarray(g.filter(ImageFilter.MedianFilter(9)), np.float32)
rgb = np.asarray(im, np.float32); bgr = np.stack([np.asarray(im.getchannel(c).filter(ImageFilter.MedianFilter(9)), np.float32) for c in range(3)], -1)
r = a - bg; m = (r > 5) & (bg < 45) & (a < 200)
print(f.split("/")[-1].split("\\")[-1], im.size, "line px", int(m.sum()), "frac %.4f" % (m.mean()))
if m.sum():
    print("  over bg: median %.1f p90 %.1f max %.1f" % (np.median(r[m]), np.percentile(r[m], 90), r[m].max()))
    d = (rgb - bgr)[m]; print("  colour over bg (R,G,B) median", np.round(np.median(d, 0), 1), " bg level", round(float(np.median(bg[m])), 1))
