"""For each video id: save description and captions (yt/<id>.txt), still frames, and short clips.
Usage: python -I yt_watch.py <id>[,<id>...] [frames-per-video] [--at=12.5,30,61] [--clip=start:seconds] [--out=<folder>]
  frames-per-video  evenly spaced stills (default 8 when neither --at nor --clip is given)
  --at              stills at these seconds
  --clip            a short clip, played at its own speed with every frame copied (the frames stay in <id>_<start>_clip/), joined into <id>_<start>_clip.mp4
  --out             where to save (default research/yt); stills are <id>_<sec>.jpg at the video's own size
Uses the installed Chrome (Playwright's own Chromium often won't play YouTube, so the old version saved the poster ten times). Headless
YouTube won't play past a seek, so each still or clip loads the video a few seconds early, waits out ads, and copies the video's own
frames (no player controls on them) by their time in the video.
Saved frames and clips are other people's footage: keep them local (research/ref is gitignored) and list their sources in research/lens_refs.md."""
import sys, json, pathlib, base64, subprocess, shutil
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf-8")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
ids = args[0].split(","); nf = int(args[1]) if len(args) > 1 else (0 if ("at" in opt or "clip" in opt) else 8)
AT = [float(x) for x in opt["at"].split(",")] if opt.get("at") else []
CLIP = tuple(float(x) for x in opt["clip"].split(":")) if opt.get("clip") else None
FPS = float(opt.get("fps") or 12)
out = pathlib.Path(opt["out"]) if opt.get("out") else pathlib.Path(__file__).with_name("yt"); out.mkdir(parents=True, exist_ok=True)

# Headless YouTube won't fetch past what it first loaded: after a seek it buffers for ever. So every still or clip is its own page load,
# started a few seconds early (the quality climbs once it plays), and frames are copied as they're shown, by the time in the video.
# [t0, t1, q, maxw]: a still when t1 == t0 (the first frame at or past t0), else every frame from t0 to t1, at most maxw wide.
COLLECT = """async ([t0,t1,q,mw])=>{const v=document.querySelector('video'),p=document.getElementById('movie_player');if(!v||!p)return 0;v.muted=true;
 const fr=[];let c=null,g=null;
 await new Promise(r=>{const k=setTimeout(r,(t1-t0+25)*1000);const on=(now,m)=>{
   if(m.mediaTime>=t0){if(!c){const W=Math.min(mw,v.videoWidth);c=document.createElement('canvas');c.width=W;c.height=Math.round(v.videoHeight*W/v.videoWidth);g=c.getContext('2d')}
    g.drawImage(v,0,0,c.width,c.height);fr.push([m.mediaTime,c.width,c.height,c.toDataURL('image/jpeg',q)])}
   if(m.mediaTime>=t1&&fr.length||fr.length>500){clearTimeout(k);p.pauseVideo();r()}else v.requestVideoFrameCallback(on)};
  v.requestVideoFrameCallback(on);p.playVideo()});
 window.__fr=fr;return fr.length}"""

def ready(pg):
    """play, wait out any ad, ask for the best quality the player will give"""
    for _ in range(90):
        st = pg.evaluate("""()=>{const v=document.querySelector('video');if(!v)return 'none';v.muted=true;v.play().catch(()=>{});
          const p=document.getElementById('movie_player');try{p.setPlaybackQualityRange&&p.setPlaybackQualityRange('hd1080','hd1080')}catch(e){}
          const s=document.querySelector('.ytp-ad-skip-button,.ytp-skip-ad-button,.ytp-ad-skip-button-modern');if(s)s.click();
          return document.querySelector('.ad-showing')?'ad':(v.readyState>=2?'ok':'wait')}""")
        if st == "ok": return True
        pg.wait_for_timeout(1000)
    return False

