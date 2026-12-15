"""The view from inside the hood (play/hood.js): runs the root with the thumb bot at upright iPhone size and takes pictures of the hood-down
view at the top, the side and the bottom, frames close together, and the bead fading after the arc breaks. Look at them beside real frames.
Usage (from welders-helper/): python -I tests/check_hood.py [--mode=good|slow|fast] [--at=.06,.35,.7] -> concepts/site/out/hood/*.png"""
import sys, pathlib, threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import cdn_cache
sys.stdout.reconfigure(encoding="utf-8")
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--")); MODE = opt.get("mode", "good"); AT = [float(x) for x in opt.get("at", ".06,.35,.7").split(",")]
root = pathlib.Path(__file__).resolve().parent.parent / "concepts"; OUT = root / "site" / "out" / "hood"; OUT.mkdir(parents=True, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(root))); srv.daemon_threads = True; threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, has_touch=True, is_mobile=True); cdn_cache.use(ctx); pg = ctx.new_page()
    errs = []; pg.on("console", lambda m: m.type in ("error", "warning") and errs.append(m.text[:600])); pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&at=root&shift=day&role=welder&level=apprentice"); pg.wait_for_function("window.ready===true", timeout=300000); E = pg.evaluate
    if not E("!!window.HOOD"): pg.add_script_tag(url="play/hood.js")
    shot = lambda n: (E("tick(.016,1,true)&&0"), pg.screenshot(path=str(OUT / f"{n}.png")))
    pg.locator("#uiTitle .uiB.main").tap(); E("tick(.05,10,false)&&0"); E(f"__W.bot(1);RUNROD.bot('{MODE}');__W.enter()")
    st = lambda: E("({ph:__W.G.ph,u:__W.G.u,side:__W.G.side,arc:WELD.arcOn(),hood:__W.hood()})"); want = list(AT); lit = False
    for i in range(1500):
        E("tick(.05,1,false)&&0"); s = st()
        if want and s["arc"] and s["hood"] > .9 and s["u"] > want[0]:
            n = f"u{int(want.pop(0) * 100):02d}"
            for k in range(4): shot(f"{n}_{k}"); E("tick(.05,2,false)&&0")
            if not want: lit = True
        if lit and not s["arc"]:
            for k in range(3): shot(f"fade_{k}"); E("tick(.05,5,false)&&0")
            break
    print("last:", s); print("errors:", errs[:6]); b.close()
