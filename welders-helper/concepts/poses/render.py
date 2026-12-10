"""Render body positions from concepts/poses/index.html, one image at a time.
Usage (from welders-helper/): python -I concepts/poses/render.py [pose[@view] ...] [--size=1280x720] [--js=EXPR] [--bake] [--sheet] [--all]
  pose@a / pose@b : side profile / front three-quarter; no @ renders both.  --all renders every pose in poses.json.
  --bake writes concepts/poses/poses_baked.json (per-bone rotation offsets after the clip).  --sheet builds out/sheet.png.
Serves the project root on a local port so the page can load ../../crew-model.js and the animation library in _assets_src/."""
import sys, json, pathlib, threading, functools, http.server, socketserver
sys.stdout.reconfigure(encoding="utf-8")
here = pathlib.Path(__file__).parent; root = here.parents[1]; out = here / "out"; out.mkdir(exist_ok=True)
opt = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--")); args = [a for a in sys.argv[1:] if not a.startswith("--")]
W, H = map(int, opt.get("size", "1280x720").split("x"))
names = list(json.loads((here / "poses.json").read_text(encoding="utf-8"))["poses"])
if "all" in opt: args = names
shots = [s for a in args for s in ([a] if "@" in a else [a + "@a", a + "@b"])]

def sheet():
    from PIL import Image, ImageDraw
    fs = [out / f"{n}_{v}.png" for n in names for v in "ab" if (out / f"{n}_{v}.png").exists()]
    tw, th = 640, 360; cols = 4; rows = (len(fs) + cols - 1) // cols
    sh = Image.new("RGB", (tw * cols, th * rows), (20, 20, 20))
    for i, f in enumerate(fs):
        im = Image.open(f).convert("RGB").resize((tw, th), Image.LANCZOS); sh.paste(im, ((i % cols) * tw, (i // cols) * th))
    sh.save(out / "sheet.png"); print("sheet ->", out / "sheet.png", len(fs), "images")

if shots or "js" in opt or "bake" in opt:
    from playwright.sync_api import sync_playwright
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(root))); port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        pg = b.new_page(viewport={"width": W, "height": H}); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type in ("error", "warning") and errs.append(m.text))
        pg.goto(f"http://127.0.0.1:{port}/concepts/poses/index.html?cap=1&pose=" + (shots[0].split("@")[0] if shots else names[0]))
        try: pg.wait_for_function("window.ready===true||window.err", timeout=180000)
        except Exception as ex: errs.append("never ready: " + str(ex).splitlines()[0])
        e = pg.evaluate("window.err||''")
        if e: print("ERROR:", e)
        if "js" in opt: print("js:", pg.evaluate(opt["js"]))
        if "bake" in opt: (here / "poses_baked.json").write_text(pg.evaluate("bakeAll()"), encoding="utf-8"); print("baked -> poses_baked.json")
        for s in shots:
            n, v = s.split("@"); errs.clear()
            pg.evaluate(f"pose({json.dumps(n)},{json.dumps(v)})"); f = out / f"{n}_{v}.png"; pg.screenshot(path=str(f))
            print(n, v, "->", f.name, "| errors:", errs or "none")
        b.close()
    srv.shutdown()
if "sheet" in opt: sheet()
