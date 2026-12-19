# Griff from outside while he welds, from fixed spots round the joint (the same spots every run, so a before and after line up).
#   python -I tests/pose_still.py <name> [--old=<commit>] [--clock=5.5] [--side=1] [--vp=960x540] [--views=end,under,his] [--q=duck=1]
# Plays the root the way check_pose does (you're the helper, Griff runs it himself), waits for the arc past --clock on --side,
# then renders three views: "end" along the pipe from beyond the joint (his head against the pipe's underside), "under" from the far
# side, low, looking under the pipe at him, and "his" a three-quarter view of his whole body from his own side.
# Anyone else standing within 1 m of a camera spot is hidden for that picture (the helper walking past blocked the end view).
# --old serves play/*.js and parts/*.js from that commit (the before). Uses the graphics card (d3d11).
# Output: concepts/site/out/stills/<name>.jpg (one strip, the views side by side, each 600 wide) and a probe line.
import sys, pathlib, threading, functools, http.server, socketserver, time, subprocess, io
from playwright.sync_api import sync_playwright
from PIL import Image
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
A = sys.argv; NAME = A[1]
arg = lambda k, d: next((a[len(k) + 3:] for a in A if a.startswith("--" + k + "=")), d)
OLD = arg("old", None); CLOCK = float(arg("clock", 5.5)); SIDE = int(arg("side", 1)); VP = [int(v) for v in arg("vp", "960x540").split("x")]
VIEWS = arg("views", "end,under,his").split(","); QX = arg("q", "")  # --q=duck=1: more address options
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
# camera spots in the joint's own frame for side 1 (x out toward Griff, y up, z along the pipe); side 2 mirrors x
CAMS = {"end": ((.55, .42, -1.75), (.28, .52, .1)), "under": ((-1.45, .3, .55), (.3, .45, .1)), "his": ((1.75, .85, 1.25), (.3, .5, .05))}
tiles = []
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist"]); ctx = b.new_context(viewport={"width": VP[0], "height": VP[1]}, device_scale_factor=1); cdn_cache.use(ctx); pg = ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:300])); pg.on("console", lambda m: m.type == "error" and errs.append(m.text[:300]))
    if OLD: pg.route("**/site/play/*.js*", old); pg.route("**/site/parts/*.js*", old)
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=3&shift=day&at=root" + ("&" + QX if QX else "")); pg.wait_for_function("window.ready===true", timeout=300000); ev = pg.evaluate
    pg.locator("#uiTitle .uiB.main").click(); ev("tick(.05,40,false)&&0")
    ev("__P.put(.85,-.55,Math.PI/2)"); ev("tick(.05,40,false)&&0"); ev("__P.act()"); ev("tick(.05,20,false)&&0"); ev("__W.G.bot=1")
    t0 = time.time(); ok = False
    while time.time() - t0 < 600:
        s, arc, c, rt = ev("[tick(.05,4,false)&&__W.G.side,WELD.arcOn(),Math.abs(WELD.phAt(__W.G.side||1,__W.G.u))*6/Math.PI,__W.G.rodT||0]")
        if s == SIDE and arc and c >= CLOCK and rt > 1: ok = True; break
    ev("tick(1/60,6,true)&&0")
    probe = ev("""(()=>{const g=CREW_S.byId.griff,B=g.bones,V=()=>new THREE.Vector3(),H=B.Head.getWorldPosition(V()),t=WELD.arcPoint(V());
      return {clock:+(Math.abs(WELD.phAt(__W.G.side,__W.G.u))*6/Math.PI).toFixed(2),st:__W.G.st,head:H.toArray().map(v=>+v.toFixed(3)),
      headUnderPipeBottom:+((PY-PR)-H.y).toFixed(3),headOut:+(Math.abs(H.x)-PR).toFixed(3),arc:t.toArray().map(v=>+v.toFixed(3))}})()""")
    sx = 1 if SIDE == 1 else -1
    for v in VIEWS:
        (px, py, pz), (lx, ly, lz) = CAMS[v]
        ev(f"CREW_S.byId.griff.bones.Head.scale.setScalar(1);CREW_S.byId.griff.root.updateMatrixWorld(true);document.body.style.visibility='hidden';R.domElement.style.visibility='visible';cam.fov=50;cam.aspect={VP[0]}/{VP[1]};cam.updateProjectionMatrix();cam.position.set({px*sx},{py},{pz});cam.lookAt({lx*sx},{ly},{lz});cam.updateMatrixWorld();window.__HID=[];for(const o of [...Object.values(CREW_S.byId).filter(c=>c!==CREW_S.byId.griff),PLAY.me].filter(Boolean)){{const q=o.root.position;if(o.root.visible&&Math.hypot(q.x-cam.position.x,q.z-cam.position.z)<1.0){{o.root.visible=false;__HID.push(o.root)}}}}R.render(scene,cam);__HID.forEach(o=>o.visible=true)")
        im = Image.open(io.BytesIO(pg.screenshot(type="png"))); tiles.append(im.resize((600, int(600 * im.size[1] / im.size[0])), Image.LANCZOS))
    b.close()
strip = Image.new("RGB", (600 * len(tiles), tiles[0].size[1])); [strip.paste(t, (600 * i, 0)) for i, t in enumerate(tiles)]
strip.save(OUT / f"{NAME}.jpg", quality=90)
print(f"{OUT / (NAME + '.jpg')}  reached: {ok}  probe: {probe}  page errors: {errs[:2] if errs else 'none'}")
