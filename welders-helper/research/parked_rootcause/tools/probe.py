import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd

def panel(path, box=None):
    im = Image.open(path).convert('RGB')
    if box: im = im.crop(box)
    return np.asarray(im).astype(np.float32)

def measure(name, a):
    L = .2126 * a[..., 0] + .7152 * a[..., 1] + .0722 * a[..., 2]
    white = a.min(axis=2) >= 235
    lab, n = nd.label(white)
    if n == 0:
        print(name, 'no white'); return
    sizes = nd.sum(white, lab, range(1, n + 1)); k = 1 + int(np.argmax(sizes)); blob = lab == k
    Aw = blob.sum(); allw = white.sum()
    dt = nd.distance_transform_edt(blob); thick = 2 * dt.max()
    ys, xs = np.nonzero(blob); pts = np.stack([xs, ys], 1)
    # max Feret length (coarse: sample)
    idx = np.random.default_rng(0).choice(len(pts), min(len(pts), 1500), replace=False); p = pts[idx]
    d = np.sqrt(((p[:, None, :] - p[None, :, :]) ** 2).sum(-1)); Lf = d.max()
    # soft margin: pixels within 40 px outside the white blob with luminance 128..234, per unit perimeter
    near = nd.binary_dilation(blob, iterations=40) & ~white
    soft = near & (L >= 128) & (L < 235)
    per = (blob & ~nd.binary_erosion(blob)).sum()
    margin = soft.sum() / max(per, 1)
    # the glow round it: within 3 blob-thicknesses, not white, red channel over 70 (orange/pink, the pool and bead)
    zone = nd.binary_dilation(blob, iterations=int(max(3 * thick, 20))) & ~white
    glow = zone & (a[..., 0] > 70)
    gc = a[glow].mean(0) if glow.sum() else np.zeros(3)
    dark = (L < 25).mean()
    print(f'{name:34s} white {Aw:7d}px (all {allw:7d}) thick {thick:5.1f} len {Lf:6.1f} thick/len {thick/Lf:4.2f} '
          f'softmargin {margin:5.1f}px ({margin/thick:4.2f} of thick) glow/white area {glow.sum()/Aw:5.2f} glow rgb {gc.round(0)} '
          f'r:g {gc[0]/max(gc[1],1):4.2f} dark {dark:4.2f}')

R = 'C:/Users/SHADHUNTER/AlbertanCoder/welders-helper/'
jobs = [
    ('REAL 4fu_0155', R + 'research/ref/lens/root/4fuSXbIuuiU_0155.jpg', None),
    ('REAL 4fu_0160', R + 'research/ref/lens/root/4fuSXbIuuiU_0160.jpg', None),
    ('REAL 4fu_0115', R + 'research/ref/lens/root/4fuSXbIuuiU_0115.jpg', None),
    ('REAL 4fu_0120', R + 'research/ref/lens/root/4fuSXbIuuiU_0120.jpg', None),
    ('REAL i7lx_0095', R + 'research/ref/lens/cool/i7lxXL1ydFA_0095.jpg', None),
    ('REAL Sg_0070', R + 'research/ref/lens/root/SgLNm3KNdJI_0070.jpg', (300, 200, 1920, 1080)),
    ('light1_after4', R + 'concepts/site/out/lab/light1_after4.jpg', None),
    ('light1_after1', R + 'concepts/site/out/lab/light1_after1.jpg', None),
    ('c1_after4', R + 'concepts/site/out/lab/c1_after4.jpg', None),
    ('m25_after4 5.1s', R + 'concepts/site/out/lab/m25_after4.jpg', (0, 40, 960, 540)),
    ('m25_after4 5.9s', R + 'concepts/site/out/lab/m25_after4.jpg', (0, 580, 960, 1080)),
    ('m8_bead_after4', R + 'concepts/site/out/lab/m8_bead_after4.jpg', None),
    ('lens2_after4 shade9', R + 'concepts/site/out/lab/lens2_after4.jpg', (0, 40, 960, 540)),
    ('lens2_after4 shade13', R + 'concepts/site/out/lab/lens2_after4.jpg', (960, 580, 1920, 1080)),
]
for n, p, b in jobs:
    try: measure(n, panel(p, b))
    except Exception as e: print(n, 'ERR', e)
