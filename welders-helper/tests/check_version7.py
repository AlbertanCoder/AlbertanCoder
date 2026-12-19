"""Version 7 with real touches at upright iPhone size: two thumbs on the rod at once (play/rodpad.js), the flashlight look inside (play/lookin.js), and you
grinding your own root: what your wheel skips stays in there and ends up on the hot pass's film. Run: python -I tests/check_version7.py"""
import sys, pathlib, threading, functools, http.server, socketserver, json
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
OUT = P / "concepts/site/out/v7"; OUT.mkdir(parents=True, exist_ok=True); fails = []; sys.stdout.reconfigure(encoding="utf-8")
def ok(c, m): print(("ok   " if c else "FAIL ") + m, flush=True); c or fails.append(m)
class Srv(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = Srv(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=1.5, has_touch=True, is_mobile=True); cdn_cache.use(ctx); pg = ctx.new_page(); errs = []
    pg.on("console", lambda m: m.type == "error" and errs.append(m.text[:300])); pg.on("pageerror", lambda e: errs.append("PAGE " + str(e)[:300]))
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&at=root&shift=day&role=welder&level=apprentice"); pg.wait_for_function("window.ready===true", timeout=300000)
    ev = pg.evaluate; tk = lambda n=1, d="false": ev(f"tick(.05,{n},{d})&&0"); pic = lambda n: (tk(1, "true"), pg.screenshot(path=str(OUT / f"{n}.png")))
    pg.locator("#uiTitle .uiB.main").tap(); tk(10); ev("window.NO_DEMO=1;__W.bot(1);RUNROD.bot('good');__W.enter()")
    for _ in range(4000):
        if ev("(tick(.05,1,false),__W.G.ph==='strike'&&RUNROD.RR.settled)"): break
    ev("RUNROD.bot(null);__W.bot(null)"); cdp = ctx.new_cdp_session(pg); pts = {}
    def T(kind, i, x=0, y=0):
        if kind == "end": q = pts.pop(i, (x, y)); cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": [dict(id=i, x=q[0], y=q[1])]}); return
        new = i not in pts; pts[i] = (x, y); cdp.send("Input.dispatchTouchEvent", {"type": "touchStart" if new else "touchMove", "touchPoints": [dict(id=k, x=v[0], y=v[1]) for k, v in pts.items()]})
    tk(4); sh = lambda s: ev(f"(()=>{{const e=document.querySelector('{s}');if(!e)return null;const r=e.getBoundingClientRect();return getComputedStyle(e).display==='none'?null:[r.x+r.width/2,r.y+r.height/2,r.width,r.height]}})()")
    pad = sh("#rdP"); ok(bool(pad) and ev("!RODPAD.yours()") and ev("document.querySelector('#rdP .gz').style.display") == "block", "Griff has your wrist to start with: his rod pad is up, with the green zone"); ok(bool(sh("#rdS")), "and there's a button to take it"); pg.touchscreen.tap(pad[0], pad[1]); tk(3); ok(ev("RODPAD.yours()"), "tap the pad and the angle is yours")
    r = ev("(()=>{const d=document.getElementById('rrR');return[d.style.display,parseFloat(d.style.left),parseFloat(d.style.top)]})()"); ok(r[0] == "block", "the green ring is up")
    T("start", 1, r[1], r[2]); tk(); tk(); tk(); tk(); T("move", 1, r[1], r[2] + 22)  # the rod's on: scratch it like a match (play/runrod.js scratched)
    for _ in range(40):
        tk()
        if ev("WELD.G.ph") == "weld": break
    # right thumb runs; left thumb comes down on the pad, slides down (lays the rod down), then left (shoves it in)
    TIP = "()=>{const G=WELD.G,u=G.u,f=q=>{G.u=q;const v=WELD.arcPoint(new THREE.Vector3()).project(cam);return[(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]},a=f(u),b=f(u+.01);G.u=u;return[a,b]}"
    def run(n, pad_at=None):
        for _ in range(n):
            a, q = ev(TIP); dx, dy = q[0] - a[0], q[1] - a[1]; L = (dx * dx + dy * dy) ** .5 or 1; v = ev("RUNROD.RR.v") * 2.5 * 27; x = max(-30, min(40, (1.0 - v) * 12)); adv = .05 / (2.5 * 27) * L / .01 * 1.0 + x; T("move", 1, a[0] + dx / L * adv, a[1] + dy / L * adv + 110)
            if pad_at: T("move", 2, *pad_at)
            tk()
    run(30); u0 = ev("WELD.G.u"); a0 = ev("RODPAD.ang"); px, py = pad[0], pad[1]; run(6, (px, py)); run(14, (px, py + 40)); a1 = ev("RODPAD.ang"); run(16, (px - 46, py + 40)); pu = ev("RODPAD.push"); dg = ev("RODPAD.dig"); ok(ev("WELD.G.ph") == "weld" and ev("WELD.G.u") > u0, "the arc never broke with two thumbs down")
    ok(a1 > a0 + 15, f"slide down lays the rod down ({a0:.0f} to {a1:.0f} degrees)"); ok(pu > .8 and dg > 1, f"slide left shoves it in (push {pu:.2f}, digs {dg:.2f})"); pic("1_shoved_in"); run(30, (px + 44, py + 40)); ok(ev("RUNROD.RR.lng") > .5, "slide right and the arc goes long"); pic("2_long_arc")
    ev("window.__ups=[];for(const k of ['pointerup','pointercancel'])document.getElementById('rdP').addEventListener(k,e=>__ups.push(k+e.pointerId),true)"); T("end", 2); run(24); print("     pad saw:", ev("__ups"), "still held:", ev("RODPAD.held")); ok(abs(ev("RODPAD.push")) < .12 and ev("RODPAD.ang") > a0 + 10, f"let go: the push springs back, the angle stays ({ev('RODPAD.push'):.2f}, {ev('RODPAD.ang'):.0f})"); T("end", 1)
    # the rest of the root by the bot, with one bad stretch, then it's all yours again
    ev("RODPAD.take(false);WELD.G.ph==='lift'&&0;__W.bot(1);RUNROD.bot('good')"); ev("(()=>{let n=0;while(!PLAY.job.root&&n++<16000){tick(.05,1,false);if(WELD.G.ph==='done'){RUNROD.bot(null);__W.bot(null)}}})()"); tk(40)
    ok(ev("!!PLAY.job.root"), "root's in: " + str(ev("PLAY.job.root&&PLAY.job.root.line"))); ok(not ev("!!(__RG.G.cw)"), "nobody grinds it for you")
    lk = sh("#lkB"); ok(bool(lk), "Look inside is offered"); pic("3_after_root")
    if lk:
        pg.touchscreen.tap(lk[0], lk[1]); tk(4); ok(ev("LOOKIN.on()"), "the flashlight view opens"); T("start", 1, 200, 600)
        for i in range(12): T("move", 1, 200, 600 - 30 * i); tk()
        T("end", 1); pic("4_inside"); d = sh("#lkE button"); pg.touchscreen.tap(d[0], d[1]); tk(4); ok(not ev("LOOKIN.on()"), "Done closes it"); tk(10)
    act = ev("(()=>{const a=PLAY.ACTS.find(a=>a.can());return a?(typeof a.label==='function'?a.label():a.label):null})()"); ok(act == "Grind the root", f"the next job in your hands: {act}")
    if act == "Grind the root":
        ev("PLAY.ACTS.find(a=>a.can()).run()"); tk(40); ok(ev("__RG.G.on"), "grinder's in your hands"); tr0 = ev("Array.from(__RG.G.tr)")
        # thumb drags the wheel round, but jumps over 2 to 4 o'clock
        ev("""()=>{const G=__RG.G;let n=0,ph=G.ph,dir=1;G.touch=true;const bad=p=>{const h=((p/(Math.PI*2)*12)%12+12)%12;return h>2.4&&h<3.6};window.__gr=0;while(n++<5200){const k=((Math.floor(((ph/(Math.PI*2))%1+1)%1*96))%96+96)%96,w=Math.max(G.tr[k],G.cr[k],G.hu[k]);if(bad(ph)){G.touch=false;ph+=.04;G.ph=G.target=ph}else{G.touch=true;ph+=.05*(w>.07?.22:1.2);ph=Math.min(ph,G.ph+.25);G.target=ph}tick(.05,1,false);if(ph>Math.PI*2+.8)break}G.touch=false;window.__gr=n}"""); pic("5_grinding")
        k3 = ev("__RG.G.tr[24]"); k8 = ev("__RG.G.tr[64]"); ok(k3 > .5 and k8 < .1, f"slag's gone where the wheel went ({k8:.2f} at 8), still there where it didn't ({k3:.2f} at 3)")
        ev("__RG.finish()"); tk(30); rg = ev("PLAY.job.rootgrind"); ok(3 in rg["tracksLeft"], f"what's left: {rg['tracksLeft']}, {rg['line']}")
    ok(not errs, "no errors " + str(errs[:3])); b.close()
print("FAILED" if fails else "ALL GOOD", fails); sys.exit(1 if fails else 0)
