# The cutaway on 8-inch (play/cutaway.js): turns on and off by touch while you weld, opens by itself after each pass, drags round by touch, and shows what
# the weld record and the film show. --ok=good|fast|short|wander|long (long: held off it with the second thumb on the root). --jm: Journeyman, no words.
import sys, pathlib, threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
opt = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--")); HOW = opt.get("ok") or "good"; JM = "jm" in opt; fails = []
OUT = P / "concepts/site/out/cutaway"; OUT.mkdir(parents=True, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); srv.daemon_threads = True; threading.Thread(target=srv.serve_forever, daemon=True).start()
def ok(c, t): print(("PASS " if c else "FAIL ") + t); c or fails.append(t)
WANT = {"good": {}, "fast": {"root": "Didn't burn through", "hot": "just sitting on top", "fill": "The fill is low", "cap": "The cap is low"}, "short": {"fill": "The fill never tied into either side", "cap": "Undercut on both sides"},
        "wander": {"root": "The root never tied into the left", "hot": "The hot pass never tied into the left", "fill": "The fill never tied into the left", "cap": "Undercut on the left"}, "long": {n: f"Gas pockets in the {w}" for n, w in (("root", "root"), ("hot", "hot pass"), ("fill", "fill"), ("cap", "cap"))}}[HOW]
