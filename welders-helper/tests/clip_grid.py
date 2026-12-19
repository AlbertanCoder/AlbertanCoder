# Four frames of a clip, evenly spaced, in a 2 x 2 grid at the clip's own size: one picture of a motion for tests/pair.py and the judge.
#   python -I tests/clip_grid.py <frames folder> <out.jpg> [--every=12] [--start=0] [--size=960x540]
# The same spacing for the before, the after and the real clip keeps the pick fair (no hand-picked frames).
import sys, pathlib
from PIL import Image
A = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = lambda k, d: next((a[len(k) + 3:] for a in sys.argv if a.startswith(f"--{k}=")), d)
fs = sorted(pathlib.Path(A[0]).glob("*.jpg")); ev, st = int(opt("every", 12)), int(opt("start", 0)); W, H = map(int, opt("size", "960x540").split("x"))
pick = [fs[min(len(fs) - 1, st + k * ev)] for k in range(4)]
g = Image.new("RGB", (W, H), (0, 0, 0))
for k, f in enumerate(pick): g.paste(Image.open(f).convert("RGB").resize((W // 2, H // 2)), ((k % 2) * (W // 2), (k // 2) * (H // 2)))
g.save(A[1], quality=90); print("saved", A[1], [f.name for f in pick])
