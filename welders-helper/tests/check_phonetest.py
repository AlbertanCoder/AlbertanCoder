# The phone test page (concepts/site/phonetest): a pretend speech service and pretend thumbs. Pictures: concepts/site/out/phonetest/
import sys, pathlib, threading, functools, http.server, socketserver, time
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; OUT = P / "concepts/site/out/phonetest"; OUT.mkdir(parents=True, exist_ok=True); fails = []
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts/site"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
def ok(c, t): print(("PASS " if c else "FAIL ") + t, flush=True); c or fails.append(t)
LABELS = ["_background_noise_", "_unknown_", "down", "eight", "five", "four", "go", "left", "nine", "no", "one", "right", "seven", "six", "stop", "three", "two", "up", "yes", "zero"]
FAKE = """window.speechCommands={create(){return{ensureModelLoaded:async()=>{},wordLabels:()=>%s,isListening:()=>!!window.__cb,stopListening:async()=>{window.__cb=null},
 listen:async(cb,o)=>{if(window.__deny){const e=new Error('Permission denied');e.name='NotAllowedError';throw e}window.__cb=cb;window.__opts=o}}}};
window.__say=(w,p)=>{const L=%s,f=(x,q)=>{const sc=new Float32Array(L.length);sc[L.indexOf(x)]=q;__cb({scores:sc})};for(let i=0;i<5;i++)f(w,p||.95);f('_background_noise_',.99);f('_background_noise_',.99)};""" % (LABELS, LABELS)  # a word: a short run of frames, then quiet
with sync_playwright() as p:
    b = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required", "--mute-audio"])
    def page(js=""):
        c = b.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True); g = c.new_page(); g.errs = []; g.on("pageerror", lambda e: g.errs.append(str(e))); g.add_init_script(FAKE + ";" + js); g.goto(f"http://127.0.0.1:{srv.server_address[1]}/phonetest/index.html"); return c, g
    # ---------- steering: a pretend phone turned like a wheel, leaning back 20 degrees, 60 readings a second
    SIM = """window.__ang=0;window.__sgn=1;window.__lean=20;setTimeout(function go(){if(window.__off)return;const th=(typeof __ang==='function'?__ang():__ang)*Math.PI/180,l=__lean*Math.PI/180,g=9.81,n=()=>(Math.random()-.5)*.03;
     dispatchEvent(new DeviceMotionEvent('devicemotion',{accelerationIncludingGravity:{x:__sgn*(-g*Math.sin(th)*Math.cos(l))+n(),y:__sgn*g*Math.cos(th)*Math.cos(l)+n(),z:__sgn*g*Math.sin(l)}}));
     const sx=Math.sin(th)*Math.cos(l),sy=Math.cos(th)*Math.cos(l),sz=Math.sin(l);dispatchEvent(new DeviceOrientationEvent('deviceorientation',{alpha:0,beta:Math.atan2(sy,Math.hypot(sx,sz))*180/Math.PI,gamma:Math.atan2(sx,sz)*180/Math.PI}));setTimeout(go,16)},300);"""
    IOS = "DeviceMotionEvent.requestPermission=async()=>window.__perm||'granted';DeviceOrientationEvent.requestPermission=async()=>window.__perm||'granted';"
    def steer(js, sgn, tag):
        c, g = page(SIM + js + f";window.__sgn={sgn}"); g.tap("#tgo"); g.wait_for_function("document.getElementById('tt').textContent==='Turn it clockwise'", timeout=9000)
        g.evaluate("(()=>{const t0=performance.now();__ang=()=>{const t=(performance.now()-t0)/1000;return t<1.5?30*t/1.5:t<2?30:t<3.5?30*(3.5-t)/1.5:0}})()"); g.wait_for_function("document.getElementById('tt').textContent==='Now anticlockwise'", timeout=9000)
        g.evaluate("(()=>{const t0=performance.now();__ang=()=>{const t=(performance.now()-t0)/1000;return -(t<1.5?25*t/1.5:t<2?25:t<3.5?25*(3.5-t)/1.5:0)}})()"); g.wait_for_function("document.getElementById('tt').textContent.startsWith('Keep the rod')", timeout=9000)
        g.evaluate("__ang=()=>tgt((performance.now()-T.t0)/1000-.2)"); time.sleep(6); g.screenshot(path=str(OUT / f"steer_{tag}.png"), full_page=False)
        g.wait_for_selector("#t2", state="visible", timeout=15000); r = g.input_value("#out"); print(r.split("STEERING")[1].split("VOICE")[0] if "STEERING" in r else r)
        num = lambda k: float(r.split(k)[1].split("°")[0].split(" s")[0].strip())
        ok("\nWorks" in r and abs(num("clockwise ") - 30) < 2 and abs(num("anticlockwise ") - 25) < 2 and num("off by ") < 3 and .1 <= num("behind by ") <= .3 and abs(num("Leans back from upright: ") - 20) < 2 and num("agree within: ") < 1 and not g.errs,
           f"steering ({tag}): turns of 30 and 25 degrees read right, the line followed 0.2 s behind, the lean and the second reading right {g.errs}")
        return c, g, r
    c, g, r = steer("", 1, "android"); ok("Motion allowed: not asked" in r, "steering: Android asks nothing"); c.close()
    c, g, r = steer(IOS, -1, "iphone"); ok("Motion allowed: yes" in r, "steering: iPhone asks once, in the tap, and its upside-down gravity reads the same"); c.close()
    c, g = page(SIM + IOS + "window.__perm='denied'"); g.tap("#tgo"); g.wait_for_selector("#terr", state="visible"); ok("not allowed" in g.locator("#terr").text_content() and "Motion allowed: no" in g.input_value("#out"), "steering: motion refused says so in plain words"); c.close()
    c, g = page(); g.tap("#tgo"); g.wait_for_selector("#terr", state="visible", timeout=6000); ok("no motion readings" in g.locator("#terr").text_content(), "steering: a phone with no motion readings says the pad stays"); c.close()
    c, g = page(); g.screenshot(path=str(OUT / "start.png"), full_page=True)
    g.tap("#arc"); g.wait_for_selector("#mic", state="visible"); g.tap("#mic"); g.wait_for_selector("#loud button", state="visible")
    o = g.evaluate("__opts"); ok(o["audioTrackConstraints"]["echoCancellation"] is True and o["invokeCallbackOnNoiseAndUnknown"] is True, "voice: the listener asks for echo cancelling, so the arc from the speaker is taken out")
    g.tap("#loud button:nth-child(2)"); g.wait_for_selector("#vq", state="visible"); time.sleep(1.3); g.evaluate("__say('go')"); time.sleep(.3); g.evaluate("__say('up',.9)")  # 'go' isn't ours; 'up' while quiet is a false alarm
    for n, words in enumerate((["down"], ["down", "down"], ["up", "up", "up"], ["up", "five"], ["down", "two"], ["down", "five", "down", "five"], ["up", "up", "up", "up", "up"], None)):
        g.wait_for_function(f"!document.getElementById('v3').hidden&&document.getElementById('vn').textContent.startsWith('{n+1} ')", timeout=14000)
        if words is None: g.screenshot(path=str(OUT / "voice.png"), full_page=True); g.tap("#skip"); break
        for w in words: g.evaluate("w=>__say(w)", w); time.sleep(.35)  # a breath between words: still one call
    g.wait_for_selector("#v4", state="visible"); r = g.input_value("#out"); ok("Right: 7 of 8" in r and "A bit quieter" in r and "Heard while quiet: up 90%" in r, "voice: 7 calls right, the skipped one counted wrong, the false word while quiet counted")
    cdp = c.new_cdp_session(g)
    def T(t, x=0, y=0, rad=0): cdp.send("Input.dispatchTouchEvent", {"type": t, "touchPoints": [] if t == "touchEnd" else [{"x": x, "y": y, "radiusX": rad, "radiusY": rad, "id": 1}]})
    def press(g_, rads, secs=.5):
        bx = g.locator("#pad").bounding_box(); x, y = bx["x"] + bx["width"] / 2, bx["y"] + bx["height"] * .7; T("touchStart", x, y, rads[0]); time.sleep(.12); T("touchMove", x + 1, y, rads[1]); time.sleep(secs); T("touchEnd")
    def drags(rad):
        for _ in range(3):
            bx = g.locator("#pad").bounding_box(); x = bx["x"] + bx["width"] / 2
            T("touchStart", x, bx["y"] + 40, rad)
            for i in range(20): T("touchMove", x, bx["y"] + 40 + i * (bx["height"] - 80) / 19, rad + (i % 3)); time.sleep(.09)
            T("touchEnd"); time.sleep(.05)
    g.locator("#pgo").scroll_into_view_if_needed(); g.tap("#pgo"); T_quick = g.locator("#ps").text_content(); press(g, (15, 15), .02); ok("longer" in g.locator("#ps").text_content(), "pressure: too quick a tap is asked for again")
    for i in range(10): press(g, (12, 16 + i % 3), .4)
    g.screenshot(path=str(OUT / "press.png"))
    for i in range(10): press(g, (14, 25 + i % 4), .4)
    drags(17); g.wait_for_selector("#p2", state="visible"); r = g.input_value("#out"); ok("Works: it told light from hard 20 of 20" in r, "pressure: a phone that feels it passes"); g.screenshot(path=str(OUT / "done.png"), full_page=True); print(r)
    c.grant_permissions(["clipboard-read", "clipboard-write"]); g.tap("#copy"); g.wait_for_function("document.getElementById('copy').textContent.startsWith('Copied')", timeout=4000); ok(g.evaluate("navigator.clipboard.readText()").replace("\r", "") == r, "the copy button copies the whole result")
    g.tap("#pagain")
    for i in range(20): press(g, (20, 20), .36)
    drags(18); g.wait_for_selector("#p2", state="visible"); ok("Works" not in g.input_value("#out"), "pressure: a phone that always says the same doesn't: " + g.locator("#psum").text_content()); ok(not g.errs, f"no errors {g.errs}"); c.close()
    c, g = page("window.__deny=1"); g.tap("#arc"); g.wait_for_selector("#mic", state="visible"); g.tap("#mic"); g.wait_for_selector("#verr", state="visible"); ok("not allowed" in g.locator("#verr").text_content() and not g.errs, "mic refused: it says so in plain words"); ok(g.locator("#mic").is_enabled(), "and you can try again"); c.close(); b.close()
print("FAILED" if fails else "ALL PASS", fails); sys.exit(bool(fails))
