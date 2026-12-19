"""Put one job's before and after on the public review page and push it (Shad, 19 Dec: yes, knowing it's public).
Page: https://albertancoder.github.io/welders-helper/review/ (newest first). Only game pictures, grades and links: never the real
reference frames themselves (other people's videos: linked, not copied), nothing personal, nothing from this PC.
Usage: python -I tests/review.py <before.jpg> <after.jpg> "<job>" --grade=6 --commit=f6570c5 --real=<video url>|<what it shows> [--real=...]
       [--note="<one line>"] [--shad=8] [--clip=<after.mp4>] [--title="<what the pictures show>"] [--no-push]
       python -I tests/review.py --rebuild   (remake the page from review/entries.json)"""
import sys, json, html, shutil, subprocess, datetime, pathlib, re
from PIL import Image, ImageDraw, ImageFont
SITE = pathlib.Path.home() / "welders-helper-site"; R = SITE / "review"; IMG = R / "img"; DB = R / "entries.json"
URL = "https://albertancoder.github.io/welders-helper/review/"
A = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = lambda k: next((a[len(k) + 3:] for a in sys.argv if a.startswith(f"--{k}=")), "")
opts = lambda k: [a[len(k) + 3:] for a in sys.argv if a.startswith(f"--{k}=")]
def font(n):
    try: return ImageFont.truetype("arialbd.ttf", n)
    except OSError: return ImageFont.load_default()
def pair(b, a, title):
    """the game before and after, side by side for a phone upright, one above the other for a wide picture"""
    ims = [Image.open(p).convert("RGB") for p in (b, a)]; tall = ims[0].height > ims[0].width
    if tall: h = min(1100, max(i.height for i in ims)); ims = [i.resize((round(i.width * h / i.height), h)) for i in ims]
    else: w = min(1400, max(i.width for i in ims)); ims = [i.resize((w, round(i.height * w / i.width))) for i in ims]
    bar = 44; W = sum(i.width for i in ims) + 12 if tall else ims[0].width; H = (ims[0].height + bar) if tall else sum(i.height + bar for i in ims)
    o = Image.new("RGB", (W, H), (16, 17, 19)); d = ImageDraw.Draw(o); f = font(24); x = y = 0
    for i, (lab, col) in zip(ims, (("BEFORE", (240, 130, 90)), ("AFTER", (120, 220, 140)))):
        d.text((x + 10, y + 9), lab, fill=col, font=f); d.text((x + 130, y + 12), title[:70], fill=(200, 205, 210), font=font(17)) if title and (not tall or lab == "BEFORE") else None
        o.paste(i, (x, y + bar)); x, y = (x + i.width + 12, y) if tall else (x, y + i.height + bar)
    if max(o.size) > 1800: o.thumbnail((1800, 1800))
    return o
def page(E):
    e = html.escape; cards = []
    for r in E:
        refs = "".join(f'<li><a href="{e(u)}" rel="noopener">{e(t)}</a></li>' for u, t in r.get("real", []))
        g = f'<b class="g{"ok" if r["grade"] >= 8 else "no"}">Judge {r["grade"]:g}/10</b>' + (f' <b class="gs">Shad {r["shad"]:g}/10</b>' if r.get("shad") is not None else "")
        clip = f'<video controls preload="none" src="img/{e(r["clip"])}"></video>' if r.get("clip") else ""
        cards.append(f'<article id="{e(r["id"])}"><h2>{e(r["job"])}</h2><p class="m">{e(r["date"])} &middot; {g} &middot; commit <code>{e(r["commit"])}</code></p>'
                     + (f'<p>{e(r["note"])}</p>' if r.get("note") else "") + f'<a href="img/{e(r["img"])}"><img loading="lazy" src="img/{e(r["img"])}" alt="{e(r["job"])}: before and after"></a>{clip}'
                     + (f'<p class="r">The real thing, to judge it against:</p><ul>{refs}</ul>' if refs else "") + "</article>")
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Welder's Helper: review</title>
<style>body{{margin:0;background:#101113;color:#dfe3e6;font:16px/1.45 system-ui,sans-serif}}main{{max-width:980px;margin:auto;padding:16px}}h1{{font-size:22px;margin:6px 0 2px}}
.s{{color:#8b949b;margin:0 0 18px}}article{{border-top:1px solid #2a2e33;padding:14px 0 18px}}h2{{font-size:19px;margin:0}}.m{{color:#9aa3a9;margin:4px 0 8px}}img,video{{width:100%;height:auto;border-radius:6px;display:block;margin:6px 0}}
b.gok{{color:#5fd884}}b.gno{{color:#f0a35e}}b.gs{{color:#7fc4ff}}code{{color:#c9d1d6}}a{{color:#8cc8ff}}.r{{margin:8px 0 2px;color:#9aa3a9}}ul{{margin:0;padding-left:20px}}</style></head>
<body><main><h1>Welder's Helper: review</h1><p class="s">Each job's before and after from the game, newest first, with the grade against real welding (8 out of 10 passes). <a href="../">Play the game</a></p>
{''.join(cards) or '<p>Nothing yet.</p>'}</main></body></html>
"""
def git(*a): return subprocess.run(["git", "-C", str(SITE), *a], capture_output=True, text=True)
def main():
    if not SITE.exists(): sys.exit(f"no site clone at {SITE}")
    IMG.mkdir(parents=True, exist_ok=True); E = json.loads(DB.read_text(encoding="utf-8")) if DB.exists() else []
    if "--rebuild" not in sys.argv:
        if len(A) < 3 or not opt("grade") or not opt("commit"): sys.exit(__doc__)
        b, a, job = A[:3]; day = datetime.date.today().isoformat(); slug = re.sub(r"[^a-z0-9]+", "_", job.split(":")[0].lower()).strip("_")[:40]
        rid = f"{day}_{slug}"; n = 1
        while any(r["id"] == (f"{rid}_{n}" if n > 1 else rid) for r in E): n += 1
        rid = f"{rid}_{n}" if n > 1 else rid; img = f"{rid}.jpg"; pair(b, a, opt("title")).save(IMG / img, quality=84)
        clip = ""
        if opt("clip"): clip = f"{rid}.mp4"; shutil.copyfile(opt("clip"), IMG / clip)
        real = [(r.split("|", 1)[0], r.split("|", 1)[1] if "|" in r else "real welding video") for r in opts("real")]
        E.insert(0, {"id": rid, "date": day, "job": job, "grade": float(opt("grade")), "shad": float(opt("shad")) if opt("shad") else None, "commit": opt("commit"), "note": opt("note"), "img": img, "clip": clip, "real": real})
        DB.write_text(json.dumps(E, indent=1), encoding="utf-8")
    (R / "index.html").write_text(page(E), encoding="utf-8")
    if "--no-push" in sys.argv: print(URL + (f"#{E[0]['id']}" if E else "")); return
    git("add", "review"); c = git("commit", "-q", "-m", f"Review page: {E[0]['job'] if E else 'rebuilt'} (game pictures and grades only; the game itself is unchanged)")
    p = git("push", "-q", "origin", "main")
    if p.returncode: sys.exit("push failed: " + p.stderr.strip()[-300:])
    print(URL + (f"#{E[0]['id']}" if E else ""))
main()
