# One before and after picture for the judge and the before and after page: the before on top, the after under it, each with a label.
#   python -I tests/pair.py <before.jpg> <after.jpg> <out name> [--title="What changed"]
# Output: reports/before_after/pairs/<out name>.jpg, and a copy in Desktop\Before-After\Welders-Helper\<date>_<out name>.jpg (Shad, 19 Dec:
# every pair goes in that one folder and nothing is ever opened on his screen; the morning summary names only the parked ones)
import sys, pathlib
from PIL import Image, ImageDraw, ImageFont
P = pathlib.Path(__file__).resolve().parent.parent
A = [a for a in sys.argv[1:] if not a.startswith("--")]; TITLE = next((a[8:] for a in sys.argv if a.startswith("--title=")), "")
b, a = Image.open(A[0]).convert("RGB"), Image.open(A[1]).convert("RGB")
w = max(b.width, a.width); a = a.resize((w, round(a.height * w / a.width))) if a.width != w else a; b = b.resize((w, round(b.height * w / b.width))) if b.width != w else b
try: font = ImageFont.truetype("arialbd.ttf", 30)
except OSError: font = ImageFont.load_default()
bar = 44; out = Image.new("RGB", (w, b.height + a.height + 2 * bar), (16, 16, 18)); d = ImageDraw.Draw(out)
for y, im, lab, col in ((0, b, "BEFORE", (235, 120, 90)), (bar + b.height, a, "AFTER", (120, 220, 130))):
    d.text((12, y + 6), lab + (f"   {TITLE}" if TITLE else ""), fill=col, font=font); out.paste(im, (0, y + bar))
dst = P / "reports/before_after/pairs" / f"{A[2]}.jpg"; dst.parent.mkdir(parents=True, exist_ok=True); out.save(dst, quality=88); print(dst)
import os, datetime; dk = pathlib.Path(os.environ["USERPROFILE"]) / "Desktop/Before-After/Welders-Helper"; dk.mkdir(parents=True, exist_ok=True)
out.save(dk / f"{datetime.date.today()}_{A[2]}.jpg", quality=88); print(dk / f"{datetime.date.today()}_{A[2]}.jpg")