def collect(pg, vid, t0, t1, q=.92, mw=4096, lead=5):
    """load the video a few seconds before t0 and copy its frames from t0 to t1; [(time, w, h, jpeg bytes)]"""
    pg.goto(f"https://www.youtube.com/watch?v={vid}&t={max(0, int(t0 - lead))}s", wait_until="domcontentloaded"); pg.wait_for_timeout(2000)
    if not ready(pg):
        pg.goto(f"https://www.youtube.com/watch?v={vid}&t={max(0, int(t0 - lead))}s", wait_until="domcontentloaded"); pg.wait_for_timeout(3000)  # once more: a stuck ad or a slow start
        if not ready(pg): print(vid, "| it never started playing (ad, sign-in or region?)"); return []
    n = pg.evaluate(COLLECT, [t0, t1, q, mw]); fr = []
    for i in range(n):
        t, w, h, img = pg.evaluate("i=>window.__fr[i]", i); fr.append((t, w, h, base64.b64decode(img.split(",", 1)[1])))
    return fr

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--autoplay-policy=no-user-gesture-required", "--mute-audio"])
    pg = b.new_page(locale="en-US", viewport={"width": 1920, "height": 1080})
    for vid in ids:
        pg.goto(f"https://www.youtube.com/watch?v={vid}", wait_until="domcontentloaded"); pg.wait_for_timeout(3000)
        if "consent" in pg.url: print("CONSENT PAGE:", pg.url); break
        pr = pg.evaluate("JSON.stringify(window.ytInitialPlayerResponse||null)")
        info = json.loads(pr) if pr != "null" else {}
        vd = info.get("videoDetails", {}); desc = vd.get("shortDescription", ""); L = int(vd.get("lengthSeconds", 0) or 0)
        tracks = info.get("captions", {}).get("playerCaptionsTracklistRenderer", {}).get("captionTracks", [])
        cap = ""
        if tracks:
            try:
                j = pg.evaluate("u=>fetch(u).then(r=>r.text())", tracks[0]["baseUrl"] + "&fmt=json3")
                for e in (json.loads(j).get("events", []) if j.strip() else []):
                    s = "".join(x.get("utf8", "") for x in e.get("segs", []) if x.get("utf8")).strip()
                    if s: cap += f"[{int(e.get('tStartMs',0)/1000)//60}:{int(e.get('tStartMs',0)/1000)%60:02d}] {s}\n"
            except Exception as ex: cap = f"(caption fetch failed: {ex})"
        (out / f"{vid}.txt").write_text(f"{vd.get('title')}\nchannel {vd.get('author')}\nlength {L}s\nhttps://www.youtube.com/watch?v={vid}\n\nDESCRIPTION:\n{desc}\n\nCAPTIONS ({len(tracks)} tracks):\n{cap}", encoding="utf-8")
        times = AT or ([L * (i + .5) / nf for i in range(nf)] if nf else [])
        got = []
        for t in times:
            fr = collect(pg, vid, t, t)
            if fr: tt, w, h, im = fr[0]; (out / f"{vid}_{int(round(tt)):04d}.jpg").write_bytes(im); got.append(f"{tt:.1f}s {w}x{h}")
        if CLIP:
            st, dur = CLIP; d = out / f"{vid}_{int(st):04d}_clip"; d.mkdir(exist_ok=True)
            fr = collect(pg, vid, st, st + dur, q=.88, mw=1280)
            for i, (tt, w, h, im) in enumerate(fr): (d / f"f{i:04d}.jpg").write_bytes(im)
            ts = [f[0] for f in fr]; fps = (len(ts) - 1) / (ts[-1] - ts[0]) if len(ts) > 2 and ts[-1] > ts[0] else 30
            ff = shutil.which("ffmpeg")
            if ff and fr:
                mp4 = out / f"{vid}_{int(st):04d}_clip.mp4"
                subprocess.run([ff, "-y", "-loglevel", "error", "-framerate", f"{fps:.3f}", "-i", str(d / "f%04d.jpg"), "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2",
                                "-c:v", "libx264", "-pix_fmt", "yuv420p", str(mp4)], check=False)
                print(vid, f"| clip: {mp4} ({len(fr)} frames, {fps:.1f} fps, {ts[0]:.2f} to {ts[-1]:.2f} s, {fr[0][1]}x{fr[0][2]})")
        print(vid, "|", vd.get("title"), "|", vd.get("author"), "| captions:", len(tracks), "| stills:", ", ".join(got) or "none")
    b.close()
