# Before and after pictures (PLAN.md, "Before and after, at every milestone"). One bot-run joint at 1920 x 1080, same seed every time,
# so a shot taken later comes from the same place. Usage:  python tests/before_after.py <name>     e.g. before_2026-12-17
# Saves reports/before_after/<name>/: title.jpg, weld_<pass>_<clock>.jpg (through the hood), side_<pass>_<clock>.jpg (stepped back),
# job_<name>.jpg (every other job that comes by: grind, brush...), xray.jpg, shots.json (where each one was taken), sheet_weld.jpg, sheet_side.jpg
import sys, json, pathlib, threading, functools, http.server, socketserver, time
from playwright.sync_api import sync_playwright
from PIL import Image
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
NAME = next((a for a in sys.argv[1:] if not a.startswith("--")), "now"); OUT = P / "reports/before_after" / NAME; OUT.mkdir(parents=True, exist_ok=True)
PASSES = ("root", "hot", "fill", "cap"); CLOCKS = (12, 1, 3, 5, 6); LIMIT = 900
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
srv = S(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
STATE = "(()=>{const G=WELD.G;let cam=null;try{cam=[camera.position.toArray(),camera.quaternion.toArray(),camera.fov]}catch(e){}return {u:G.u,side:G.side,ph:G.ph,rodT:G.rodT,cam}})()"
shots = {}; errs = []
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist"])
    ctx = b.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1); cdn_cache.use(ctx); pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)[:300]))
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&shift=day&level=apprentice"); pg.wait_for_function("window.ready===true", timeout=300000); ev = pg.evaluate
    def snap(name, job, clock=None, frames=30):
        ev(f"tick(1/60,{frames},true)&&0"); pg.screenshot(path=str(OUT / f"{name}.jpg"), type="jpeg", quality=90); st = ev(STATE); st.update(job=job, clock=clock); shots[name] = st
    pg.wait_for_timeout(600); pg.screenshot(path=str(OUT / "title.jpg"), type="jpeg", quality=90); shots["title"] = {}
    ev("window.NO_DEMO=1;window.NO_OWN_RODS=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('good');__HP.bot(1);__FC.bot('fill',1);__FC.bot('cap',1);0"); pg.locator("#uiTitle .uiB.main").click(); t0 = time.time(); seen = {}
    while time.time() - t0 < LIMIT:
        j, c, arc, side, rodT = ev("[tick(.05,6,false)&&WELDSIM.cur()||'film',WELD.clockOf(WELD.phAt(WELD.G.side||1,WELD.G.u)),WELD.arcOn(),WELD.G.side,WELD.G.rodT]")
        if j == "film": ev("tick(.05,40,false)&&0"); snap("xray", "film"); break
        if j in PASSES:
            if arc and side == 1 and c in CLOCKS and f"weld_{j}_{c}" not in shots and rodT > 1.5:
                snap(f"weld_{j}_{c}", j, c); ev("WELD.G.lens=false;WELD.G.cut=true;0"); snap(f"side_{j}_{c}", j, c, 150); ev("WELD.G.lens=true;WELD.G.cut=true;tick(1/60,90,true)&&0")  # the cut between views fades for about two seconds
        else:
            seen[j] = seen.get(j, 0) + 1
            if seen[j] == 12: snap(f"job_{j}", j)
    took = time.time() - t0; b.close()
json.dump(shots, open(OUT / "shots.json", "w"), indent=1)
for kind in ("weld", "side"):
    w, h = 640, 360; sh = Image.new("RGB", (w * 3, h * 4))
    for i, j in enumerate(PASSES):
        for k, cs in enumerate(((12, 1), (3,), (6, 5))):
            f = next((OUT / f"{kind}_{j}_{c}.jpg" for c in cs if f"{kind}_{j}_{c}" in shots), None)
            if f: sh.paste(Image.open(f).convert("RGB").resize((w, h)), (k * w, i * h))
    sh.save(OUT / f"sheet_{kind}.jpg", quality=88)
print(len(shots), "pictures in", round(took), "s:", " ".join(sorted(shots))); print("page errors:", errs[:3] if errs else "none")
