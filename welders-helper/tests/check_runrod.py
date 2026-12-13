"""The root by thumb, in the welder role (play/runrod.js). Shad, 12 Dec: "you run the rod with your finger, if you're too slow or
don't use technique you'll blow the root". The thumb bot gives the same touches a thumb does (down on the green ring, drag along the
joint, lift), at six levels of technique, on both Settings levels (Apprentice, Journeyman), and the root has to come out the way a
welder would expect:
  good   : a clean root at both levels, the rod tip a thumb's width (LEAD px) ahead of the thumb
  lazy   : 0.6 of the right pace: fine for an apprentice, blows through for a journeyman
  slow   : 0.45 of the pace: blows through at both
  A blow-through (Shad: "grind out, fix it"): the hole opens, the arc stops, your helper knocks the stub out and grinds the spot out,
  the bead's cut back, you strike on the taper with a fresh rod and finish. It's a repair (PLAY.job.root.repairs, said at the end), not an
  X-ray fault. The bot runs at the right pace after its first repair, the way a person would.
  fast   : 2.3 times the pace: lack of fusion (lof, "too fast") at both
  wander : 3.5 mm off the centre of the gap: lof, "wandered onto the bevel"
  late   : lifts mid-rod and waits 7.5 s: one cold tie-in (tie, "crater went cold"), nothing else
Also: the green ring shows before the strike; the HOT/COLD meter shows for the apprentice only; the hood is clear until the arc lights
(you have to see where to put your thumb) and dark under the arc. Every fault lands in PLAY.job.root.faults (the end card, the hot
pass and Dylan read it there).
The hot pass too (--pass=hot): the same, faster, and over a spot the root grind left thin (thin-good: the right pace gets over it;
thin-lazy: 0.6 of the pace blows through right there and gets repaired, even for an apprentice).
The fill and cap (--pass=fill|cap): you weave them, a zigzag wall to wall. short: half a swing leaves a cold lap (fill) or undercut (cap);
slow piles it high, fast starves it (underfilled), and nothing blows through over the root and hot pass.
Usage (from welders-helper/): python -I tests/check_runrod.py [--pass=root|hot|fill|cap] [--only=good,slow] [--levels=apprentice,journeyman]
 -> concepts/site/out/runrod/ (the ring, mid-root and side 2 pictures for each run)"""
import sys, pathlib, threading, functools, http.server, socketserver, time, json
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import cdn_cache
sys.stdout.reconfigure(encoding="utf-8")
root = pathlib.Path(__file__).resolve().parent.parent / "concepts"; OUT = root / "site" / "out" / "runrod"; OUT.mkdir(parents=True, exist_ok=True)
opt = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
PASS = opt.get("pass", "root")
BT = opt.get("mode") == "btest"  # the B test (--mode=btest): the coupon on the 6G stand, 7018 uphill, solo
if BT: OUT = OUT.parent / "runrod_btest"; OUT.mkdir(parents=True, exist_ok=True)
WEAVE = PASS in ("fill", "fill1", "fill2", "cap"); WALL = "lap" if PASS.startswith("fill") else "uc"; PILE = "high" if PASS.startswith("fill") else "crown"
ONLY = opt.get("only", "good,lazy,slow,fast,wander,late" + (",thin-good,thin-lazy" if PASS == "hot" and not BT else "" if PASS == "hot" else ",short" if WEAVE else "")).split(","); LEVELS = opt.get("levels", "apprentice,journeyman").split(",")
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.ThreadingTCPServer.daemon_threads = True
srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(root))); threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&at={PASS}&shift=day&role=welder" + ("&mode=btest" if BT else "")
THIN = [15, 16, 17, 18, 19]  # the grind's 96 slices round the joint: these sit about 2 o'clock
fails = []
def ok(c, msg): print(("ok  " if c else "FAIL"), msg, flush=True); c or fails.append(msg)
ST = """(()=>{const G=__W.G,R=RUNROD.RR,sp=G.ph==='weld'&&R.pid!=null?RUNROD.spots():null,cs=id=>getComputedStyle(document.getElementById(id)).display;
 return{ph:G.ph,side:G.side,u:G.u,t:G.t,down:R.down,hood:__W.hood(),arc:WELD.arcOn(),faults:G.faults.map(f=>f.kind+'@'+f.clock+':'+f.why),
  lead:sp?Math.hypot(sp.tip[0]-R.tx,sp.tip[1]-R.ty):null,meter:cs('rrM'),ring:cs('rrR'),
  root:PLAY.job.%s?PLAY.job.%s.faults.map(f=>f.kind+'@'+f.clock+':'+f.why):null,reps:G.repairs.length,rep:!!G.repair,repc:G.repairs.map(r=>r.clock),
  hole:!!(WELD.hole&&WELD.hole()&&WELD.hole().visible),bead:WELD.G.u,line:PLAY.job.%s?PLAY.job.%s.line:'',rr:PLAY.job.%s?(PLAY.job.%s.repairs||[]).length:null}})()""" % ((PASS,) * 6)
