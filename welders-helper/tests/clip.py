# A short real-speed clip of the root pass at the top of the pipe, through the hood, for before and after (PLAN.md: "Moving things get a short clip of each").
#   python tests/clip.py <name> [--old=<commit>] [--secs=10] [--rodlen=0.09]
# --rodlen starts the clip once the rod has burned down to that many metres (the print on the rod only comes into view on a short rod).
# --show plays three things one after the other, a third of the clip each: a normal drag, a long arc, the machine a quarter hot (picture only).
# --clock=5.4 starts the clip that many hours round from 12. --hot=45 turns the machine up that many amps as the clip starts (and stops the helper turning it back).
# --pool=2.2 holds the pool model at that heat for the clip (1 is right), to show hanging and dripping metal without the rest of the game reacting.
# --set=<js> runs that line in the game just before filming, e.g. --set=HOOD.K.flick=1 to try a setting.
# --pass=hot|fill|cap films that pass instead of the root (the game starts at it, as tests/check_runrod.py does; the good bot welds it).
# --old plays the game's play/*.js files as they were at that commit, so the before clip comes from the same cameras as the after.
# Frames go to concepts/site/out/clips/<name>/ (not saved in git), the clip to reports/before_after/clips/<name>.mp4. No sound: the clip is pictures only.
import sys, pathlib, threading, functools, http.server, socketserver, time, subprocess
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
NAME = sys.argv[1]; OLD = next((a[6:] for a in sys.argv if a.startswith("--old=")), None); SECS = float(next((a[7:] for a in sys.argv if a.startswith("--secs=")), 10)); FPS = 30; RODLEN = float(next((a[9:] for a in sys.argv if a.startswith("--rodlen=")), 9)); CLOCK = float(next((a[8:] for a in sys.argv if a.startswith("--clock=")), .15)); HOT = float(next((a[6:] for a in sys.argv if a.startswith("--hot=")), 0)); PASS = next((a[7:] for a in sys.argv if a.startswith("--pass=")), "root")
FR = P / "concepts/site/out/clips" / NAME; FR.mkdir(parents=True, exist_ok=True); OUT = P / "reports/before_after/clips"; OUT.mkdir(parents=True, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
srv = S(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
def old(route):
    f = route.request.url.split("/site/play/")[1].split("?")[0]; r = subprocess.run(["git", "show", f"{OLD}:./concepts/site/play/{f}"], cwd=str(P), capture_output=True)
    route.fulfill(status=200, content_type="application/javascript", body=r.stdout) if r.returncode == 0 else route.continue_()
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist"]); ctx = b.new_context(viewport={"width": 1920, "height": 1080}); cdn_cache.use(ctx); pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)[:300])); pg.on("console", lambda m_: m_.type == "error" and errs.append("console: " + m_.text[:300]))
    if OLD: pg.route("**/site/play/*.js*", old)
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&shift=day&level=apprentice" + ("" if PASS == "root" else f"&mode=weld&at={PASS}")); pg.wait_for_function("window.ready===true", timeout=300000); ev = pg.evaluate
    ev("window.NO_DEMO=1;window.NO_OWN_RODS=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('good');__HP.bot(1);" + (f"__FC.bot('{PASS}',1);" if PASS in ("fill", "cap") else "") + "0"); pg.locator("#uiTitle .uiB.main").click(); t0 = time.time()
    while time.time() - t0 < 560:
        j, arc, c, rt = ev("[tick(.05,3,false)&&WELDSIM.cur()||'film',WELD.arcOn()&&!(WELD.G.top>0),Math.abs(WELD.phAt(WELD.G.side||1,WELD.G.u))*6/Math.PI,WELD.G.rodT]")
        if j == PASS and arc and rt > 1.2 and c > CLOCK and ev("WELD.G.rodLen") < RODLEN: break
    POOL = next((a[7:] for a in sys.argv if a.startswith("--pool=")), None)
    if POOL: ev(f"window.PUDDLE&&(PUDDLE.P.force={{k:{POOL}}});0")
    if HOT: ev(f"AMPS.A.bot=0;AMPS.amps=AMPS.amps+{HOT};0")
    SET = next((a[6:] for a in sys.argv if a.startswith("--set=")), None)
    if SET: ev(SET + ";0")
    ev("tick(1/60,20,true)&&0"); n = int(SECS * FPS)
    SHOW = "--show" in sys.argv
    for i in range(n):
        if SHOW and i in (n // 3, 2 * n // 3): ev("HOOD.ARC.show=.8;0" if i == n // 3 else "HOOD.ARC.show=0;HOOD.ARC.force=1.25;0")
        ev(f"tick({1/FPS},1,true)&&0"); pg.screenshot(path=str(FR / f"f{i:04d}.jpg"), type="jpeg", quality=92)
    PROBE = next((a[8:] for a in sys.argv if a.startswith("--probe=")), None)
    if PROBE: print("probe:", ev(PROBE))
    b.close()
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(FR / "f%04d.jpg"), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", str(OUT / f"{NAME}.mp4")], check=True)
print(f"{n} frames, {SECS:g} s -> reports/before_after/clips/{NAME}.mp4   page errors: {errs[:2] if errs else 'none'}")
