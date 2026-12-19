# Before and after pictures of where the rods are kept (ROADMAP Chapter 0 step 4, the rod pail): three moments, the same camera spots
# every run, in one strip.
#   joint  your first rod, arc on: a wide look at the joint from your side (where the rods sit, the stub bucket)
#   fetch  the helper taking a rod out for you at the rod change
#   carry  the helper carrying the rods and the stub bucket round when you change sides (as he passes the joint)
# Plays the root the way still.py does (you weld, bots run the rod; the helper brings your rods). Anyone else within 1 m of the camera
# is hidden for the picture. --old=<commit> serves that commit's play/*.js and parts/*.js (the before). Graphics card (d3d11).
#   python -I tests/pail_shots.py <name> [--old=HEAD]     Output: concepts/site/out/stills/<name>.jpg
import sys, pathlib, threading, functools, http.server, socketserver, time, subprocess, io
from playwright.sync_api import sync_playwright
from PIL import Image
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
NAME = sys.argv[1]; OLD = next((a[6:] for a in sys.argv if a.startswith("--old=")), None); VP = (960, 540)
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
# (camera, look at) in the joint's frame for side 1 (x out toward you, y up, z along the pipe); the other side mirrors x and z
CAMS = {"joint": ((-.9, 2.4, -1.9), (.4, .3, -.6)), "fetch": ((1.7, 1.25, -2.3), (.4, .5, -.8)), "carry": ((.3, 1.6, 1.5), (1.0, .6, .1))}  # joint: high over the far side of the pipe; fetch and carry: in front of the helper
WHEN = {"joint": "WELD.arcOn()&&(__W.G.rodT||0)>2",
        "fetch": "__W.G.ph==='rod'&&!__W.G.handed&&__W.GH.at&&(__W.GH.t-__W.GH.ts)>.9",
        "carry": "__W.G.hs===1&&CREW_S.byId.helper&&Math.abs(CREW_S.byId.helper.root.position.z)<.12"}
tiles = []; seen = {}
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist", "--mute-audio"]); ctx = b.new_context(viewport={"width": VP[0], "height": VP[1]}, device_scale_factor=1); cdn_cache.use(ctx)
    pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)[:300])); ev = pg.evaluate
    if OLD: pg.route("**/site/play/*.js*", old); pg.route("**/site/parts/*.js*", old)
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&shift=day&level=apprentice"); pg.wait_for_function("window.ready===true", timeout=300000)
    ev("window.NO_DEMO=1;window.NO_OWN_RODS=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('good');__HP.bot(1);0"); pg.locator("#uiTitle .uiB.main").click()
    t0 = time.time(); todo = list(CAMS)
    while todo and time.time() - t0 < 900:
        hit = ev("(()=>{tick(.05,2,false);" + "".join(f"if({WHEN[k]})return '{k}';" for k in todo) + "return null})()")
        if not hit: continue
        ev("tick(1/60,4,true)&&0"); sx = 1 if ev("__W.G.side") == 1 else -1
        if hit == "carry": sx = 1 if ev("__W.G.hS0") == 1 else -1
        (px, py, pz), (lx, ly, lz) = CAMS[hit]
        seen[hit] = ev(f"(()=>{{document.body.style.visibility='hidden';R.domElement.style.visibility='visible';cam.fov=50;cam.aspect={VP[0]}/{VP[1]};cam.updateProjectionMatrix();cam.position.set({px*sx},{py},{pz*sx});cam.lookAt({lx*sx},{ly},{lz*sx});cam.updateMatrixWorld();"
                       "const hid=[];for(const o of [...Object.values(CREW_S.byId),PLAY.me].filter(Boolean)){const q=o.root.position;if(o.root.visible&&Math.hypot(q.x-cam.position.x,q.z-cam.position.z)<1.0){o.root.visible=false;hid.push(o.root)}}"
                       "R.render(scene,cam);hid.forEach(o=>o.visible=true);const c=__W.can();return {t:+(performance.now()/1000).toFixed(1),ph:__W.G.ph,side:__W.G.side,can:c.position.toArray().map(v=>+v.toFixed(2))}})()")
        tiles.append((list(CAMS).index(hit), Image.open(io.BytesIO(pg.screenshot(type="png"))).resize((640, 360), Image.LANCZOS))); todo.remove(hit)
        pg.evaluate("document.body.style.visibility=''")
    b.close()
tiles.sort(key=lambda t: t[0]); strip = Image.new("RGB", (640 * len(tiles), 360)); [strip.paste(t, (640 * i, 0)) for i, (_, t) in enumerate(tiles)]
strip.save(OUT / f"{NAME}.jpg", quality=90); print(OUT / f"{NAME}.jpg", "| got", list(seen), "| missing", [k for k in CAMS if k not in seen], "|", seen, "| errors", errs[:2] or "none")