def run(p, mode, level):
    errs = []
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    ctx = b.new_context(viewport={"width": 844, "height": 390} if opt.get("view") == "land" else {"width": 390, "height": 844}, has_touch=True, is_mobile=True); cdn_cache.use(ctx); pg = ctx.new_page()  # --view=land: a phone on its side
    pg.on("console", lambda m: m.type == "error" and errs.append(m.text)); pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(URL + f"&level={level}"); pg.wait_for_function("window.ready===true", timeout=300000); E = pg.evaluate
    if mode.startswith("thin-"): E(f"for(const k of {THIN})__RG.G.th[k]=1"); mode = mode[5:]
    shot = lambda n: (E("tick(.05,1,true)&&0"), pg.screenshot(path=str(OUT / f"{level}_{mode}_{n}{'_land' if opt.get('view') == 'land' else ''}.png")))
    pg.locator("#uiTitle .uiB.main").tap(); E("tick(.05,10,false)&&0")
    E("__W.bot(1);RUNROD.bot('off');__W.enter()" if PASS == "root" else "BT.bot(1);RUNROD.bot('off')" if BT else "__HP.bot(1);RUNROD.bot('off')" if PASS == "hot" else f"__FC.bot('{PASS}',1);RUNROD.bot('off')")  # the bot held back until the ring's up, for its picture
    ring = clear = False
    for i in range(800):
        E("tick(.05,1,false)&&0"); s = E(ST)
        if s["ph"] == "strike" and s["ring"] == "block" and E("WELD.pass().name") == PASS: ring = True; clear = s["hood"] < .1; shot("ring"); break
    E(f"RUNROD.bot('{mode}')")
    leads, hoods, meter, ring2, shots, t0 = [], [], False, False, set(), time.time(); rp = dict(hole=False, grind=False, back=None, ys=[])
    while True:
        E("tick(.05,2,false)&&0"); s = E(ST)
        if s["ph"] == "lift" and s["ring"] == "block": ring2 = True
        if s["rep"] and s["hole"] and not rp["hole"]: rp["hole"] = True; shot("hole"); rp["u_at"] = s["u"]
        if s["rep"] and s["ph"] == "feather" and not rp["grind"] and E("__W.GH.grind||(!!__W.G.solo&&__W.G.fa>0)"): E("tick(.05,20,false)&&0"); rp["grind"] = True; shot("grind")
        if rp["hole"] and rp["back"] is None and not s["rep"]: rp["back"] = (rp["u_at"], s["u"], s["hole"])
        if BT and s["arc"]: rp["ys"].append((s["side"], s["u"], E("WELD.arcPoint(new THREE.Vector3()).y")))
        if s["ph"] == "weld" and s["down"]:
            meter = meter or s["meter"] == "block"
            if s["arc"]: hoods.append(s["hood"])
            if s["lead"] is not None and s["u"] > .02: leads.append(s["lead"])
            for name, side, u in (("mid", 1, .3), ("side2", 2, .5)):
                if name not in shots and s["side"] == side and s["u"] > u: shots.add(name); shot(name)
        if s["root"] is not None: break
        if s["t"] > 900 or time.time() - t0 > 1500: print("   stuck at", json.dumps({k: s[k] for k in ("ph", "side", "u", "t")})); break
    s = E(ST); s["rp"] = rp; b.close(); return s, leads, hoods, ring, clear, ring2, meter, errs
