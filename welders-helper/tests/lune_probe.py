# The white crescent (lune) on a through-the-lens picture, measured (step 9c; from research/parked_rootcause/tools/probe.py, made reusable).
#   python -I tests/lune_probe.py <picture> [<picture> ...] [--box=x0,y0,x1,y1] [--tile=k of a 2-across sheet of 960x540 views, 0 first]
# For each: the largest blob where every colour is 235 or more (the clipped white); its thickness (twice its deepest point from its edge) over its
# length (its two furthest points apart); its soft edge (pixels 128 to 234 bright within 40 px outside it, per pixel of its edge, over its
# thickness); the glow round it (not white, red over 70, within three thicknesses) as a share of the white's area and its colour; the share of
# the frame near black. The real frames (light_lens_pool.md): thickness over length 0.21 to 0.52, soft edge 0.09 to 0.27, glow 1.3 to 6 times,
# red over green 0.9 to 1.4, 72 to 84% near black.
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
A = sys.argv[1:]; arg = lambda k: next((a[len(k) + 3:] for a in A if a.startswith('--' + k + '=')), None)
def measure(name, a):
    L = .2126 * a[..., 0] + .7152 * a[..., 1] + .0722 * a[..., 2]; white = a.min(axis=2) >= 235
    lab, n = nd.label(white)
    if n == 0: print(f'{name:28s} no white'); return None
    sizes = nd.sum(white, lab, range(1, n + 1)); blob = lab == 1 + int(np.argmax(sizes)); Aw = blob.sum()
    thick = 2 * nd.distance_transform_edt(blob).max()
    ys, xs = np.nonzero(blob); pts = np.stack([xs, ys], 1); p = pts[np.random.default_rng(0).choice(len(pts), min(len(pts), 1500), replace=False)]
    Lf = np.sqrt(((p[:, None, :] - p[None, :, :]) ** 2).sum(-1)).max()
    near = nd.binary_dilation(blob, iterations=40) & ~white; soft = near & (L >= 128) & (L < 235); per = (blob & ~nd.binary_erosion(blob)).sum()
    margin = soft.sum() / max(per, 1)
    zone = nd.binary_dilation(blob, iterations=int(max(3 * thick, 20))) & ~white; glow = zone & (a[..., 0] > 70)
    gc = a[glow].mean(0) if glow.sum() else np.zeros(3)
    r = dict(white=int(Aw), thick=thick, len=Lf, tl=thick / Lf, soft=margin / thick, glow=glow.sum() / Aw, rg=gc[0] / max(gc[1], 1), dark=(L < 25).mean())
    print(f"{name:28s} white {Aw:6d}px thick {thick:5.1f} len {Lf:6.1f} thick/len {r['tl']:4.2f} soft edge {r['soft']:4.2f} of thick  glow {r['glow']:5.2f}x  "
          f"glow rgb {gc.round(0)} r:g {r['rg']:4.2f}  dark {r['dark']:4.2f}")
    return r
for f in [a for a in A if not a.startswith('--')]:
    im = Image.open(f).convert('RGB')
    if arg('tile') is not None: k = int(arg('tile')); im = im.crop(((k % 2) * 960, (k // 2) * 540, (k % 2) * 960 + 960, (k // 2) * 540 + 540))
    if arg('box'): im = im.crop(tuple(int(v) for v in arg('box').split(',')))
    measure(f.replace('\\', '/').split('/')[-1] + (f" t{arg('tile')}" if arg('tile') else ''), np.asarray(im).astype(np.float32))
