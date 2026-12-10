"""Copy and shrink the free (CC0) textures, sky, crew body and animation clips the first-person concept uses
into concepts/fp/assets/ (git-ignored). Sources live in _assets_src/ (git-ignored too).
Usage (from welders-helper/): python -I concepts/fp/assets.py"""
import pathlib, shutil
from PIL import Image
root = pathlib.Path(__file__).resolve().parents[2]; src = root / "_assets_src"; out = pathlib.Path(__file__).parent / "assets"
out.mkdir(exist_ok=True)
size = {"rusty_metal_02": 1024, "rust_coarse_01": 1024, "green_metal_rust": 1024, "snow_02": 1024, "brown_leather": 512,
        "plywood": 512, "denim_fabric_03": 512, "metal_plate": 512, "asphalt_snow": 512}
for name, px in size.items():
    for m in ("diff", "nor", "rough"):
        f = src / "ph" / f"{name}_{m}_1k.jpg"
        if f.exists(): Image.open(f).convert("RGB").resize((px, px), Image.LANCZOS).save(out / f"{name}_{m}.jpg", quality=86)
# a soft, low-contrast snow colour map (the original has dark tracks that read as plaster at night)
from PIL import ImageEnhance, ImageFilter
sn = Image.open(src / "ph" / "snow_02_diff_1k.jpg").convert("RGB").filter(ImageFilter.GaussianBlur(1.2))
ImageEnhance.Contrast(sn).enhance(.35).resize((1024, 1024), Image.LANCZOS).save(out / "snow_soft.jpg", quality=86)

shutil.copy(root / "crew-model.js", out / "crew-model.js")  # the game's crew body, base64 in a script
shutil.copy(src / "griff_clip.json", out / "griff_clip.json")  # Griff's one clip as JSON (made once from the Quaternius library)
print("assets:", sum(f.stat().st_size for f in out.iterdir()) // 1024, "KB in", len(list(out.iterdir())), "files")
