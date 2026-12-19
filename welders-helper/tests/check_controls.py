# The PC's angle controls (play/rodpad.js, PLAN answer 54): the mouse wheel and W and S set the rod angle while you strike or weld; A pushes in, D pulls a long arc.
# A notch is 2 degrees, toward you lays it down; a trackpad's small scrolls add up and can't race; the machine's dial keeps the wheel when it's open;
# on Apprentice the first notch takes the angle from Griff; walking around, the wheel does nothing. Also Settings > Lens shade (answer 32), and nodding your own hood down (play/nod.js). Run: python tests/check_controls.py
import sys, pathlib, threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
class Srv(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = Srv(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
fails = []
def ok(c, t): print(("PASS " if c else "FAIL ") + t, flush=True); c or fails.append(t)
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"]); ctx = b.new_context(viewport={"width": 1280, "height": 800}); cdn_cache.use(ctx)
    g = ctx.new_page(); errs = []; g.on("pageerror", lambda e: errs.append(str(e)[:200]))
    g.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&at=root&shift=day&role=welder&level=apprentice"); g.wait_for_function("window.ready===true", timeout=300000)
    g.locator("#uiTitle .uiB", has_text="Settings").click(); sh = g.locator(".uiRow", has_text="Lens shade")
    ok(sh.count() == 1 and g.evaluate("PLAY.shade()") == 10, "Settings has the lens shade, 10 to start")
    sh.locator("button", has_text="12").click(); g.wait_for_timeout(200)
    ok(g.evaluate("PLAY.shade()") == 12 and g.evaluate("JSON.parse(localStorage.getItem('wh-settings')).shade") == 12 and "on" in (sh.locator("button", has_text="12").get_attribute("class") or ""), "picking shade 12 sticks and is kept on the device")
    sh.locator("button", has_text="10").click(); g.locator(".uiB", has_text="Back").last.click(); g.wait_for_timeout(300)
    g.locator("#uiTitle .uiB.main").click(); g.evaluate("tick(.05,10,false)&&0"); g.mouse.move(640, 400)
    ang = lambda: g.evaluate("RODPAD.ang"); a0 = ang(); g.mouse.wheel(0, 100); g.evaluate("tick(.05,2,false)&&0")
    ok(abs(ang() - a0) < .01, "walking around, the wheel leaves the rod alone")
    g.evaluate("window.NO_DEMO=1;__W.enter()"); n = 0
    while g.evaluate("WELD.G.ph") != "strike" and n < 200: g.evaluate("tick(.05,4,false)&&0"); n += 1
    ok(g.evaluate("getComputedStyle(document.getElementById('rdP')).display") == "block" and not g.evaluate("RODPAD.yours()"), "at the strike: the pad shows, Griff has the angle (Apprentice)")
    ok(all(k in g.locator("#rdP").inner_text() for k in ("· W", "· S", "· A", "· D")), "on a PC the pad shows the keys: " + g.locator("#rdP").inner_text().replace("\n", " "))
    a0 = ang(); g.mouse.wheel(0, 100); g.evaluate("tick(.05,1,false)&&0"); a1 = ang()
    ok(abs(a1 - a0 - 2) < .01 and g.evaluate("RODPAD.yours()"), f"one notch toward you lays it down 2 degrees ({a0:.1f} to {a1:.1f}) and takes it from Griff")
    for _ in range(5): g.mouse.wheel(0, -100)
    g.evaluate("tick(.05,1,false)&&0"); a2 = ang(); ok(abs(a2 - (a1 - 10)) < .01, f"five notches away stand it up 10 ({a1:.1f} to {a2:.1f})")
    for _ in range(30): g.mouse.wheel(0, 10)
    g.evaluate("tick(.05,1,false)&&0"); a3 = ang(); ok(abs(a3 - (a2 + 6)) < .01, f"a trackpad's 30 small scrolls add up to 3 notches, 6 degrees ({a2:.1f} to {a3:.1f})")
    g.mouse.wheel(0, 3000); g.evaluate("tick(.05,1,false)&&0"); a4 = ang(); ok(abs(a4 - (a3 + 6)) < .01, f"one wild swipe is held to 3 notches ({a3:.1f} to {a4:.1f})")
    g.keyboard.press("w"); g.evaluate("tick(.05,1,false)&&0"); a5 = ang(); ok(abs(a5 - (a4 - 2)) < .01, f"a tap of W stands it up 2 ({a4:.1f} to {a5:.1f})")
    g.keyboard.down("s"); g.evaluate("tick(.05,20,false)&&0"); g.keyboard.up("s"); g.evaluate("tick(.05,4,false)&&0"); a6 = ang()
    ok(abs(a6 - (a5 + 2 + 18 * .7)) < 1.2, f"holding S a second lays it down about 15 ({a5:.1f} to {a6:.1f}), and it stops when you let go")
    push = lambda: g.evaluate("RODPAD.push"); g.keyboard.down("a"); g.evaluate("tick(.05,6,false)&&0"); p1 = push(); g.keyboard.up("a"); g.evaluate("tick(.05,10,false)&&0"); p2 = push()
    ok(p1 > .9 and abs(p2) < .03, f"holding A pushes in ({p1:.2f}), let go and it eases back ({p2:.2f})")
    g.keyboard.down("d"); g.evaluate("tick(.05,6,false)&&0"); p3 = push(); g.keyboard.up("d"); g.evaluate("tick(.05,10,false)&&0")
    ok(p3 < -.9 and abs(push()) < .03 and abs(ang() - a6) < .01, f"holding D pulls a long arc ({p3:.2f}), and neither moves the angle")
    g.evaluate("AMPS.A.on=true"); g.mouse.wheel(0, 100); g.evaluate("tick(.05,1,false)&&0"); a7 = ang(); g.evaluate("AMPS.A.on=false")
    ok(abs(a7 - a6) < .01, "with the machine's dial open the wheel turns the amps, not the rod")
    g.evaluate("RODPAD.set(70,0)"); ok(ang() <= 55, "the angle stays in the pad's range")
    # striking (PLAN, Striking): with a mouse the tip's right at the pointer; touch and sit still and it sticks, scratch it and it lights
    g.evaluate("RODPAD.set(14,0)"); ok(g.evaluate("RUNROD.GAP") == 0, "with a mouse there's no thumb gap: the rod tip is at the pointer")
    c = g.evaluate("RUNROD.card()") or ""; ok("scratch" in c and "humb" not in c, f"with a mouse the words say press and scratch, not thumb ({c})")
    say = lambda: g.locator("#say").inner_text(); t = g.evaluate("(()=>{const p=RUNROD.thumbAt(WELD.G.u);return[p.x,p.y]})()"); g.mouse.move(*t); g.mouse.down(); g.evaluate("tick(.05,12,false)&&0")
    ok(not g.evaluate("WELD.arcOn()") and "SCRATCH" in say().upper(), "touched down and still: no arc yet, and Griff says " + say())
    g.evaluate("tick(.05,20,false)&&0"); ok(g.evaluate("!!RUNROD.RR.sst") and g.evaluate("RUNROD.RR.sticks") == 1 and not g.evaluate("WELD.arcOn()"), "sat still too long (Apprentice 1.4 s): it sticks, " + say())
    for i in range(6): g.mouse.move(t[0] + (34 if i % 2 == 0 else -34), t[1]); g.evaluate("tick(.05,2,false)&&0")
    ok(not g.evaluate("!!RUNROD.RR.sst") and not g.evaluate("WELD.arcOn()"), "wiggled side to side it snaps free: " + say())
    g.mouse.move(*t); g.evaluate("tick(.05,5,false)&&0"); g.mouse.move(t[0], t[1] + 20); g.evaluate("tick(.05,2,false)&&0")
    ok(g.evaluate("WELD.arcOn()"), "then a quick scratch lights it"); g.mouse.up(); g.evaluate("tick(.05,4,false)&&0")
    # an arc strike: struck off the groove, it leaves a mark on the pipe and the inspector finds it (Griff says so on Apprentice)
    ok(not g.evaluate("(WELD.G.strikes||[]).length"), "a strike on the joint leaves no mark"); g.evaluate("tick(.05,50,false)&&0")
    t2 = g.evaluate("(()=>{const G=WELD.G,p=RUNROD.thumbAt(G.u),L=RUNROD.RR.line;let b=L[0],bd=1e9;for(const q of L){const d=Math.hypot(q.x-p.x,q.y-p.y);if(d<bd){bd=d;b=q}}const al=Math.hypot(b.ax,b.ay)||1;return[p.x+b.ax/al*6.5*RUNROD.PXMM,p.y+b.ay/al*6.5*RUNROD.PXMM]})()")
    g.mouse.move(*t2); g.mouse.down(); g.evaluate("tick(.05,5,false)&&0"); g.mouse.move(t2[0], t2[1] + 20); g.evaluate("tick(.05,3,false)&&0"); st = g.evaluate("JSON.stringify((WELD.G.strikes||[]).map(x=>[x.clock,Math.round(x.off*1e4)/10]))")
    ok(g.evaluate("WELD.arcOn()") and g.evaluate("(WELD.G.strikes||[]).length") == 1 and g.evaluate("scene.children.filter(o=>o.name==='arcStrike').length") == 1, "struck 6.5 mm off the joint: an arc strike, marked on the pipe (clock, mm off) " + st)
    ok("ARC STRIKE" in say().upper(), "and Griff says so: " + say()); g.mouse.up(); g.evaluate("tick(.05,4,false)&&0")
    ok(not errs, f"no errors {errs}")
    # your own hood (play/nod.js): nod it down yourself before the strike; strike with it up and you flash yourself
    g = ctx.new_page(); g.on("pageerror", lambda e: errs.append(str(e)[:200]))
    g.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&at=root&shift=day&role=welder&level=apprentice&nod=1"); g.wait_for_function("window.ready===true", timeout=300000)
    g.locator("#uiTitle .uiB.main").click(); g.evaluate("tick(.05,10,false)&&0"); g.evaluate("window.NO_DEMO=1;__W.bot(1);RUNROD.bot('off');NOD.force=true;__W.enter()"); n = 0
    while g.evaluate("WELD.G.ph") != "strike" and n < 200: g.evaluate("tick(.05,4,false)&&0"); n += 1
    g.evaluate("tick(.05,4,false)&&0"); hood = lambda: g.evaluate("__W.hood()"); bt = g.locator("#ndB")
    ok(g.evaluate("NOD.own()") and hood() < .05 and bt.is_visible() and "NOD" in bt.inner_text(), f"at the strike your hood's up and the button says {bt.inner_text()!r}")
    g.keyboard.press("Space"); g.evaluate("tick(.05,6,false)&&0"); ok(g.evaluate("NOD.down") and hood() > .85 and not g.evaluate("WELD.arcOn()"), f"Space nods it down before the arc ({hood():.2f})")
    g.keyboard.press("Space"); g.evaluate("tick(.05,10,false)&&0"); ok(not g.evaluate("NOD.down") and hood() < .05, f"Space again lifts it ({hood():.2f})")
    g.keyboard.press("Space"); g.evaluate("tick(.05,6,false)&&0"); g.evaluate("RUNROD.bot('good')"); n = 0
    while not g.evaluate("WELD.arcOn()") and n < 120: g.evaluate("tick(.05,1,false)&&0"); n += 1
    g.evaluate("tick(.05,4,false)&&0"); ok(g.evaluate("WELD.arcOn()") and g.evaluate("NOD.flashes") == 0 and hood() > .85 and not bt.is_visible(), f"nodded first: the arc lights with no flash, hood down ({hood():.2f}), no button while welding")
    g.evaluate("tick(.05,20,false)&&0"); g.evaluate("RUNROD.bot('off');RUNROD.RR.down=false;RUNROD.RR.pid=null"); g.evaluate("tick(.05,10,false)&&0")
    ok(g.evaluate("WELD.G.ph") == "lift" and hood() > .85, f"thumb off: the arc's out and your hood stays down for the restrike ({g.evaluate('WELD.G.ph')}, {hood():.2f})")
    g.keyboard.press("Space"); g.evaluate("tick(.05,10,false)&&0"); ok(hood() < .05, "Space lifts it to have a look at the crater")
    g.evaluate("RUNROD.bot('good')"); n = 0
    while not g.evaluate("WELD.arcOn()") and n < 120: g.evaluate("tick(.02,1,false)&&0"); n += 1
    g.evaluate("tick(.02,3,false)&&0"); fo = float(g.evaluate("getComputedStyle(document.getElementById('ndF')).opacity"))
    ok(g.evaluate("NOD.flashes") == 1 and fo > .5, f"struck with the hood up: a white flash ({fo:.2f})")
    ok("GRIFF" in g.locator("#say").inner_text().upper(), "Griff lets you know: " + g.locator("#say").inner_text())
    g.evaluate("tick(.05,12,false)&&0"); so = float(g.evaluate("getComputedStyle(document.getElementById('ndS')).opacity"))
    ok(g.evaluate("NOD.down") and hood() > .85 and so > .3, f"a moment later the hood's down by reflex ({hood():.2f}) and you're seeing spots ({so:.2f})")
    g.evaluate("tick(.05,100,false)&&0"); ok(g.evaluate("getComputedStyle(document.getElementById('ndS')).display") == "none" and g.evaluate("getComputedStyle(document.getElementById('ndF')).display") == "none", "the spots are gone after about five seconds")
    # leaning in and back (answer 31): E and Q held; the picture grows about the rod tip
    lb = g.locator("#lnB"); ok(g.evaluate("HOOD.on()") and lb.is_visible() and "E" in lb.inner_text() and "Q" in lb.inner_text(), "under the hood the lean keys show: " + lb.inner_text().replace("\n", " "))
    z0 = g.evaluate("LEAN.z"); g.keyboard.down("e"); g.evaluate("tick(.05,10,false)&&0"); g.keyboard.up("e"); g.evaluate("tick(.05,10,false)&&0"); z1 = g.evaluate("LEAN.z")
    ok(1.4 < z1 / z0 < 1.65, f"holding E half a second leans in, the picture about half again bigger ({z0:.2f} to {z1:.2f})")
    g.keyboard.down("q"); g.evaluate("tick(.05,40,false)&&0"); g.keyboard.up("q"); g.evaluate("tick(.05,10,false)&&0"); z2 = g.evaluate("LEAN.z")
    ok(abs(z2 - .72) < .02, f"holding Q leans back as far as it goes ({z2:.2f})")
    g.evaluate("LEAN.t=1"); g.evaluate("tick(.05,10,false)&&0")
    ok(not errs, f"no errors {errs}"); b.close()
print("FAILED" if fails else "ALL PASS", fails); sys.exit(bool(fails))
