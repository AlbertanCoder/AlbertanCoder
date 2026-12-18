# The arc has to behave like a real one, from cause to effect (Shad 17 Dec). See arcStep in concepts/site/play/hood.js.
#   python tests/check_arc.py
# In play, on a normal drag at the top of the pipe:
#   volts sit where a 6010 runs (24 to 28), and most drops of metal bridge the gap (the crackle).
# Then the arc on its own, four seconds each, with one thing changed at a time:
#   long arc   -> more volts, more light, wider wander, and the drops mostly fly across without bridging
#   pushed in  -> fewer volts, less light reaching your eye, nearly every drop bridges
#   more amps  -> more light, in step with the amps
#   smoke and fire follow the rod's burn-off (the amps), and a long arc lets more of it out in the open
#   and every dip in the light has a drop bridging behind it. No dice.
import sys, pathlib, threading, functools, http.server, socketserver, time
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
srv = S(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
errs = []; play = None; T = {}
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist"])
    ctx = b.new_context(viewport={"width": 1920, "height": 1080}); cdn_cache.use(ctx); pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)[:300]))
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&shift=day&level=apprentice"); pg.wait_for_function("window.ready===true", timeout=300000); ev = pg.evaluate
    ev("window.NO_DEMO=1;window.NO_OWN_RODS=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('good');__HP.bot(1);0"); pg.locator("#uiTitle .uiB.main").click(); t0 = time.time()
    while time.time() - t0 < 300:
        j, arc, rt = ev("[tick(.05,3,false)&&WELDSIM.cur()||'film',WELD.arcOn()&&!(WELD.G.top>0),WELD.G.rodT]")
        if j == "root" and arc and rt > 1.5: break
    else: print("never got an arc on the root"); sys.exit(1)
    d0, s0 = ev("[HOOD.BD.n,HOOD.ARC.shorts]"); V = []; L = []
    for i in range(240):
        v, l, on = ev("tick(1/60,1,false)&&0||[HOOD.ARC.volts,HOOD.ARC.lit,WELD.arcOn()]")
        if on: V.append(v); L.append(l)
    d1, s1 = ev("[HOOD.BD.n,HOOD.ARC.shorts]"); play = {"volts": sum(V) / len(V), "vmin": min(V), "vmax": max(V), "drops": d1 - d0, "shorts": s1 - s0, "lit": sum(L) / len(L), "frames": len(V)}
    for name, a in (("normal", "0,0,1"), ("long arc", ".8,0,1"), ("pushed in", "0,1,1"), ("amps up 20%", "0,0,1.2"), ("amps down 20%", "0,0,.8")): T[name] = ev(f"HOOD.arcTest({a},4)")
    b.close()
bad = 0
def chk(ok, text):
    global bad; bad += not ok; print(("ok    " if ok else "FAIL  ") + text)
print(f"In play: {play['volts']:.1f} V (from {play['vmin']:.1f} to {play['vmax']:.1f}), {play['drops']/4:.1f} drops a second, {play['shorts']} of {play['drops']} bridged")
chk(24 <= play["volts"] <= 28, "a normal drag sits between 24 and 28 V")
chk(play["drops"] > 20 and play["shorts"] >= .55 * play["drops"], "on a normal drag most drops bridge the gap")  # the chance is about 7 in 10 a drop, so 44 drops land between 25 and 37: .7 was a coin toss
print(f"{'':14}{'volts':>7}{'light':>8}{'bridged':>10}{'wander mm':>11}{'spits':>7}")
for k, r in T.items(): print(f"{k:14}{r['volts']:7.1f}{r['lit']:8.2f}{r['shorts']:>6} /{r['drops']:>3}{r['wander']:11.2f}{r['spits']:7}")
n, lg, pu, up, dn = T["normal"], T["long arc"], T["pushed in"], T["amps up 20%"], T["amps down 20%"]
chk(lg["volts"] > n["volts"] + 3 and lg["lit"] > 1.25 * n["lit"], "a long arc: more volts and at least a quarter more light")
chk(lg["shorts"] < .4 * lg["drops"], "a long arc: most drops fly across without bridging")
chk(lg["wander"] > 2.5 * n["wander"], "a long arc: the arc's foot wanders much further")
chk(pu["volts"] < n["volts"] - 1 and pu["lit"] < .85 * n["lit"], "pushed in: fewer volts and less light reaching your eye")
chk(pu["shorts"] >= .9 * pu["drops"], "pushed in: nearly every drop bridges")
chk(1.12 < up["lit"] / n["lit"] < 1.28 and .72 < dn["lit"] / n["lit"] < .88, "light goes up and down in step with the amps")
chk(up["gas"] > 1.15 * n["gas"] and dn["gas"] < .87 * n["gas"] and lg["gas"] > 1.5 * n["gas"], "smoke and fire go up and down with the amps, and a long arc lets more out")
chk(all(r["dipsNoShort"] == 0 for r in T.values()) and n["dips"] > 0, "drops bridge the gap, and a frame the arc is out for nearly all of is dark")
print(f"On a normal drag the arc is out {100 * n['out']:.1f}% of the time (real, through the lens: 4 to 5%) and the light of a bright frame is {n['swing']:.1f} times a dim one")
chk(.025 <= n["out"] <= .08 and 3 <= n["swing"] <= 6, "the arc flickers as Shad picked it (18 Dec): out 2.5 to 8% of the time, the light swinging 3 to 6 times, which the dark glass and the screen squeeze to about 1.8 in the picture (real footage: 3 to 4; that much was too much)")
chk(not errs, "page errors: " + ("none" if not errs else "; ".join(errs[:2])))
print("PASS" if not bad else f"FAIL ({bad})"); sys.exit(1 if bad else 0)
