"""For each video id: save description, captions (yt/<id>.txt) and still frames (yt/<id>_<sec>.png).
Usage: python yt_watch.py <id>[,<id>...] [frames-per-video]"""
import sys, json, pathlib, re
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf-8")
out = pathlib.Path(__file__).with_name("yt"); out.mkdir(exist_ok=True)
ids = sys.argv[1].split(","); nf = int(sys.argv[2]) if len(sys.argv) > 2 else 8
with sync_playwright() as p:
    b = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    pg = b.new_page(locale="en-US", viewport={"width": 1280, "height": 800})
    for vid in ids:
        pg.goto(f"https://www.youtube.com/watch?v={vid}", wait_until="domcontentloaded"); pg.wait_for_timeout(4000)
        pr = pg.evaluate("JSON.stringify(window.ytInitialPlayerResponse||null)")
        info = json.loads(pr) if pr != "null" else {}
        vd = info.get("videoDetails", {}); desc = vd.get("shortDescription", ""); L = int(vd.get("lengthSeconds", 0) or 0)
        tracks = info.get("captions", {}).get("playerCaptionsTracklistRenderer", {}).get("captionTracks", [])
        cap = ""
        if tracks:
            url = tracks[0]["baseUrl"] + "&fmt=json3"
            try:
                j = pg.evaluate("u=>fetch(u).then(r=>r.text())", url)
                ev = json.loads(j).get("events", []) if j.strip() else []
                for e in ev:
                    s = "".join(x.get("utf8", "") for x in e.get("segs", []) if x.get("utf8")).strip()
                    if s: cap += f"[{int(e.get('tStartMs',0)/1000)//60}:{int(e.get('tStartMs',0)/1000)%60:02d}] {s}\n"
            except Exception as ex: cap = f"(caption fetch failed: {ex})"
        (out / f"{vid}.txt").write_text(f"{vd.get('title')}\nlength {L}s\n\nDESCRIPTION:\n{desc}\n\nCAPTIONS ({len(tracks)} tracks):\n{cap}", encoding="utf-8")
        # frames: wait out any ad, then seek
        got = 0
        for i in range(nf):
            t = int(L * (i + .5) / nf) if L else 0
            try:
                pg.evaluate("""t=>{const v=document.querySelector('video');if(!v)return;v.muted=true;
                  const skip=document.querySelector('.ytp-ad-skip-button,.ytp-skip-ad-button');if(skip)skip.click();
                  v.currentTime=t;v.play().catch(()=>{})}""", t)
                pg.wait_for_timeout(2500)
                ad = pg.evaluate("!!document.querySelector('.ad-showing')")
                el = pg.query_selector("#movie_player")
                if el: el.screenshot(path=str(out / f"{vid}_{t:04d}{'_AD' if ad else ''}.png")); got += 1
            except Exception as ex: print(vid, "frame error", ex); break
        print(vid, "|", vd.get("title"), "| captions:", len(tracks), "tracks,", cap.count("\n"), "lines | frames:", got)
    b.close()
