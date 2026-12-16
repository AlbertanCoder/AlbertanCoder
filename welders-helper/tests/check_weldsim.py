# The weld by itself, 8-inch, from the title to the film: presses Start once, then bots weld, grind and brush. Nobody may walk to the truck, no orange
# button, no errors, every pass in order, the film at the end. Pictures at each job. --ok=slow|fast runs the root badly: the film has to show it.
import sys, pathlib, threading, functools, http.server, socketserver, time
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
opt = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--")); HOW = opt.get("ok") or "good"; fails = []
OUT = P / "concepts/site/out/weldsim"; OUT.mkdir(parents=True, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
srv = S(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
def ok(c, t): print(("PASS " if c else "FAIL ") + t); c or fails.append(t)
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist"])
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=1.5, has_touch=True, is_mobile=True); cdn_cache.use(ctx); pg = ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append("PAGE " + str(e)[:300])); pg.on("console", lambda m: m.type == "error" and errs.append(m.text[:300]))
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&shift=day&level=apprentice"); pg.wait_for_function("window.ready===true", timeout=300000); ev = pg.evaluate
    ok(ev("[MODE,PIPE,ROLE]") == ["weld", 8, "welder"], "opens on the 8-inch weld"); pg.screenshot(path=str(OUT / "0_title.png"))
    ev(f"window.NO_DEMO=1;window.NO_OWN_RODS=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('{HOW}');__HP.bot(1);__FC.bot('fill',1);__FC.bot('cap',1);0")
    pg.locator("#uiTitle .uiB.main").tap(); seen = []; far = 0; t = 0; t0 = time.time()
    while t < 1500 and time.time() - t0 < 540:
        j, x, z, card = ev("[tick(.05,20,false)&&(WELDSIM.cur()||'film'),PLAY.state.x,PLAY.state.z,__WC.W.shown]"); t += 1; far = max(far, abs(x), abs(z))
        if j not in seen:
            seen.append(j); ev("tick(.016,2,true)&&0"); pg.screenshot(path=str(OUT / f"{len(seen)}_{j}.png")); print(f"  {t:4d} s  {j}")
            if j != "root": print("       ", ev("(()=>{const k=WELDSIM.SEQ[WELDSIM.num(WELDSIM.cur()||'')-2]||'buffcap',r=PLAY.job[k]||{};return JSON.stringify([k,r.faults||r.slagLeft||r.tracksLeft,r.time])})()")[:230])
        if card: break
    ev("tick(.016,2,true)&&0"); pg.screenshot(path=str(OUT / "9_card.png"))
    ok(seen == ["root", "rootgrind", "hot", "brush1", "fill", "brush2", "cap", "buffcap", "film"], f"every pass in order: {seen}")
    ok(far < 3.2, f"nobody walked to the truck (furthest {far:.1f} m from the joint)"); ok(bool(card), f"film shown: {card}"); ok(not errs, f"no errors {errs[:2]}")
    if HOW == "good": ok(card == "good", "a good run shoots good")
    else: ok(card in ("repair", "cutout"), "a bad root shows on the film")
    b.close()
print("FAILED" if fails else "ALL PASS", fails); sys.exit(bool(fails))
