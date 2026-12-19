"""Find the through-the-lens moments in welding videos without watching them: score every frame of each video's timeline preview
(YouTube's storyboard) for the look through a welding lens (nearly all black, with a small bright spot) and lay out only the hits.
Usage: python -I lens_find.py <id>[,<id>...] [--out=ref/lens/find] [--top=30]
Saves per video <out>/<id>_cands.jpg (the hits, each labelled with its time) and <out>/<id>_cands.txt (times and scores, and the runs
of hits as start-end seconds), and prints one line per video. Then grab what's worth having at full size with yt_watch.py --at / --clip.
The previews are small (about 160x90): good for finding moments, not for judging; the stills and clips from yt_watch.py are what's used."""
import sys, json, pathlib, io
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
ids = args[0].split(","); TOP = int(opt.get("top") or 30)
out = pathlib.Path(opt.get("out") or pathlib.Path(__file__).with_name("ref") / "lens" / "find"); out.mkdir(parents=True, exist_ok=True)

def score(th):
    """how much a frame looks like the view through a welding lens: mostly black, a small bright core with some glow"""
    g = np.asarray(th.convert("L"), np.float32)
    dark, bright, mid = (g < 38).mean(), (g > 215).mean(), ((g > 90) & (g <= 215)).mean()
    if dark < .70 or bright < .0015 or bright > .12: return 0.0
    return float(dark * min(1, bright / .01) * (1 + min(mid, .1) * 4))

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome"); ctx = b.new_context(locale="en-US"); pg = ctx.new_page()
    for vid in ids:
        pg.goto(f"https://www.youtube.com/watch?v={vid}", wait_until="domcontentloaded"); pg.wait_for_timeout(3500)
        info = json.loads(pg.evaluate("JSON.stringify(window.ytInitialPlayerResponse||{})"))
        vd = info.get("videoDetails", {}); L = float(vd.get("lengthSeconds", 0) or 0)
        spec = info.get("storyboards", {}).get("playerStoryboardSpecRenderer", {}).get("spec", "")
        if not spec: print(vid, "| no storyboard"); continue
        parts = spec.split("|"); base = parts[0]; lv = len(parts) - 2; f = parts[-1].split("#")
        w, h, cnt, cols, rows, iv, name, sigh = int(f[0]), int(f[1]), int(f[2]), int(f[3]), int(f[4]), int(f[5]), f[6], f[7]
        per = cols * rows; step = iv / 1000 if iv else (L / cnt if cnt else 0); hits = []
        for n in range((cnt + per - 1) // per):
            r = ctx.request.get(base.replace("$L", str(lv)).replace("$N", name.replace("$M", str(n))) + "&sigh=" + sigh)
            if not r.ok: continue
            sh = Image.open(io.BytesIO(r.body())).convert("RGB")
            for k in range(per):
                i = n * per + k
                if i >= cnt: break
                th = sh.crop(((k % cols) * w, (k // cols) * h, (k % cols + 1) * w, (k // cols + 1) * h)); s = score(th)
                if s > 0: hits.append((i * step, s, th))
        runs = []
        for t, s, _ in sorted(hits, key=lambda x: x[0]):
            if runs and t - runs[-1][1] <= step * 1.6: runs[-1][1] = t
            else: runs.append([t, t])
        best = sorted(hits, key=lambda x: -x[1])[:TOP]; best.sort(key=lambda x: x[0])
        if best:
            c = 6; W, H = w * 2, h * 2; sheet = Image.new("RGB", (c * W, ((len(best) + c - 1) // c) * (H + 16)), (18, 18, 20)); d = ImageDraw.Draw(sheet)
            for j, (t, s, th) in enumerate(best):
                x, y = (j % c) * W, (j // c) * (H + 16); sheet.paste(th.resize((W, H)), (x, y + 16)); d.text((x + 4, y + 2), f"{int(t)//60}:{int(t)%60:02d}  {s:.2f}", fill=(255, 210, 120))
            sheet.save(out / f"{vid}_cands.jpg", quality=88)
        (out / f"{vid}_cands.txt").write_text(f"{vd.get('title')} | {vd.get('author')} | https://www.youtube.com/watch?v={vid} | {int(L)}s | preview every {step:.1f}s\n"
            + "runs (s): " + ", ".join(f"{int(a)}-{int(b_)}" for a, b_ in runs) + "\n" + "\n".join(f"{t:.0f}\t{s:.2f}" for t, s, _ in sorted(hits, key=lambda x: x[0])), encoding="utf-8")
        print(f"{vid} | {vd.get('author')} | {vd.get('title')[:60]} | {len(hits)} lens-like of {cnt} | runs: " + ", ".join(f"{int(a)//60}:{int(a)%60:02d}-{int(b_)//60}:{int(b_)%60:02d}" for a, b_ in runs[:8]))
    b.close()
