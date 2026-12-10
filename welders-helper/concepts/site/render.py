"""Render stills of the site-at-night concept, one browser page at a time (software GL is slow and this PC is low on RAM).
Usage (from welders-helper/): python -I concepts/site/render.py <view>[@seconds] ... [--size=1280x720] [--out=prefix] [--cam=x,y,z,lx,ly,lz] [--q=extra&query] [--js=expr]
Views: site, rig, line. Serves concepts/ (the page loads textures from ../fp/assets); pictures go to concepts/site/out/ (git-ignored)."""
import sys, pathlib, threading, functools, http.server, socketserver, time
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf-8")
here = pathlib.Path(__file__).parent; out = here / "out"; out.mkdir(exist_ok=True)
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--")); views = [a for a in sys.argv[1:] if not a.startswith("--")] or ["site"]
W, H = map(int, opt.get("size", "1280x720").split("x")); pre = opt.get("out", "site")
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(here.parent))); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    for v in views:
        name, _, at = v.partition("@"); at = float(at or 3)
        lock = out / ".render.lock"  # several builders share this PC: one software-GL browser at a time
        while True:
            try: lock.mkdir(); break
            except FileExistsError:
                if time.time() - lock.stat().st_mtime > 300: lock.rmdir()
                else: time.sleep(2)
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        pg = b.new_page(viewport={"width": W, "height": H}); errs = []; t0 = time.time()
        pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
        q = f"?cap=1&view={name}" + ("&cam=" + opt["cam"] if "cam" in opt else "") + ("&" + opt["q"] if "q" in opt else "")
        pg.goto(f"http://127.0.0.1:{port}/site/index.html" + q)
        try: pg.wait_for_function("window.ready===true", timeout=240000)
        except Exception as ex: errs.append("never ready: " + str(ex).splitlines()[0])
        if "js" in opt: print("js:", pg.evaluate(opt["js"]))
        pg.evaluate(f"renderAt({at})"); f = out / f"{pre}_{name}_{W}x{H}.png"; pg.screenshot(path=str(f))
        print(name, "->", f.name, f"| {time.time() - t0:.0f}s | errors:", errs or "none")
        pg.close(); b.close(); lock.rmdir()
srv.shutdown()
