# The packed copy, the way it goes online (concepts/site/play/deploy.py <folder>): the whole weld to the film, the look and a lesson right after each pass
# and before the next tool comes out, Lessons off means none, no errors and no missing files. Usage: python tests/check_packed.py <folder>
import sys, pathlib, threading, functools, http.server, socketserver, time
from playwright.sync_api import sync_playwright
P = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(__file__).resolve().parent.parent / 'concepts/site/out/packed'; OUT.mkdir(parents=True, exist_ok=True); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import cdn_cache; bad = []
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(P))); srv.daemon_threads = True; threading.Thread(target=srv.serve_forever, daemon=True).start()
def ok(c, t): print(("PASS " if c else "FAIL ") + t); c or bad.append(t)
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist"]); ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=1.5, has_touch=True, is_mobile=True, service_workers="block"); cdn_cache.use(ctx); pg = ctx.new_page(); errs = []; miss = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:200])); pg.on("response", lambda r: r.status >= 400 and miss.append(r.url))
    for les in (True, False):
        pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/?manual=1&ui=1&seed=5&shift=day&level=apprentice" + ("&beta=1" if __import__("os").environ.get("BETA") else "")); pg.wait_for_function("window.ready===true", timeout=300000); ev = pg.evaluate
        if not les: ev("(()=>{const s=JSON.parse(localStorage.getItem('wh-settings')||'{}');s.lessons=false;localStorage.setItem('wh-settings',JSON.stringify(s))})()"); pg.reload(); pg.wait_for_function("window.ready===true", timeout=300000)
        ok(ev("PLAY.lessons()") == les, f"Lessons is {'on' if les else 'off'}")
        ev("window.NO_DEMO=1;window.NO_OWN_RODS=1;window.CUT_AUTO=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('good');__HP.bot(1);__FC.bot('fill',1);__FC.bot('cap',1);0"); pg.locator("#uiTitle .uiB.main").tap(); said = []; order = []; t0 = time.time(); card = None
        while time.time() - t0 < 200:
            card, on, nxt = ev("(()=>{/* the bot only grinds and brushes once the tool's out: it grabs the grinder a frame after the pass, which no thumb can */for(const[o,g]of[[__RG,__RG.G],[__BC,__BC.B]]){if(g.on&&g.bot==null)o.bot(1);else if(!g.on&&g.bot!=null)g.bot=null}for(let i=0;i<20&&!CUTAWAY.on();i++){tick(.05,1,false);for(const g of[__RG.G,__BC.B])if(!g.on)g.bot=null}return[__WC.W.shown,CUTAWAY.on(),WELDSIM.cur()]})()")
            if on:
                said.append(ev("document.querySelector('#ctE .l').textContent")); order.append(nxt) 
                if len(said) == 1: ev("tick(.016,2,true)&&0"); pg.screenshot(path=str(OUT / f"lesson_{'on' if les else 'off'}.png"))
                ev("CUTAWAY.close()")
            if card or (not les and len(said) >= 2): break
        if les and __import__("os").environ.get("BETA"): bt = ev("JSON.stringify({engine:!!window.WELDPHYS,beta:window.PUDDLE&&PUDDLE.P.beta||null,drops:window.PUDDLE&&PUDDLE.P.drops})"); ok('"engine":true' in bt and '"beta":{' in bt, f"Beta: the welding engine ran the root's puddle: {bt[:160]}")
        if les: ok(card == "good", f"whole weld to the film: {card}"); ok(len(said) == 4 and all(said), f"a short lesson after each pass: {said}"); ok(order == ["rootgrind", "brush1", "brush2", "buffcap"], f"each one comes up before the next tool does: {order}"); ev("tick(.016,2,true)&&0"); pg.screenshot(path=str(OUT / "card.png"))
        else: ok(len(said) >= 2 and not any(said), f"switched off, the look inside has no lesson: {said}")
    ok(not errs and not miss, f"no errors, no missing files {errs[:2]} {miss[:3]}"); b.close()
print("FAILED" if bad else "ALL PASS", bad)