with sync_playwright() as p:
    for level in LEVELS:
        for mode in ONLY:
            s, leads, hoods, ring, clear, ring2, meter, errs = run(p, mode, level)
            f = s["faults"]; kinds = [x.split("@")[0] for x in f]; tag = f"{level} {mode}"
            print(f"-- {tag}: {s['ph']} side {s['side']} u {s['u']:.2f} t {s['t']:.0f} s | {len(f)} faults {f if BT else sorted(set(kinds))} | {s['reps']} repairs")
            thin = mode.startswith("thin-"); m = mode[5:] if thin else mode
            blew = not WEAVE and (m == "slow" or (m == "lazy" and (level == "journeyman" or thin)))
            ok((s["reps"] > 0) == blew, f"{tag}: {'blew through and got repaired' if blew else 'no repairs'} ({s['reps']})")
            if blew:
                rp = s["rp"]; ok(rp["hole"] and rp["grind"], f"{tag}: the hole showed, then your helper ground it out")
                ok(rp["back"] is not None and rp["back"][1] < rp["back"][0] and not rp["back"][2], f"{tag}: the bead cut back to sound metal, the hole gone ({rp['back']})")
                ok("bt" not in kinds and s["rr"] == s["reps"] and "blow-through" in s["line"], f"{tag}: a repair, not an X-ray fault, and said at the end ({s['line']!r})")
            ok(not errs, f"{tag}: no console errors {errs[:3]}")
            if BT:
                for sd in (1, 2):
                    y = sorted((u, h) for d, u, h in s["rp"]["ys"] if d == sd)
                    ok(len(y) > 5 and y[-1][1] - y[0][1] > .06, f"{tag}: side {sd} runs uphill, 6 to 12 ({y[0][1] if y else 0:.3f} m to {y[-1][1] if y else 0:.3f} m)")
            ok(ring, f"{tag}: the green ring showed where to strike"); ok(clear, f"{tag}: the hood clear before the strike (you can see where to put your thumb)")
            ok(meter == (level == "apprentice"), f"{tag}: the meter {'showed' if level == 'apprentice' else 'stayed off'} while welding")
            ok(bool(hoods) and sum(h > .9 for h in hoods) / len(hoods) > .9, f"{tag}: hood dark under the arc ({sum(h > .9 for h in hoods)} of {len(hoods)})")
            if PASS == "root": ok(s["root"] is not None and sorted(s["root"]) == sorted(f), f"{tag}: the root finished and kept every fault")
            else: ok(s["root"] is not None and all(any(x.split("@")[1].split(":")[0] == j.split("@")[1].split(":")[0] for j in s["root"]) for x in f), f"{tag}: the {PASS} finished and kept every fault ({s['root']})")
            if f: ok(all(c in range(1, 13) for c in (int(x.split("@")[1].split(":")[0]) for x in f)), f"{tag}: fault clocks are clock hours")
            if mode == "good":
                ok(not f, f"{tag}: a clean root")
                ok(bool(leads) and (max(abs(l - 56) for l in leads) < 12 if not WEAVE else 44 < min(leads) and max(leads) < (125 if BT else 95)), f"{tag}: tip 56 px ahead of the thumb{' along the joint, the weave sideways' if WEAVE else ''} (from {min(leads):.0f} to {max(leads):.0f} px)" if leads else f"{tag}: tip lead measured")
                ok(((60 if BT else 100) < s["t"] < 260) if PASS == "root" else (40 < s["t"] < 200) if PASS == "hot" else (60 < s["t"] < 300), f"{tag}: {PASS} time {s['t']:.0f} s")
            elif WEAVE:
                if mode == "lazy": ok(not f if level == "apprentice" else (f and set(kinds) == {PILE}), f"{tag}: {'a bit slow is fine for an apprentice' if level == 'apprentice' else 'a bit slow piles it up'} ({sorted(set(kinds))})")
                elif mode == "slow": ok(f and set(kinds) == {PILE}, f"{tag}: too slow piles it up, nothing else")
                elif mode == "fast": ok(f and set(kinds) == {"low"}, f"{tag}: too fast leaves it low, nothing else")
                elif mode in ("short", "wander"): ok(f and set(kinds) == {WALL}, f"{tag}: the weave short of a wall leaves {'a cold lap' if WALL == 'lap' else 'undercut'}, nothing else")
                elif mode == "late": ok(kinds == ["tie"] and "went cold" in f[0], f"{tag}: one cold tie-in, nothing else")
            elif mode == "lazy" and level == "apprentice": ok(not f, f"{tag}: a bit slow is still a clean pass for an apprentice")
            elif mode == "thin-good": ok(not f and not s["reps"], f"{tag}: the right pace gets over the thin spot")
            elif mode == "thin-lazy" and level == "apprentice": ok(s["repc"] and s["repc"][0] in (1, 2, 3), f"{tag}: a bit slow blows through right at the thin spot ({s['repc']} o'clock)")  # a journeyman's lazy pace blows through anywhere
            elif mode == "fast": ok(f and set(kinds) == {"lof"} and all("too fast" in x for x in f), f"{tag}: lack of fusion only")
            elif mode == "wander": ok(any("wandered" in x for x in f) and set(kinds) <= {"lof"}, f"{tag}: wandered onto the bevel")
            elif mode == "late":
                ok(kinds == ["tie"] and "went cold" in f[0], f"{tag}: one cold tie-in, nothing else")
                if level == "apprentice": ok(ring2, f"{tag}: the ring came back while the arc was out")
srv.shutdown()
print("PASS" if not fails else f"FAIL: {len(fails)}: {fails}")
sys.exit(1 if fails else 0)
