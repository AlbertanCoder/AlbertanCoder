"""Root runs at upright iPhone size with the thumb bot; per run: keyhole, saves, repairs, faults, time; pictures at chosen moments."""
import sys, pathlib, threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import cdn_cache
sys.stdout.reconfigure(encoding="utf-8")
root = pathlib.Path(__file__).resolve().parent.parent / "concepts"; OUT = root / "site" / "out" / "root"; OUT.mkdir(parents=True, exist_ok=True)
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(root))); srv.daemon_threads = True; threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    for level in opt.get("levels", "apprentice,journeyman").split(","):
        for mode in opt.get("modes", "good,save,lazy,slow,fast").split(","):
            ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, has_touch=True, is_mobile=True); cdn_cache.use(ctx); pg = ctx.new_page()
            errs = []; pg.on("console", lambda m: m.type == "error" and errs.append(m.text[:300])); pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&at=root&shift=day&role=welder&level={level}"); pg.wait_for_function("window.ready===true", timeout=300000); E = pg.evaluate
            if not E("!!window.HOOD"): pg.add_script_tag(url="play/hood.js")
            shot = lambda n: (E("tick(.016,1,true)&&0"), pg.screenshot(path=str(OUT / f"{level[0]}_{mode}_{n}.png")))
            pg.locator("#uiTitle .uiB.main").tap(); E("tick(.05,10,false)&&0"); E(f"__W.bot(1);RUNROD.bot('{mode}');__W.enter()")
            done = set(); kmax = 0; rods = 0; tr = []; t0 = None
            for i in range(9000):
                s = E("(tick(.05,1,false),{ph:__W.G.ph,u:__W.G.u,side:__W.G.side,t:__W.G.t,k:RUNROD.RR.k,kh:RUNROD.RR.kh,d:RUNROD.RR.danger,sv:RUNROD.RR.saves,op:RUNROD.RR.opened,rl:__W.G.rodLen,rn:__W.G.rodN,arc:WELD.arcOn(),reps:__W.G.repairs.length,f:__W.G.faults.map(f=>f.kind+'@'+f.clock+':'+f.why),root:!!PLAY.job.root})")
                kmax = max(kmax, s["kh"] or 0)
                if s["op"] and t0 is None: t0 = i
                if s["d"] > .45 and "open" not in done: done.add("open"); shot("open")
                if s["reps"] and "blown" not in done: done.add("blown"); print("   opened for", round((i - (t0 or i)) * .05, 2), "s before it blew"); shot("blown")
                if s["sv"] and "saved" not in done: done.add("saved"); shot("saved")
                if s["arc"] and s["u"] > .2 and "run" not in done: done.add("run"); shot("run")
                if s["root"]: break
            print(f"{level} {mode}: {s['t']:.0f} s, {s['rn']} rods, biggest keyhole {kmax:.1f}, saves {s['sv']}, repairs {s['reps']}, faults {s['f']}, root in {s['root']}, errors {errs[:2]}", flush=True); ctx.close()
    b.close()
