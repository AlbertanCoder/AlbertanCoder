# One picture per job for the judge, Shad and the before and after page: BEFORE, AFTER and the REAL thing side by side, each labelled
# (Shad, 19 Dec: grade the after against real welding, not just against the before).
#   python -I tests/pair.py <before.jpg> <after.jpg> <out name> [--real=<reference.jpg>] [--title="What changed"] [--realtitle="where it's from"]
# Wide pictures are stacked (before on top, then after, then the real thing); tall ones (a phone upright) go in columns.
# Output: reports/before_after/pairs/<out name>.jpg, and a copy in Desktop\Before-After\Welders-Helper\<date>_<out name>.jpg (Shad, 19 Dec:
# every pair goes in that one folder and nothing is ever opened on his screen; the morning summary names only the parked ones)
import sys, os, pathlib, datetime
from PIL import Image, ImageDraw, ImageFont
P = pathlib.Path(__file__).resolve().parent.parent
A = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = lambda k: next((a[len(k) + 3:] for a in sys.argv if a.startswith(f"--{k}=")), "")
TITLE, REAL, RT = opt("title"), opt("real"), opt("realtitle")
ims = [Image.open(A[0]).convert("RGB"), Image.open(A[1]).convert("RGB")] + ([Image.open(REAL).convert("RGB")] if REAL else [])
labs = [("BEFORE", (235, 120, 90)), ("AFTER", (120, 220, 130))] + ([("REAL", (120, 180, 240))] if REAL else [])
try: font = ImageFont.truetype("arialbd.ttf", 30)
except OSError: font = ImageFont.load_default()
bar = 44; wide = ims[0].width >= ims[0].height
if wide:  # rows, all the before's width
    w = ims[0].width; ims = [im.resize((w, round(im.height * w / im.width))) if im.width != w else im for im in ims]
    out = Image.new("RGB", (w, sum(im.height + bar for im in ims)), (16, 16, 18)); d = ImageDraw.Draw(out); y = 0
    for im, (lab, col), i in zip(ims, labs, range(3)):
        extra = TITLE if i < 2 else RT
        d.text((12, y + 6), lab + (f"   {extra}" if extra else ""), fill=col, font=font); out.paste(im, (0, y + bar)); y += bar + im.height
else:  # columns, all the before's height
    h = ims[0].height; ims = [im.resize((round(im.width * h / im.height), h)) if im.height != h else im for im in ims]
    out = Image.new("RGB", (sum(im.width for im in ims) + 12 * (len(ims) - 1), h + bar * 2), (16, 16, 18)); d = ImageDraw.Draw(out); x = 0
    if TITLE: d.text((12, 6), TITLE, fill=(230, 230, 230), font=font)
    for im, (lab, col), i in zip(ims, labs, range(3)):
        d.text((x + 12, bar + 6), lab + (f"  {RT}" if i == 2 and RT else ""), fill=col, font=font); out.paste(im, (x, bar * 2)); x += im.width + 12
dst = P / "reports/before_after/pairs" / f"{A[2]}.jpg"; dst.parent.mkdir(parents=True, exist_ok=True); out.save(dst, quality=88); print(dst)
dk = pathlib.Path(os.environ["USERPROFILE"]) / "Desktop/Before-After/Welders-Helper"; dk.mkdir(parents=True, exist_ok=True)
out.save(dk / f"{datetime.date.today()}_{A[2]}.jpg", quality=88); print(dk / f"{datetime.date.today()}_{A[2]}.jpg")
