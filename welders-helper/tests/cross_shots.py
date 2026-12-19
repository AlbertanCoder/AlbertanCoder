# Before and after pictures of the side change (ROADMAP Chapter 0 step 5, crossing the pipe on the grinder side): one fixed camera,
# high on the side you weld first, side-on to the pipe, the grinder side to the left; sees the joint, the grinder rack and both crossings
# (from the far side the sun is behind everyone; from nearer the joint's end the helper's crossing sits behind the rack). The rest of the crew is hidden for the picture. From the moment the side change
# starts, a frame every --gap seconds of game time (--n frames, 4 to a row), so you can follow Griff (you, in the welder role) and
# then the helper over the pipe. Plays the root the way pail_shots.py does (bots run the rod). --old=<commit> serves that commit's
# play/*.js and parts/*.js (the before). --role=helper|welder picks the role (default: the game's own, as pail_shots.py).
#   python -I tests/cross_shots.py <name> [--old=HEAD] [--n=12] [--gap=1.0] [--role=welder|helper] [--cam=x,y,z,lx,ly,lz]
# Output: concepts/site/out/stills/<name>.jpg (not in git)
import sys, pathlib, threading, functools, http.server, socketserver, time, subprocess, io
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
A = sys.argv; NAME = A[1]
arg = lambda k, d: next((a[len(k) + 3:] for a in A if a.startswith("--" + k + "=")), d)
OLD = arg("old", None); N = int(arg("n", 12)); GAP = float(arg("gap", 1.0)); ROLE = arg("role", None); VP = (960, 540)
CAM = [float(v) for v in arg("cam", "2.5,1.9,.55,0,.62,.62").split(",")]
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
tiles = []; info = []
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist", "--mute-audio"]); ctx = b.new_context(viewport={"width": VP[0], "height": VP[1]}, device_scale_factor=1); cdn_cache.use(ctx)
    pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)[:300])); ev = pg.evaluate
    if OLD: pg.route("**/site/play/*.js*", old); pg.route("**/site/parts/*.js*", old)
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&shift=day&level=apprentice" + (f"&role={ROLE}" if ROLE else "")); pg.wait_for_function("window.ready===true", timeout=300000)
    ev("window.NO_DEMO=1;window.NO_OWN_RODS=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('good');__HP.bot(1);0"); pg.locator("#uiTitle .uiB.main").click()
    t0 = time.time(); t1 = t0
    while time.time() - t0 < 900 and not ev("(()=>{tick(.05,3,false);return __W.G.ph==='switch'})()"):
        if time.time() - t1 > 30: t1 = time.time(); print(f"{t1 - t0:4.0f}s", ev("[PLAY.role,WELDSIM.cur&&WELDSIM.cur(),__W.G.ph,__W.G.side,+(__W.G.u||0).toFixed(3)]"), flush=True)
    if ev("__W.G.ph") != "switch": print("never reached the side change", ev("[PLAY.role,__W.G.ph,__W.G.side,__W.G.u]"), errs[:2]); b.close(); sys.exit(1)
    px, py, pz, lx, ly, lz = CAM
    for i in range(N):
        if i: ev(f"tick(1/30,{round(GAP * 30)},false)&&0")
        ev("tick(1/60,1,true)&&0")
        info.append(ev(f"(()=>{{document.body.style.visibility='hidden';R.domElement.style.visibility='visible';cam.fov=50;cam.aspect={VP[0]}/{VP[1]};cam.updateProjectionMatrix();cam.position.set({px},{py},{pz});cam.lookAt({lx},{ly},{lz});cam.updateMatrixWorld();"
                       "if(PLAY.me)PLAY.me.root.visible=true;const hid=[];for(const[k,o]of Object.entries(CREW_S.byId))if(k!=='griff'&&k!=='helper'&&o.root.visible){o.root.visible=false;hid.push(o.root)}R.render(scene,cam);hid.forEach(o=>o.visible=true);const g=CREW_S.byId.griff||null,h=CREW_S.byId.helper||null,f=o=>o?o.root.position.toArray().map(v=>+v.toFixed(2)):null;"
                       "return {ph:__W.G.ph,sw:__W.G.sw,hs:__W.G.hs,gz:__W.G.gz,griff:f(g),helper:f(h)}})()"))
        im = Image.open(io.BytesIO(pg.screenshot(type="png"))).resize((480, 270), Image.LANCZOS); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 62, 18), fill=(0, 0, 0)); d.text((4, 3), f"{i * GAP:4.1f} s", fill=(255, 255, 255)); tiles.append(im)
        pg.evaluate("document.body.style.visibility=''")
    b.close()
cols = 4; rows = (len(tiles) + cols - 1) // cols; sheet = Image.new("RGB", (480 * cols, 270 * rows))
for i, t in enumerate(tiles): sheet.paste(t, (480 * (i % cols), 270 * (i // cols)))
sheet.save(OUT / f"{NAME}.jpg", quality=90); print(OUT / f"{NAME}.jpg", "| errors", errs[:2] or "none")
for i, x in enumerate(info): print(f"{i * GAP:5.2f}s", x)
