"""How heavy the game is for a phone: load time on a phone-like connection and processor, and the work done every frame.
Loading is measured with the network held to fast 4G (9 Mbit/s, 150 ms) and the processor slowed 4x; a second visit is timed too
(the offline helper's saved copy, when served from the packed site). Per-frame cost is measured without the slow-down, as the
time the game's own code takes per frame (ms of script + draw submission) plus draw calls, triangles, lights and shader programs,
standing at the start, walking in the hoarding, buffing, and signalling. (This PC draws in software, so its frame rate says little
about a phone's graphics chip; the per-frame script time and the draw counts are what to compare.)
Usage (from welders-helper/): python -I tests/check_play_perf.py [--size=844x390] [--url=https://...] [--label=name] [--gfx=low|high] [--look=1|0] [--max-ready=8 --max-ms=12]
Writes concepts/site/out/perf_<label>.json and prints a summary; with --max-* it passes or fails on them."""
import sys, pathlib, threading, functools, http.server, socketserver, time, json
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import cdn_cache
sys.stdout.reconfigure(encoding="utf-8")
root = pathlib.Path(__file__).resolve().parent.parent / "concepts"; out = root / "site" / "out"; out.mkdir(exist_ok=True)
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
W, H = map(int, opt.get("size", "844x390").split("x")); label = opt.get("label", "now"); url = opt.get("url"); srv = None
if not url:
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(root))); srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start(); url = f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?mode=crew"
q = ("&" if "?" in url else "?") + ("gfx=" + opt["gfx"] if "gfx" in opt else "") + ("&look=" + opt["look"] if "look" in opt else "")  # --look=1 comic, --look=0 realistic
R = {"size": f"{W}x{H}", "url": url}; errs = []
def frame_cost(pg, secs=5):
    return pg.evaluate("""secs=>new Promise(done=>{const t=[];const st=window.step;let n=0,long=0,last=performance.now();
     window.step=function(){const a=performance.now();const r=st.apply(this,arguments);t.push(performance.now()-a);return r};
     const f=now=>{n++;if(now-last>100)long++;last=now;if(n<secs*60&&performance.now()-t0<secs*1000)requestAnimationFrame(f);else{window.step=st;
      t.sort((a,b)=>a-b);const i=R.info.render;done({frames:n,fps:+(n/((performance.now()-t0)/1000)).toFixed(1),scriptMsAvg:+(t.reduce((a,b)=>a+b,0)/t.length).toFixed(2),
       scriptMsP95:+t[Math.floor(t.length*.95)].toFixed(2),longFrames:long,drawCalls:i.calls,triangles:i.triangles,programs:R.info.programs.length,
       textures:R.info.memory.textures,geometries:R.info.memory.geometries,heapMB:performance.memory?Math.round(performance.memory.usedJSHeapSize/1e6):null})}};
     const t0=performance.now();requestAnimationFrame(f)})""", secs)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        ctx = b.new_context(viewport={"width": W, "height": H}, has_touch=True, is_mobile=True); cdn_cache.use(ctx)
        pg = ctx.new_page(); cdp = ctx.new_cdp_session(pg)
        pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text[:200]))
        net = {"bytes": 0, "requests": 0}
        cdp.send("Network.enable")
        cdp.on("Network.loadingFinished", lambda e: net.__setitem__("bytes", net["bytes"] + e.get("encodedDataLength", 0)) or net.__setitem__("requests", net["requests"] + 1))
        def throttle(on):
            cdp.send("Network.emulateNetworkConditions", {"offline": False, "latency": 150 if on else 0, "downloadThroughput": 9e6 / 8 if on else -1, "uploadThroughput": 2e6 / 8 if on else -1})
            cdp.send("Emulation.setCPUThrottlingRate", {"rate": 4 if on else 1})
        def load(tag):
            net["bytes"] = net["requests"] = 0; throttle(True); t0 = time.time()
            pg.goto(url + q, timeout=300000, wait_until="commit")
            pg.wait_for_function("document.getElementById('load')&&1", timeout=300000); t_html = time.time() - t0
            pg.wait_for_function("window.ready===true", timeout=600000, polling=200); t_ready = time.time() - t0
            pg.wait_for_function("!document.getElementById('load')", timeout=120000, polling=200); t_shown = time.time() - t0
            throttle(False)
            R[tag] = {"readySec": round(t_ready, 1), "pictureSec": round(t_shown, 1), "pageSec": round(t_html, 1), "MB": round(net["bytes"] / 1e6, 2), "requests": net["requests"]}
            print(f"{tag}: ready {t_ready:.1f}s, picture on screen {t_shown:.1f}s, {net['bytes']/1e6:.1f} MB in {net['requests']} requests", flush=True)
        load("firstVisit"); time.sleep(2); load("returnVisit")
        # start playing (tap Play if the title screen is up)
        if pg.evaluate("!!document.querySelector('#uiTitle .uiB.main')&&getComputedStyle(document.getElementById('uiTitle')).display!=='none'"):
            pg.locator("#uiTitle .uiB.main").tap(); time.sleep(1)
        R["lights"] = pg.evaluate("(()=>{let n={};scene.traverse(o=>{if(o.isLight)n[o.type]=(n[o.type]||0)+1});return n})()")
        R["shadowCasters"] = pg.evaluate("(()=>{let n=0;scene.traverse(o=>{if(o.isLight&&o.castShadow)n++});return n})()")
        R["skinned"] = pg.evaluate("(()=>{let n=0;scene.traverse(o=>{if(o.isSkinnedMesh&&o.visible)n++});return n})()")
        R["composer"] = pg.evaluate("typeof comp!=='undefined'&&!!comp")
        for tag, setup in [("standing", ""), ("walkingInHoarding", "__P.put(1.0,.6,Math.PI/2);__P.IN.my=-.6"),
                           ("buffing", "__P.IN.my=0;__P.put(.85,-.6,Math.PI);__B.enter()"),
                           ("signalling", "__B.leave();PLAY.tool=null;PLAY.job.buff={clean:100,misses:[],flats:[],time:9};__L.enter()")]:
            if setup: pg.evaluate(setup + ";0"); time.sleep(2.5)
            R[tag] = frame_cost(pg); r = R[tag]
            print(f"{tag}: {r['scriptMsAvg']} ms script per frame (95%: {r['scriptMsP95']}), {r['drawCalls']} draw calls, {r['triangles']} triangles, {r['programs']} shaders, {r['textures']} textures, {r['longFrames']} long frames, heap {r['heapMB']} MB", flush=True)
        print("lights", R["lights"], "shadow casters", R["shadowCasters"], "skinned meshes", R["skinned"], "bloom composer", R["composer"])
        R["errors"] = errs[:10]; print("errors:", errs[:5] or "none")
        b.close()
finally:
    if srv: srv.shutdown()
(out / f"perf_{label}.json").write_text(json.dumps(R, indent=1), encoding="utf-8")
fails = []
if "max-ready" in opt and R.get("firstVisit", {}).get("readySec", 1e9) > float(opt["max-ready"]): fails.append("first visit too slow")
if "max-ms" in opt and any(R.get(k, {}).get("scriptMsAvg", 1e9) > float(opt["max-ms"]) for k in ("standing", "walkingInHoarding", "buffing", "signalling")): fails.append("frame work too heavy")
if errs: fails.append("console errors")
if "max-ready" in opt or "max-ms" in opt: print("FAIL " + ", ".join(fails) if fails else "PASS"); sys.exit(1 if fails else 0)
