"""Make the publishable play page: out/play_index.html (play.html with asset paths for the artifact) and out/play_files.json,
the list of {as, path} pairs for publish_files. Usage (from welders-helper/): python -I concepts/site/play/build.py"""
import json, pathlib
site = pathlib.Path(__file__).resolve().parent.parent; fp = site.parent / "fp" / "assets"; out = site / "out"; out.mkdir(exist_ok=True)
h = (site / "play.html").read_text(encoding="utf-8")
h = h.replace('<script src="../fp/assets/crew-model.js"></script>', '<script src="assets/crew-model.js"></script>')
h = h.replace("<script>window.PARTS={};window.STEPS=[];</script>", "<script>window.PARTS={};window.STEPS=[];window.ASSET_A='assets/';</script>")
assert "../fp/" not in h
(out / "play_index.html").write_text(h, encoding="utf-8")
files = [{"as": "index.html", "path": str(out / "play_index.html")}, {"as": "scene.js", "path": str(site / "scene.js")}]
files += [{"as": "play/" + f.name, "path": str(f)} for f in sorted((site / "play").glob("*.js"))]
files += [{"as": "parts/" + f.name, "path": str(f)} for f in sorted((site / "parts").glob("*")) if f.suffix in (".js", ".json")]
files += [{"as": "parts/fonts/" + f.name, "path": str(f)} for f in sorted((site / "parts" / "fonts").glob("*")) if f.suffix in (".woff2", ".txt")]  # the comic lettering and its licence
files += [{"as": "parts/tex/" + f.name, "path": str(f)} for f in sorted((site / "parts" / "tex").glob("*.jpg"))]
files += [{"as": "parts/snd/" + f.name, "path": str(f)} for f in sorted((site / "parts" / "snd").glob("*")) if f.suffix in (".mp3", ".txt")]
files += [{"as": "assets/" + f.name, "path": str(f)} for f in sorted(fp.glob("*")) if f.suffix == ".jpg" or f.name == "crew-model.js"]
(out / "play_files.json").write_text(json.dumps(files, indent=0), encoding="utf-8")
print(len(files), "files,", round(sum(pathlib.Path(f["path"]).stat().st_size for f in files) / 1e6, 1), "MB")
