"""The menus and on-screen display, the way a player meets them, at a phone size held sideways or upright:
title -> Play -> the game screen -> pause, settings, how to play -> walk to the end -> buffing -> signalling the joint in.
At each stop every visible on-screen element is checked: inside the screen, and not on top of another one.
Usage (from welders-helper/): python -I tests/check_play_ui.py [--size=844x390 | --size=390x844]  -> pictures in concepts/site/out/ui_<size>_*.png"""
import sys, time, pathlib, threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf-8")
root = pathlib.Path(__file__).resolve().parent.parent / "concepts"; out = root / "site" / "out"; out.mkdir(exist_ok=True)
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--")); W, H = map(int, opt.get("size", "844x390").split("x"))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(root))); srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start()
fails = []; errs = []
def ok(c, msg): print(("ok  " if c else "FAIL"), msg, flush=True); c or fails.append(msg)
HUD = ["uiPauseB", "uiJob", "camb", "act", "tdone", "tback", "say", "sigpad", "lpanel", "uiGhost", "uiBanner"]
def layout(pg, where):
    boxes = pg.evaluate("""ids=>ids.map(id=>{const e=document.getElementById(id);if(!e)return null;const cs=getComputedStyle(e);
      if(cs.display==='none'||cs.visibility==='hidden'||+cs.opacity<.05)return null;const r=e.getBoundingClientRect();if(r.width<2||r.height<2)return null;
      return{id,x:r.x,y:r.y,w:r.width,h:r.height}}).filter(Boolean)""", HUD)
    bad = []
    for b in boxes:
        if b["x"] < -1 or b["y"] < -1 or b["x"] + b["w"] > W + 1 or b["y"] + b["h"] > H + 1: bad.append(f"{b['id']} goes off the screen")
    for i, a in enumerate(boxes):
        for b in boxes[i + 1:]:
            if "uiGhost" in (a["id"], b["id"]): continue  # the faint walk circle sits under things on purpose
            ix = min(a["x"] + a["w"], b["x"] + b["w"]) - max(a["x"], b["x"]); iy = min(a["y"] + a["h"], b["y"] + b["h"]) - max(a["y"], b["y"])
            if ix > 2 and iy > 2: bad.append(f"{a['id']} overlaps {b['id']}")
    ok(not bad, f"{where}: {len(boxes)} on-screen pieces, nothing off-screen or overlapping" + ("" if not bad else " -> " + "; ".join(bad)))
