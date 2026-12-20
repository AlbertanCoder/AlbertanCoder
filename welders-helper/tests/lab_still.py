# Pictures of the welding engine's sandbox (concepts/site/lab/weld.html), through the lens. Local only.
#   python -I tests/lab_still.py <name> [--q=<address settings, e.g. amps=90&secs=6&detail=medium>] [--vp=960x540] [--clip=<seconds>]
#     [--views="el=40&az=20|el=60&az=-30" (several cameras from the one run, tiled)] [--labels="first|second" (written on each view)]
# Output: concepts/site/out/lab/<name>.jpg (with --clip: <name>.mp4, the sim run live from secs= for that long at 30 fps, with the arc's sound
#   made from the same run's power by play/arcvoice.js as its track, also saved as <name>.wav; --nosound for pictures only). Uses the graphics card.
# Heavy: run it through the shared lock (C:/Users/SHADHUNTER/claude-heavy.py run ...).
import sys, pathlib, threading, functools, http.server, socketserver, time, subprocess, io
from playwright.sync_api import sync_playwright
from PIL import Image
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
A = sys.argv; NAME = A[1]
arg = lambda k, d: next((a[len(k) + 3:] for a in A if a.startswith("--" + k + "=")), d)
QS = arg("q", ""); VP = [int(v) for v in arg("vp", "960x540").split("x")]; CLIP = float(arg("clip", 0))
OUT = P / "concepts/site/out/lab"; OUT.mkdir(parents=True, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
srv = S(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist"]); ctx = b.new_context(viewport={"width": VP[0], "height": VP[1]}, device_scale_factor=1)
    cdn_cache.use(ctx); pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text[:300]) if m.type in ("error", "warning") else None)
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/lab/weld.html?{QS}", wait_until="commit"); pg.wait_for_function("window.LAB_READY===1", timeout=600000)
    if arg("eval", ""): print("eval:", pg.evaluate(arg("eval", "")))      # --eval=<a JS expression>: printed after the run (a probe)
    if arg("evalfile", ""):            # --evalfile=<a .js file holding one expression> [--camq=<view settings set first, as window.CAMQ>]: a longer probe
        if arg("camq", ""): pg.evaluate(f"window.CAMQ={arg('camq', '')!r}")
        print("eval:", pg.evaluate(pathlib.Path(arg("evalfile", "")).read_text(encoding="utf-8")))
    info = pg.evaluate("({V:LAB.R.V,I:LAB.R.I,La:LAB.R.La,state:LAB.R.state,sim:LAB.simMs,puddleCd:LAB.FX.La,white:LAB.FX.lw(),black:LAB.C.fin.uniforms.uBlack.value,glare:LAB.C.glare&&{w:LAB.C.glare.w,sig:LAB.C.glare.sig,total:LAB.C.glare.total,err:LAB.C.glare.err}})")
    VIEWS = arg("views", None)          # several cameras from one run: --views="el=40&az=20|el=60&az=-30" (address settings each), tiled 2 across
    if VIEWS and not CLIP:
        tl = []
        for v in VIEWS.split("|"):
            pg.evaluate(f"window.CAMQ={v!r};LAB.frame()"); tl.append(Image.open(io.BytesIO(pg.screenshot(type="png"))).convert("RGB"))
            print(v, pg.evaluate("'adapted to ' + (LAB.FX.LaView || 0).toFixed(1) + ' cd/m2, puddle ' + LAB.FX.La.toFixed(2) + ', white ' + LAB.FX.lw().toFixed(1)"))
        cols = 2 if len(tl) > 1 else 1; rows = (len(tl) + cols - 1) // cols; sheet = Image.new("RGB", (VP[0] * cols, VP[1] * rows))
        LB = arg("labels", None); LB = LB.split("|") if LB else []          # --labels="Shade 9|Shade 10" written on each view
        if LB:
            from PIL import ImageDraw, ImageFont
            try: fnt = ImageFont.truetype("arial.ttf", 26)
            except Exception: fnt = ImageFont.load_default()
            for k, im in enumerate(tl):
                if k < len(LB): ImageDraw.Draw(im).text((14, 10), LB[k], fill=(235, 235, 235), font=fnt)
        for k, im in enumerate(tl): sheet.paste(im, ((k % cols) * VP[0], (k // cols) * VP[1]))
        sheet.save(OUT / f"{NAME}.jpg", quality=90); print(f"saved {OUT / (NAME + '.jpg')} ({len(tl)} views)  {info}  errors: {errs[:3]}")
    elif not CLIP:
        Image.open(io.BytesIO(pg.screenshot(type="png"))).convert("RGB").save(OUT / f"{NAME}.jpg", quality=92)
        print(f"saved {OUT / (NAME + '.jpg')}  {info}  errors: {errs[:3]}")
    else:
        fr = OUT / f"{NAME}_frames"; fr.mkdir(exist_ok=True)
        for f in list(fr.glob("*.jpg")): f.unlink()
        n = int(CLIP * 30); SND = "--nosound" not in A
        # the sound track (M6): the engine's power, sub-step lengths, drop radius and arc length logged at every sub-step of the clip's own run
        pg.evaluate("window.SND={pw:[],hs:[],pd:[],pa:[],pg:[],pf:[]};LAB.stepSnd=()=>{LAB.stepSim();const R=LAB.R;for(let q=0;q<R.pw.length;q++){SND.pw.push(R.pw[q]);SND.hs.push(R.subH);SND.pd.push(R.pd[q]);SND.pa.push(R.pa[q]);SND.pg.push(R.pg[q]);SND.pf.push(R.pf[q])}}")
        # --at=4,30,52 (with round=1 in --q): a clip of --clip= seconds from each of those times into the side (s), the sim run on between them
        # unfilmed, each piece marked with the clock it starts at
        AT = [float(v) for v in arg("at", "").split(",") if v] or [None]; k = 0
        from PIL import ImageDraw
        for a0 in AT:
            if a0 is not None: pg.evaluate(f"(()=>{{let i=0;while(LAB.time()<{a0}&&!(LAB.ROUND&&LAB.ROUND.state==='done')&&i<1e6){{LAB.stepSim();i++}}}})()")
            lab = pg.evaluate("LAB.clock()==null?'':(c=>{const h=Math.floor(c+1e-9),m=Math.round((c-h)*60);return (h===0?12:h)+':'+String(m).padStart(2,'0')+' o\\'clock'})(LAB.clock())") if a0 is not None else ""
            for _ in range(n):
                pg.evaluate("LAB.stepSnd();LAB.stepSnd();LAB.frame()")      # 2 sim steps of 1/60 s a picture: 30 fps of real time
                im = Image.open(io.BytesIO(pg.screenshot(type="jpeg", quality=90)))
                if lab: ImageDraw.Draw(im).text((10, 8), lab, fill=(230, 230, 230))
                im.save(fr / f"f{k:04d}.jpg"); k += 1
        n = k
        ff = r"C:\Users\SHADHUNTER\AppData\Local\Microsoft\WinGet\Links\ffmpeg"; au = []
        if SND:      # the keyhole taken as open (null), as the sound's ruler does until the engine makes one (M5's keyhole, parked)
            import base64, wave
            b64 = pg.evaluate("(()=>{const x=ARCVOICE.render(SND.pw,SND.hs,{},SND.pd,SND.pa,null,SND.pg,SND.pf),b=new Int16Array(x.length);let pk=1e-9;for(let i=0;i<x.length;i++)pk=Math.max(pk,Math.abs(x[i]));for(let i=0;i<x.length;i++)b[i]=Math.round(x[i]/pk*.9*32767);let s='';const u=new Uint8Array(b.buffer);for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)})()")
            with wave.open(str(OUT / f"{NAME}.wav"), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100); w.writeframes(base64.b64decode(b64))
            au = ["-i", str(OUT / f"{NAME}.wav"), "-c:a", "aac", "-b:a", "160k", "-shortest"]
        subprocess.run([ff, "-y", "-loglevel", "error", "-framerate", "30", "-i", str(fr / "f%04d.jpg")] + au + ["-pix_fmt", "yuv420p", "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2", str(OUT / f"{NAME}.mp4")])
        print(f"saved {OUT / (NAME + '.mp4')} ({n} frames{', with the sound' if SND else ''})  {info}  errors: {errs[:3]}")
    b.close()
