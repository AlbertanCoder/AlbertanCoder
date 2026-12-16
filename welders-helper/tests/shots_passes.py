# Pictures of the weld the way you see it: every pass at about 1, 3 and 5 o'clock on the first side, through the hood. One sheet: concepts/site/out/passes/sheet.png
# --wide: the step-back view instead. --land: phone sideways.
import sys, pathlib, threading, functools, http.server, socketserver, time
from playwright.sync_api import sync_playwright
from PIL import Image
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
WIDE = "--wide" in sys.argv; LAND = "--land" in sys.argv; OUT = P / "concepts/site/out/passes"; OUT.mkdir(parents=True, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
srv = S(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist"]); vp = {"width": 844, "height": 390} if LAND else {"width": 390, "height": 844}
    ctx = b.new_context(viewport=vp, device_scale_factor=2, has_touch=True, is_mobile=True); cdn_cache.use(ctx); pg = ctx.new_page(); pg.on("pageerror", lambda e: print("ERROR", str(e)[:300]))
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&shift=day&level=apprentice"); pg.wait_for_function("window.ready===true", timeout=300000); ev = pg.evaluate
    ev("window.NO_DEMO=1;window.NO_OWN_RODS=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('good');__HP.bot(1);__FC.bot('fill',1);__FC.bot('cap',1);0"); pg.locator("#uiTitle .uiB.main").tap(); got = {}; t0 = time.time()
    while len(got) < 12 and time.time() - t0 < 260:
        j, c, arc, side = ev("[tick(.05,6,false)&&WELDSIM.cur()||'film',WELD.clockOf(WELD.phAt(WELD.G.side||1,WELD.G.u)),WELD.arcOn(),WELD.G.side]")
        if j == "film": break
        if j in ("root", "hot", "fill", "cap") and arc and side == 1 and c in (1, 3, 5) and (j, c) not in got and ev("WELD.G.rodT>1.5"):
            if WIDE: ev("WELD.G.lens=false;0")
            ev("tick(1/60,30,true)&&0"); f = OUT / f"{j}_{c}{'_wide' if WIDE else ''}.png"; pg.screenshot(path=str(f)); got[(j, c)] = f
    b.close()
w, h = (422, 195) if LAND else (390, 844); sh = Image.new("RGB", (w * 6, h * 2))
for i, j in enumerate(("root", "hot", "fill", "cap")):
    for k, c in enumerate((1, 3, 5)):
        if (j, c) in got: n = i * 3 + k; sh.paste(Image.open(got[(j, c)]).convert("RGB").resize((w, h)), ((n % 6) * w, (n // 6) * h))
sh.save(OUT / f"sheet{'_wide' if WIDE else ''}{'_land' if LAND else ''}.png"); print(len(got), "pictures", sorted(got))
