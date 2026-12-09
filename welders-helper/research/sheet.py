"""Combine yt/<id>_*.png into yt/sheet_<id>.png (4 across). Usage: python sheet.py <id>[,<id>...]"""
import sys, pathlib
from PIL import Image, ImageDraw
yt = pathlib.Path(__file__).with_name("yt")
for vid in sys.argv[1].split(","):
    fs = sorted(yt.glob(f"{vid}_*.png")); W, H = 480, 300
    sh = Image.new("RGB", (W * 4, H * ((len(fs) + 3) // 4)), "black")
    for i, f in enumerate(fs):
        im = Image.open(f).convert("RGB"); im.thumbnail((W, H)); x, y = (i % 4) * W, (i // 4) * H
        sh.paste(im, (x, y)); ImageDraw.Draw(sh).text((x + 6, y + 6), f.stem.split("_", 1)[1], fill="yellow")
    sh.save(yt / f"sheet_{vid}.png"); print(vid, len(fs), "frames ->", f"sheet_{vid}.png")
