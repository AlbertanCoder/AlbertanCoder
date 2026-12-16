# How the weld feels in the hand (plan of 16 Dec 2026). --only=tip,touch   Pictures: concepts/site/out/feel/
#  tip    the rod tip stays straight above your thumb and your thumb stays on the screen with nothing in its way: every pass, all round the pipe,
#         on a phone upright (full screen, and Safari with its bars) and on its side
#  touch  real touches, not the bot: thumb on the green ring, then down the joint. The arc lights, the tip rides above the finger, a clean stretch of root
import sys, pathlib, threading, functools, http.server, socketserver, time
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
opt = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--")); ONLY = (opt.get("only") or "tip,touch").split(","); OUT = P / "concepts/site/out/feel"; OUT.mkdir(parents=True, exist_ok=True); fails = []
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
srv = S(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
def ok(c, t): print(("PASS " if c else "FAIL ") + t, flush=True); c or fails.append(t)
BOTS = "window.NO_DEMO=1;window.NO_OWN_RODS=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('good');__HP.bot(1);__FC.bot('fill',1);__FC.bot('cap',1);0"
# a thumb drawn on the picture: the pad is about 60 px wide, the rest of it runs off down and to the right
THUMB = "(()=>{const R=RUNROD.RR;let e=document.getElementById('thumbPic');if(!e){e=document.createElement('div');e.id='thumbPic';e.style.cssText='position:fixed;z-index:99;width:62px;height:260px;border-radius:31px 31px 26px 26px;background:rgba(224,172,140,.82);border:2px solid rgba(120,70,50,.8);pointer-events:none;transform-origin:31px 31px;transform:rotate(-28deg)';document.body.appendChild(e)}e.style.left=(R.tx-31)+'px';e.style.top=(R.ty-31)+'px'})()"
def page(b, w, h, level="apprentice"):
    ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1, has_touch=True, is_mobile=True); cdn_cache.use(ctx); pg = ctx.new_page(); pg.errs = []
    pg.on("pageerror", lambda e: pg.errs.append(str(e)[:300])); pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&shift=day&level={level}"); pg.wait_for_function("window.ready===true", timeout=300000); return ctx, pg
def tip(b):
    for name, w, h in (("upright", 390, 844), ("Safari with its bars", 390, 664), ("sideways", 844, 390)):
        ctx, pg = page(b, w, h); ev = pg.evaluate; ev(BOTS); pg.locator("#uiTitle .uiB.main").tap(); n = 0; bad = []; seen = set(); up = []; low = 0; t0 = time.time(); shots = 0; done = False
        while time.time() - t0 < 170:
            r = ev("""(tick(.05,5,false),(()=>{const j=WELDSIM.cur()||'film',G=WELD.G,R=RUNROD.RR;if(!['root','hot','fill','cap'].includes(j)||!WELD.arcOn()||!R.down||R.stuck||G.phT<.6)return[j];const s=RUNROD.spots(),e=document.elementFromPoint(R.tx,R.ty);
              return[j,WELD.clockOf(WELD.phAt(G.side,G.u)),s.tip[0]-R.tx,R.ty-s.tip[1],R.tx,R.ty,e?e.id||e.tagName:'off the screen',G.side,RUNROD.GAP]})())""")
            if r[0] == "film": done = True; break
            if len(r) < 9: continue
            j, c, dx, dy, x, y, el, side, gap = r; n += 1; seen.add((j, side, c)); up.append(dy); low = max(low, y)
            # on the fill and cap your thumb swings wider than the rod does
            if not (gap * .7 < dy < gap * 1.35 and abs(dx) < (34 if j in ('root', 'hot') else 50)) or not (8 < x < w - 8 and 60 < y < h - 20) or el != "touch": bad.append((j, c, round(dx), round(dy), round(x), round(y), el))
            if side == 1 and j in ("root", "cap") and c in (1, 3, 5) and (j, c, "pic") not in seen: seen.add((j, c, "pic")); ev("tick(1/60,12,true);" + THUMB); pg.screenshot(path=str(OUT / f"tip_{name.split()[0]}_{j}_{c}.png")); ev("document.getElementById('thumbPic').remove()"); shots += 1
        clocks = {(j, s, c) for q in seen if len(q) == 3 and q[2] != "pic" for j, s, c in [q]}
        ok(done and len(clocks) >= 52, f"{name}: all four passes, {len(clocks)} clock spots looked at ({n} looks)")
        ok(len(bad) <= n * .01, f"{name}: tip above the thumb and the thumb free on the screen (gap {min(up):.0f} to {max(up):.0f} px, lowest thumb {low:.0f} of {h}); off {len(bad)}: {bad[:4]}"); ok(not pg.errs, f"{name}: no errors {pg.errs[:2]}"); ctx.close()
def touch(b):
    for name, w, h in (("upright", 390, 844), ("sideways", 844, 390)):
        ctx, pg = page(b, w, h); ev = pg.evaluate; cdp = ctx.new_cdp_session(pg); T = lambda t, p: cdp.send("Input.dispatchTouchEvent", {"type": t, "touchPoints": [{"x": p[0], "y": p[1], "id": 1}] if p else []})
        ev("window.NO_DEMO=1;window.NO_OWN_RODS=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('off');0"); pg.locator("#uiTitle .uiB.main").tap(); ring = None
        for _ in range(200):
            ring = ev("(tick(.05,2,false),document.getElementById('rrR').style.display==='block'&&WELD.G.ph==='strike'&&WELDSIM.cur()==='root'&&RUNROD.RR.settled?RUNROD.spots().ring:null)")
            if ring: break
        ok(bool(ring), f"{name}: the green ring's up at {ring and [round(v) for v in ring]}"); 
        if not ring: ctx.close(); continue
        ev("__W.bot(null);RUNROD.bot(null);tick(.016,2,true);0"); pg.screenshot(path=str(OUT / f"touch_{name}_ring.png")); T("touchStart", ring); lit = False; gaps = []; u = ev("WELD.G.u")
        for i in range(400):
            st = ev("(tick(.05,1,false),(()=>{const G=WELD.G,s=RUNROD.spots(),R=RUNROD.RR;return{ph:G.ph,u:G.u,arc:WELD.arcOn(),tip:s.tip,v:1/(WELD.pass().rods*WELD.ROD),tx:R.tx,ty:R.ty,f:G.faults.map(f=>f.kind+':'+f.why),down:R.down}})())")
            if st["arc"] and not lit: lit = True; u = st["u"]
            if lit and st["ph"] != "weld": break
            if lit:
                u += st["v"] * .05; p = ev(f"(()=>{{const p=RUNROD.thumbAt({u});return p&&[p.x,p.y]}})()"); p and T("touchMove", p)
                if i % 5 == 0 and st["down"]: gaps.append(st["ty"] - st["tip"][1])
            if st["u"] > .16: break
        T("touchEnd", None); ok(lit and st["u"] > .15, f"{name}: a real finger on the ring lights the arc and runs {st['u']*100:.0f}% of the side"); g = 110 if h > w else 94
        ok(bool(gaps) and all(g * .8 < x < g * 1.25 for x in gaps), f"{name}: the tip rides above the finger ({min(gaps or [0]):.0f} to {max(gaps or [0]):.0f} px)"); ok(not st["f"] and not pg.errs, f"{name}: clean, no errors {st['f'][:2]} {pg.errs[:2]}"); ctx.close()
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist"])
    for k in ONLY: globals()[k](b)
    b.close()
print("FAILED" if fails else "ALL PASS", fails); sys.exit(bool(fails))
