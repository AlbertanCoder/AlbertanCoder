# The lens job's pictures (step 9c, 20 Dec): one run's shades 9 to 13 in one row, and the "real thing" for the judge, which for a lens is the
# shade table (no footage shows one weld through several shades: searched 19 Dec), not a camera frame.
#   python -I tests/shade_strip.py <lab_still sheet of 5 views, tiled 2 across> <out.jpg> [--tile=480x270]
#   python -I tests/shade_strip.py --table <out.png> [--width=2400]
# The sheet comes from tests/lab_still.py ... --views="shade=9|shade=10|shade=11|shade=12|shade=13" --labels="Shade 9|...".
import sys
from PIL import Image, ImageDraw, ImageFont
A = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = lambda k, d: next((a[len(k) + 3:] for a in sys.argv if a.startswith(f"--{k}=")), d)
if "--table" in sys.argv:
    W = int(opt("width", 2400)); rows = [
        ("Shade", "Light passed", "What a welder sees (Shad's plan doc 1.6, from the standard's transmission and Planck's law)"),
        ("9", "0.037%", "The arc, the whole puddle, the bevels lit by the arc, smoke glow, some of the joint ahead"),
        ("10", "0.014%", "The arc and the puddle clearly, the bevel edges near the arc, the keyhole dark"),
        ("11", "0.0052%", "The arc and the puddle; the joint ahead fades out"),
        ("12", "0.0019%", "The arc and the hot middle of the puddle; its edge getting hard to read"),
        ("13", "0.0007%", "Little but the arc and the puddle's core")]
    notes = ["Each shade darker passes about 2.7 times less light, before the eye adjusts; the eye then opens up part of the way (the doc: it adapts in a",
             "second or two), so the step it sees is smaller. The dim things (the joint, the cooling bead, smoke) drop below what it can see first.",
             "The arc always clips to white, at every shade. The puddle lives in the middle of the range: at shade 10 its colour and shine read well.",
             "Glare is only a tight halo. (No footage shows one weld through several shades, so this table is the reference.)"]
    try: f, fb = ImageFont.truetype("arial.ttf", 30), ImageFont.truetype("arialbd.ttf", 30)
    except OSError: f = fb = ImageFont.load_default()
    H = 60 + 48 * len(rows) + 44 * len(notes) + 30; im = Image.new("RGB", (W, H), (16, 16, 18)); d = ImageDraw.Draw(im); y = 24
    for k, r in enumerate(rows):
        for x, t in zip((30, 200, 430), r): d.text((x, y), t, fill=(235, 235, 235) if k else (160, 200, 240), font=fb if k == 0 else f)
        y += 48
    y += 16
    for t in notes: d.text((30, y), t, fill=(200, 200, 200), font=f); y += 44
    im.save(A[0]); print("saved", A[0]); sys.exit()
tw, th = [int(v) for v in opt("tile", "480x270").split("x")]
sh = Image.open(A[0]).convert("RGB"); W, H = sh.width // 2, sh.height // ((5 + 1) // 2)
row = Image.new("RGB", (5 * tw, th))
for i in range(5): row.paste(sh.crop(((i % 2) * W, (i // 2) * H, (i % 2) * W + W, (i // 2) * H + H)).resize((tw, th), Image.LANCZOS), (i * tw, 0))
d = ImageDraw.Draw(row)
for i in range(1, 5): d.line([(i * tw, 0), (i * tw, th)], fill=(70, 70, 70), width=2)
row.save(A[1], quality=92); print("saved", A[1])
