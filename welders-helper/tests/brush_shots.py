# Close-up pictures of the wire wheel taking slag off the hot pass (ROADMAP Chapter 0 step 7). Plays the weld by itself (mode=weld) from
# the hot pass brush (--at=brush1), the bot running your wire wheel, and the --pass-th time the wheel passes --clock (hours past 12 on
# the right half, default 1.5) on its way down takes three frames 1/30 s apart from four fixed cameras: "wheel" (past the joint on
# the far side from you, looking back at the wheel's face), two looking down on the bead 2.5 cm behind and 2.5 cm ahead of the wheel, and one low
# over the bead 11 cm behind, looking along it at the wheel. --old=<commit> serves that commit's play/*.js and parts/*.js.
# --at=brush2 / buffcap would need the cap jobs (play/capjobs.js): not wired yet.
# --pass=N: the N-th time the wheel passes that clock (default 1: the wheel's first pass over fresh crust, where the edge between
# crust and clean steel is right at the wheel; by the third there's hardly any crust left to see).
#   python -I tests/brush_shots.py <name> [--old=HEAD] [--clock=1.5] [--pass=1]
# Output: concepts/site/out/stills/<name>.jpg (not in git): one row per camera, three frames across
import sys, pathlib, threading, functools, http.server, socketserver, time, subprocess, io, math
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
A = sys.argv; NAME = A[1]
arg = lambda k, d: next((a[len(k) + 3:] for a in A if a.startswith("--" + k + "=")), d)
OLD = arg("old", None); CLOCK = float(arg("clock", "1.5")); PASS = int(arg("pass", "1")); VP = (960, 540)
OUT = P / "concepts/site/out/stills"; OUT.mkdir(parents=True, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
srv = S(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
def old(route):
    u = route.request.url.split("/site/")[1].split("?")[0]; r = subprocess.run(["git", "show", f"{OLD}:./concepts/site/{u}"], cwd=str(P), capture_output=True)
    route.fulfill(status=200, content_type="application/javascript", body=r.stdout) if r.returncode == 0 else route.continue_()
# a camera at the wheel's contact point plus an offset in its own frame: n out from the pipe, t along the bead (the way the wheel is going), z along the pipe (+ is away from you)
CAM = """((n,t,z,lt,fov)=>{const ph=__RG.G.ph,s=Math.sin(ph),c=Math.cos(ph),PR0=typeof PR!=='undefined'?PR:.1095,PY0=typeof PY!=='undefined'?PY:.66;
 const cp=new THREE.Vector3(s*PR0,PY0+c*PR0,0),N=new THREE.Vector3(s,c,0),T=new THREE.Vector3(c,-s,0);
 const cam2=new THREE.PerspectiveCamera(fov,__VW__/__VH__,.01,40);cam2.position.copy(cp).addScaledVector(N,n).addScaledVector(T,t).add(new THREE.Vector3(0,0,z));
 cam2.lookAt(cp.clone().addScaledVector(T,lt));cam2.updateMatrixWorld();R.render(scene,cam2);return 0})"""
VIEWS = [("wheel", (.17, .0, .2, .0, 45)), ("bead behind the wheel, looking down on it", (.04, -.035, .03, -.025, 32)), ("bead ahead of the wheel, looking down on it", (.04, .035, .03, .025, 32)), ("along the brushed bead", (.045, -.11, .035, .0, 50))]
rows = {k: [] for k, _ in VIEWS}
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist", "--mute-audio"]); ctx = b.new_context(viewport={"width": VP[0], "height": VP[1]}, device_scale_factor=1); cdn_cache.use(ctx)
    pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)[:300])); ev = pg.evaluate
    if OLD: pg.route("**/site/play/*.js*", old); pg.route("**/site/parts/*.js*", old)
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&shift=day&level=apprentice&mode=weld&at=brush1"); pg.wait_for_function("window.ready===true", timeout=300000)
    ev("window.NO_DEMO=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('good');__HP.bot(1);0"); pg.locator("#uiTitle .uiB.main").click()
    t0 = time.time()
    while time.time() - t0 < 600 and not ev("(()=>{tick(.05,3,false);return !!(__RG.G.on&&__RG.G.glide>=1)})()"): pass
    if not ev("!!__RG.G.on"): print("the brushing never started", errs[:2]); b.close(); sys.exit(1)
    gt = 0; hit = False; n = 0; inside = False
    while gt < 240 and ev("!!__RG.G.on"):
        ev("tick(1/60,2,false)&&0"); gt += 1 / 30
        ph = ev("Math.atan2(Math.sin(__RG.G.ph),Math.cos(__RG.G.ph))"); now = ph > 0 and abs(ph * 6 / math.pi - CLOCK) < .06
        if now and not inside: n += 1
        inside = now
        if now and n >= PASS: hit = True; break
    if not hit: print("the wheel never passed", CLOCK, errs[:2]); b.close(); sys.exit(1)
    info = ev("(()=>{const G=__RG.G,k=G.sl.length,i=Math.round(((G.ph%(2*Math.PI))+2*Math.PI)%(2*Math.PI)/(2*Math.PI)*k)%k,at=d=>+G.sl[(i+d+k)%k].toFixed(2);return 'crust here '+at(0)+', 3 bins ahead '+at(3)+', 3 behind '+at(-3)})()") + ev("(()=>{let v=0,m=0;for(const L of (window.HOT&&HOT.glows)||[]){if(L.visible)v++;const c=L.geometry.attributes.color;if(c)for(let i=0;i<c.array.length;i++)m=Math.max(m,c.array[i])}return ' | hot pass glow layers shown '+v+', brightest '+m.toFixed(2)})()")
    ev("document.body.style.visibility='hidden';R.domElement.style.visibility='visible';0")
    for f in range(3):
        if f: ev("tick(1/30,1,false)&&0")
        for k, v in VIEWS:
            ev(CAM.replace("__VW__", str(VP[0])).replace("__VH__", str(VP[1])) + f"({','.join(map(str, v))})")
            rows[k].append(Image.open(io.BytesIO(pg.screenshot(type="png"))).convert("RGB"))
    b.close()
tw, th = VP[0] // 2, VP[1] // 2; sheet = Image.new("RGB", (tw * 3, th * len(VIEWS))); d = ImageDraw.Draw(sheet)
for r, (k, _) in enumerate(VIEWS):
    for f, im in enumerate(rows[k]):
        sheet.paste(im.resize((tw, th), Image.LANCZOS), (tw * f, th * r)); lab = f"{k}, frame {f + 1} ({f}/30 s)"
        d.rectangle((tw * f, th * r, tw * f + 8 + 6 * len(lab), th * r + 16), fill=(0, 0, 0)); d.text((tw * f + 4, th * r + 2), lab, fill=(255, 255, 255))
sheet.save(OUT / f"{NAME}.jpg", quality=90); print(OUT / f"{NAME}.jpg", "|", info, "| errors", errs[:2] or "none")