tag = f"{W}x{H}"
shot = lambda pg, n: pg.screenshot(path=str(out / f"ui_{tag}_{n}.png"))
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        ctx = b.new_context(viewport={"width": W, "height": H}, has_touch=True, is_mobile=True); pg = ctx.new_page()
        pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text[:200]))
        pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?at=buff"); pg.wait_for_function("window.ready===true", timeout=300000); time.sleep(2)
        ok(pg.evaluate("getComputedStyle(document.getElementById('uiTitle')).display") == "flex", "the title screen comes up first")
        ok(pg.evaluate("window.GFX") == "low", f"a phone gets the light graphics (got {pg.evaluate('window.GFX')})")
        shot(pg, "1_title")
        pg.locator("#uiTitle .uiB.main").tap(); time.sleep(3)
        ok(not pg.evaluate("PLAY.paused") and pg.evaluate("UI.screen") is None, "Play starts the game"); shot(pg, "2_hud"); layout(pg, "walking about")
        pg.locator("#uiPauseB").tap(); time.sleep(.6); ok(pg.evaluate("PLAY.paused"), "the pause button pauses"); shot(pg, "3_pause")
        pg.locator("#uiPause .uiB", has_text="Settings").tap(); time.sleep(.4); shot(pg, "4_settings")
        pg.locator("#uiPause .uiB", has_text="Back").tap(); time.sleep(.4)
        ok(pg.evaluate("UI.screen") == "pause", "Back from Settings goes back to the pause menu (not a stray press of what's under your finger)")
        pg.locator("#uiPause .uiB", has_text="How to play").tap(); time.sleep(.4); shot(pg, "5_howto")
        pg.locator("#uiPause .uiB", has_text="Back").tap(); time.sleep(.3); pg.locator("#uiPause .uiB", has_text="Resume").tap(); time.sleep(.5)
        ok(not pg.evaluate("PLAY.paused"), "Resume carries on")
        # at the open end: the job button, then buffing
        pg.evaluate("__P.put(.85,-.6,Math.PI)"); time.sleep(1.5); ok(pg.evaluate("__P.cur()") == "Buff the bevel", "at the open end the job button offers to buff")
        layout(pg, "at the open end"); shot(pg, "6_atend")
        bx = pg.evaluate("(()=>{const r=document.getElementById('act').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]})()"); pg.touchscreen.tap(*bx); time.sleep(2.5)
        ok(pg.evaluate("!!PLAY.tool"), "tapping it puts the grinder in your hands"); layout(pg, "buffing"); shot(pg, "7_buffing")
        pg.evaluate("__B.fill(.95);0"); time.sleep(.8); layout(pg, "buffing, nearly done (Done showing)"); shot(pg, "8_buff_done")
        ok(pg.evaluate("getComputedStyle(document.getElementById('tdone')).display") == "block", "Done shows once it's 90% bright")
        pg.evaluate("__B.fill(1.1);__B.finish()"); time.sleep(3.5); layout(pg, "after buffing (banner)"); shot(pg, "9_banner")
        # signalling the joint in
        pg.evaluate("PLAY.job.land=PLAY.job.land||{skipped:true,thin:[],thick:[],burrs:0,line:''};PLAY.job.hang=PLAY.job.hang||{skipped:true,line:''}")  # the land and clamp jobs have their own tests
        time.sleep(1); ok(pg.evaluate("__P.cur()") == "Signal the joint in", f"then the job button offers to signal the joint in (got {pg.evaluate('__P.cur()')})")
        bx = pg.evaluate("(()=>{const r=document.getElementById('act').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]})()"); pg.touchscreen.tap(*bx); time.sleep(2.5)
        try: pg.wait_for_function("getComputedStyle(document.getElementById('sigpad')).display==='grid'", timeout=120000, polling=500)
        except Exception: pass
        ok(pg.evaluate("getComputedStyle(document.getElementById('sigpad')).display") == "grid", "the signal pad comes up"); layout(pg, "signalling"); shot(pg, "10_signal")
        # hold the swing arrow that points toward the pipe, by touch, and watch the operator answer
        x0 = pg.evaluate("__L.G.ex"); side = pg.evaluate("__L.worldSide('right')==='right'?'right':'left'")  # screen arrow that moves the joint +x
        r = pg.evaluate(f"(()=>{{const e=document.querySelector('#sigpad [data-s={side}]').getBoundingClientRect();return[e.x+e.width/2,e.y+e.height/2]}})()")
        cdp = ctx.new_cdp_session(pg)
        cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": r[0], "y": r[1], "id": 7}]})
        # this PC draws in software at a frame or two a second, so game time crawls: wait on the game, not the wall clock
        pg.wait_for_function("__L.G.op&&__L.L.x>-.85", timeout=180000, polling=500)
        chip = pg.evaluate("document.querySelector('#lpanel .op').textContent"); shot(pg, "11_swinging")
        cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []}); time.sleep(.3)
        x1 = pg.evaluate("__L.G.ex")
        ok(x1 > x0 + .05, f"holding the swing arrow swings the joint toward the line ({x0:.2f} -> {x1:.2f})")
        ok("SWINGING" in chip, f"the operator chip shows him answering ({chip})")
        ok("cm" in pg.evaluate("document.querySelector('#lpanel .d').textContent"), "the panel says how far to go: " + pg.evaluate("document.querySelector('#lpanel .d').textContent"))
        ok(not errs, "no console errors" + ("" if not errs else ": " + " | ".join(errs[:3])))
        b.close()
finally:
    srv.shutdown()
print("FAIL" if fails else "PASS"); sys.exit(1 if fails else 0)
