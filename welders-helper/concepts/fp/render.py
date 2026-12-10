"""Render stills (and optional video frames) of the first-person concept.
Usage (from welders-helper/): python -I concepts/fp/render.py <shot>[@seconds] ... [--size=1280x720] [--video=SECONDS] [--fps=20] [--out=prefix]
Serves concepts/fp/ on a local port; pictures go to concepts/fp/out/ (git-ignored)."""
import sys, pathlib, threading, functools, http.server, socketserver, subprocess
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf-8")
here = pathlib.Path(__file__).parent; out = here / "out"; out.mkdir(exist_ok=True)
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--")); shots = [a for a in sys.argv[1:] if not a.startswith("--")] or ["buff", "root", "heat"]
W, H = map(int, opt.get("size", "1280x720").split("x")); pre = opt.get("out", "fp")
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(here))); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    for s in shots:
        name, _, at = s.partition("@"); at = float(at or 3)
        pg = b.new_page(viewport={"width": W, "height": H}); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
        pg.goto(f"http://127.0.0.1:{port}/index.html?cap=1&shot={name}" + ("&cam=" + opt["cam"] if "cam" in opt else ""))
        try: pg.wait_for_function("window.ready===true", timeout=180000)
        except Exception as ex: errs.append("never ready: " + str(ex).splitlines()[0])
        if "js" in opt:
            r = pg.evaluate(opt["js"])
            if isinstance(r, str) and r.startswith("data:image/png;base64,"):
                import base64; (out / f"{pre}_js.png").write_bytes(base64.b64decode(r.split(",", 1)[1])); r = f"saved {pre}_js.png"
            print("js:", r)
        if "video" in opt:
            fps = int(opt.get("fps", 20)); n = int(float(opt["video"]) * fps); d = out / f"{pre}_{name}_frames"; d.mkdir(exist_ok=True)
            for i in range(n):
                pg.evaluate(f"renderAt({i / fps + .5})"); pg.screenshot(path=str(d / f"{i:04d}.png"))
            mp4 = out / f"{pre}_{name}.mp4"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", str(d / "%04d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", str(mp4)], check=True)
            print(name, "->", mp4.name, "| errors:", errs or "none")
        else:
            pg.evaluate(f"renderAt({at})"); f = out / f"{pre}_{name}.png"; pg.screenshot(path=str(f)); print(name, "->", f.name, "| errors:", errs or "none")
        pg.close()
    b.close()
srv.shutdown()
