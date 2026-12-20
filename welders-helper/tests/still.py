# Close stills of the puddle through the hood, cropped round the rod tip and enlarged, side by side in one strip.
#   python still.py <name> [--touch (a phone: touch screen, its own layout)] [--old=<commit>] [--clock=0.3] [--n=4] [--gap=0.27] [--crop=420] [--set=<js>] [--level=journeyman] [--pre=<js run once at the start, e.g. RUNROD.bot('quick')>] [--when=<js that must be true too, e.g. WELD.G.side===2>] [--until=<js: then run on until this is true, e.g. the hood up between rods>]
# Built on tests/clip.py (same start, same bots). Output: concepts/site/out/stills/<name>.jpg
# Uses the graphics card (d3d11), which keeps the laptop cooler than the software drawing the checks use. Light enough for a quick look:
#   python -I tests/still.py bottom --clock=5.3 --n=3 --gap=2.5 --vp=960x540 --full   (whole frames as the root goes through the bottom)
import sys, pathlib, threading, functools, http.server, socketserver, time, subprocess, io
from playwright.sync_api import sync_playwright
from PIL import Image
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
A = sys.argv; NAME = A[1]
arg = lambda k, d: next((a[len(k) + 3:] for a in A if a.startswith("--" + k + "=")), d)
OLD = arg("old", None); CLOCK = float(arg("clock", .3)); N = int(arg("n", 4)); GAP = float(arg("gap", .27)); CROP = int(arg("crop", 420)); SET = arg("set", None); PROBE = arg("probe", None); VP = [int(v) for v in arg("vp", "1920x1080").split("x")]; PASS = arg("pass", "root"); LEVEL = arg("level", "apprentice"); WHEN = arg("when", "true"); PRE = arg("pre", None)
OUT = P / "concepts/site/out/stills"; OUT.mkdir(parents=True, exist_ok=True)  # not saved in git
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
srv = S(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
def old(route):
    f = route.request.url.split("/site/play/")[1].split("?")[0]; r = subprocess.run(["git", "show", f"{OLD}:./concepts/site/play/{f}"], cwd=str(P), capture_output=True)
    route.fulfill(status=200, content_type="application/javascript", body=r.stdout) if r.returncode == 0 else route.continue_()
tiles = []
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist"]); ctx = b.new_context(viewport={"width": VP[0], "height": VP[1]}, device_scale_factor=1, **({"has_touch": True, "is_mobile": True} if "--touch" in A else {})); cdn_cache.use(ctx); pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)[:300])); pg.on("console", lambda m: m.type == "error" and errs.append(m.text[:300]))
    if OLD: pg.route("**/site/play/*.js*", old)
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&shift=day&level=" + LEVEL + ("" if PASS == "root" else f"&mode=weld&at={PASS}")); pg.wait_for_function("window.ready===true", timeout=300000); ev = pg.evaluate
    ev("window.NO_DEMO=1;window.NO_OWN_RODS=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('good');__HP.bot(1);" + (f"__FC.bot('{PASS}',1);" if PASS in ("fill", "cap") else "") + "0"); pg.locator("#uiTitle .uiB.main").click(); t0 = time.time()
    if PRE: ev(PRE + ";0")
    while time.time() - t0 < 560:
        j, arc, c, rt = ev("[tick(.05,3,false)&&WELDSIM.cur()||'film',WELD.arcOn()&&!(WELD.G.top>0),Math.abs(WELD.phAt(WELD.G.side||1,WELD.G.u))*6/Math.PI,WELD.G.rodT]")
        if j == PASS and arc and rt > 1.2 and c > CLOCK and ev(WHEN): break
    if SET: ev(SET + ";0")
    ev("tick(1/60,20,true)&&0")
    if "--after" in A:
        for _ in range(4000):
            if not ev("tick(1/60,6,true)&&0||WELD.arcOn()"): break
        print("arc broke; hood down:", ev("HOOD.on()"))
    UNTIL = arg("until", None)  # e.g. --until="WELD.G.ph==='feather'&&__W.hood()<.02": the hood's up between rods
    if UNTIL:
        for _ in range(4000):
            if ev(f"tick(1/60,3,true)&&0||!!({UNTIL})"): break
        print("until reached:", ev(f"!!({UNTIL})"))
    POST = arg("post", None)
    CLOCKS = [float(c) for c in arg("clocks", "").split(",") if c]  # e.g. --clocks=4.33,4.75,5.17: one frame as the arc passes each clock (hours, 6 the bottom), welding, past the rod's first second
    if CLOCKS: N = len(CLOCKS)
    for i in range(N):
        if POST: ev(POST + ";0")
        if CLOCKS:
            for _ in range(20000):
                if ev(f"tick(1/60,3,true)&&0||(WELD.arcOn()&&!(WELD.G.top>0)&&WELD.G.rodT>1.2&&Math.abs(WELD.phAt(WELD.G.side||1,WELD.G.u))*6/Math.PI>={CLOCKS[i]})"): break
            print(f"frame {i}: clock", round(ev("Math.abs(WELD.phAt(WELD.G.side||1,WELD.G.u))*6/Math.PI"), 2), "rod left", ev("+(WELD.G.rodLen||0).toFixed(3)"))
        else: ev(f"tick(1/60,{max(1, round(GAP * 60))},true)&&0")
        x, y = ev("(()=>{const v=HOOD.M.pud.position.clone().project(cam);return [(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]})()")
        im = Image.open(io.BytesIO(pg.screenshot(type="png")))
        if "--full" in A: tiles.append(im.resize((600, int(600 * im.size[1] / im.size[0])), Image.LANCZOS)); continue
        h = CROP // 2; tiles.append(im.crop((int(x - h), int(y - h * .9), int(x + h), int(y + h * 1.1))).resize((600, 600), Image.LANCZOS))
    if PROBE: print("probe:", ev(PROBE))
    b.close()
strip = Image.new("RGB", (600 * N, tiles[0].size[1])); [strip.paste(t, (600 * i, 0)) for i, t in enumerate(tiles)]
strip.save(OUT / f"{NAME}.jpg", quality=90); print(f"{OUT / (NAME + '.jpg')}   page errors: {errs[:2] if errs else 'none'}")