# the lesson has to give the right reason (play/lessons.js)
WHY = {"good": {}, "fast": dict.fromkeys(("root", "hot", "fill", "cap"), "Too fast"), "short": {"fill": "reach the wall", "cap": "past the edge"}, "wander": {"root": "one side of the gap", "hot": "favoured one side", "fill": "reach the wall", "cap": "past the edge"},
       "long": dict.fromkeys(("root", "hot", "fill", "cap"), "ong arc")}[HOW]
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist"])
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=1.5, has_touch=True, is_mobile=True); cdn_cache.use(ctx); pg = ctx.new_page(); errs = []; cdp = ctx.new_cdp_session(pg)
    pg.on("pageerror", lambda e: errs.append("PAGE " + str(e)[:300])); pg.on("console", lambda m: m.type == "error" and errs.append(m.text[:300]))
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&shift=day&level={'journeyman' if JM else 'apprentice'}"); pg.wait_for_function("window.ready===true", timeout=300000); ev = pg.evaluate
    ev(f"window.NO_DEMO=1;window.NO_OWN_RODS=1;window.CUT_AUTO=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('{'good' if HOW == 'long' else HOW}');__HP.bot(1);__FC.bot('fill',1);__FC.bot('cap',1);0"); pg.locator("#uiTitle .uiB.main").tap()
    touch = lambda t, x=0, y=0: cdp.send("Input.dispatchTouchEvent", {"type": t, "touchPoints": [] if t == "touchEnd" else [{"x": x, "y": y}]})
    for n in ("root", "hot", "fill", "cap"):
        for _ in range(6000):
            r = ev("[tick(.05,4,false),WELD.arcOn()&&WELD.pass().name,WELD.G.u]")
            if r[1] == n and r[2] > .45: break
        ev("__RG.bot(null)&&0"); ev("tick(.03,3,true)&&0")
        if n == "root":
            pg.locator("#ctL button").tap(); ev("tick(.03,6,true)&&0"); ok(pg.locator("#ctL .p").is_visible() and ev("WELD.arcOn()"), "Inside turns it on and the arc stays lit")
            pg.locator("#ctL .p").tap(); ev("tick(.03,6,true)&&0"); ok(not pg.locator("#ctL .p").is_visible(), "a tap puts it away"); pg.locator("#ctL button").tap()
        if HOW == "long": ev("RODPAD.force=true;RODPAD.push=-1;0")
        ev("tick(.03,30,true)&&0"); w = pg.locator("#ctL .w").inner_text(); pg.screenshot(path=str(OUT / f"{HOW}_{n}_live.png")); ok(pg.locator("#ctL .p").is_visible(), f"{n}: live cutaway up, says {w!r}")
        if JM: ok(w == "", f"{n}: no words for a journeyman")
        elif HOW == "good": ok(w == "Burning in", f"{n}: live says it's burning in")
        for _ in range(9000):
            if ev("[tick(.05,4,false),CUTAWAY.on()]")[1]: break
            if HOW == "long" and ev("WELD.G.side") == 2: ev("RODPAD.force=null;0")
        ev("tick(.05,4,true)&&0"); txt = pg.locator("#ctE .x").inner_text(); pg.screenshot(path=str(OUT / f"{HOW}_{n}.png"))
        L, bad, kinds = ev("""n=>[CUTAWAY.section(.8).L.map(l=>l.n),[...new Set([...Array(48)].flatMap((_,i)=>CUTAWAY.wrong(CUTAWAY.section((i+.5)/48*6.2832))))],[...new Set((PLAY.job[n].faults||[]).map(f=>f.kind))]]""", n)
        ok(L == ["root", "hot", "fill", "cap"][:len(L)] and L[-1] == n, f"{n}: opened by itself, layers {L}"); want = WANT.get(n)
        if want: ok(any(want in x for x in bad), f"{n}: cutaway shows {want!r}; says {txt!r}"); ok(bool(kinds), f"{n}: and the record has it too {kinds}")
        elif HOW == "good": ok(not bad and not kinds, f"{n}: clean all the way round {bad} {kinds}")
        if HOW == "long" and n == "root": ok("por" in kinds and not JM and "Gas" in txt, "long arc is porosity on the film, and it opens on the spot")
        les = pg.locator("#ctE .l").inner_text(); ok(WHY.get(n, "") in les and 10 < len(les) < 125, f"{n}: lesson: {les}")
        box = ev("[document.querySelector('#ctE .l').getBoundingClientRect().bottom,innerHeight]"); ok(box[0] < box[1] * .17, f"{n}: the lesson stays clear of the picture ({box[0]:.0f})")
        if JM: ok(txt == "", f"{n}: no words in the full look either")
        if n == "root":
            r = pg.locator("#ctE .r").bounding_box(); cx, cy, q = r["x"] + r["width"] / 2, r["y"] + r["height"] / 2, r["width"] * .37; touch("touchStart", cx, cy - q); touch("touchMove", cx + q, cy); touch("touchMove", cx + .05 * q, cy + q); touch("touchEnd"); ev("tick(.05,20,true)&&0")
            pg.screenshot(path=str(OUT / f"{HOW}_{n}_6.png")); a = ev("CUTAWAY.ph()"); ok(abs((a % 6.2832) - 3.09) < .12, f"dragged the ring round to the bottom ({a:.2f})")
        pg.locator("#ctE .dn").tap(); ev("tick(.05,2,true)&&0"); ok(not ev("CUTAWAY.on()"), f"{n}: Done closes it"); n != "cap" and ev("__RG.bot(1)&&0")
    # Settings: lessons off, by touch
    pg.locator("#uiPauseB, .uiIcon").first.tap(); pg.get_by_text("Settings", exact=True).last.tap(); pg.locator("#uiLes").scroll_into_view_if_needed(); was = pg.locator("#uiLes").inner_text(); pg.locator("#uiLes").tap(); pg.screenshot(path=str(OUT / "settings.png"))
    ok(was.upper() == "ON" and pg.locator("#uiLes").inner_text().upper() == "OFF" and not ev("PLAY.lessons()"), "lessons turn off in Settings"); pg.get_by_text("Back", exact=True).last.tap(); pg.get_by_text("Resume", exact=True).last.tap()
    ev("CUTAWAY.open('cap')&&0"); ok(pg.locator("#ctE .l").inner_text() == "", "and then there's no lesson, just the picture"); ev("CUTAWAY.close();__RG.bot(1)&&0")
    for _ in range(3000):
        c = ev("[tick(.05,8,false),__WC.W.shown]")[1]
        if c: break
    ok(bool(c) and (c == "good") == (HOW == "good"), f"film: {c}"); film = pg.locator("#endcard").inner_text().replace("\n", " ")[:260]; print("     ", film)
    if HOW == "long": ok("porosity" in film, "porosity on the film card")
    ok(not errs, f"no errors {errs[:2]}"); b.close()
print("FAILED" if fails else "ALL PASS", fails); sys.exit(bool(fails))
