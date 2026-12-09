"""For each video id: save the timeline preview sheets (yt/sb_<id>_<n>.jpg) and the on-page transcript (yt/<id>.txt).
Usage: python yt_story.py <id>[,<id>...]"""
import sys, json, pathlib
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf-8")
out = pathlib.Path(__file__).with_name("yt"); out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(locale="en-US", viewport={"width": 1280, "height": 900}); pg = ctx.new_page()
    for vid in sys.argv[1].split(","):
        pg.goto(f"https://www.youtube.com/watch?v={vid}", wait_until="domcontentloaded"); pg.wait_for_timeout(4000)
        info = json.loads(pg.evaluate("JSON.stringify(window.ytInitialPlayerResponse||{})"))
        vd = info.get("videoDetails", {})
        spec = info.get("storyboards", {}).get("playerStoryboardSpecRenderer", {}).get("spec", "")
        sheets = 0
        if spec:
            parts = spec.split("|"); base = parts[0]; lv = len(parts) - 2; f = parts[-1].split("#")
            w, h, cnt, cols, rows, name, sigh = int(f[0]), int(f[1]), int(f[2]), int(f[3]), int(f[4]), f[6], f[7]
            per = cols * rows; nsheets = (cnt + per - 1) // per
            for n in sorted({round(i * (nsheets - 1) / 5) for i in range(6)} if nsheets > 6 else range(nsheets)):
                url = base.replace("$L", str(lv)).replace("$N", name.replace("$M", str(n))) + "&sigh=" + sigh
                r = ctx.request.get(url)
                if r.ok: (out / f"sb_{vid}_{n}.jpg").write_bytes(r.body()); sheets += 1
            sbinfo = f"{w}x{h} thumbs, {cnt} total, {cols}x{rows} per sheet, {nsheets} sheets"
        else: sbinfo = "no storyboard"
        for nm in ('maxresdefault', 'hq1', 'hq2', 'hq3'):
            r = ctx.request.get(f'https://i.ytimg.com/vi/{vid}/{nm}.jpg')
            if r.ok and len(r.body()) > 3000: (out / f'th_{vid}_{nm}.jpg').write_bytes(r.body())
        # transcript panel
        tx = ""
        try:
            pg.click("tp-yt-paper-button#expand, #description-inline-expander #expand", timeout=5000); pg.wait_for_timeout(800)
            pg.click("ytd-video-description-transcript-section-renderer button", timeout=5000); pg.wait_for_timeout(3500)
            segs = pg.eval_on_selector_all("ytd-transcript-segment-renderer", "els=>els.map(e=>e.innerText.replace(/\\s+/g,' ').trim())")
            tx = "\n".join(segs)
        except Exception as ex: tx = f"(no transcript panel: {str(ex).splitlines()[0]})"
        (out / f"{vid}.txt").write_text(f"{vd.get('title')}\nlength {vd.get('lengthSeconds')}s\n\nDESCRIPTION:\n{vd.get('shortDescription','')}\n\nTRANSCRIPT:\n{tx}", encoding="utf-8")
        print(vid, "|", sbinfo, "| saved", sheets, "| transcript lines:", tx.count("\n") + 1 if tx and not tx.startswith("(") else tx[:80])
    b.close()
