"""Your second thumb and what the weld remembers (play/rodpad.js, play/beadlog.js). One side of a root each way, and the flaw a welder would expect has to
be in the weld, at that clock: clean stays clean. Run: python tests/check_rodpad.py [case ...]"""
import sys, pathlib, threading, functools, http.server, socketserver, json
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
class Srv(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = Srv(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); srv.daemon_threads = True; threading.Thread(target=srv.serve_forever, daemon=True).start()
# what the second thumb does while the good welder bot runs the rod: (angle, push) from the clock; what has to turn up, what mustn't
CASES = {
 "griffs_wrist": (None, set(), {"lof", "sb", "xp", "bt"}),
 "done_right": ("[RODPAD.ideal(c),RODPAD.need(c)]", set(), {"lof", "sb", "xp", "bt"}),
 "shoved_hard": ("[RODPAD.ideal(c),1]", set(), {"lof", "sb", "bt"}),
 "shoved_and_hot": ("(AMPS.amps=146,[RODPAD.ideal(c),1])", {"bt"}, {"lof", "sb"}),
 "j_shoved_hard": ("[RODPAD.ideal(c),1]", {"bt"}, {"lof", "sb"}),
 "j_done_right": ("[RODPAD.ideal(c),RODPAD.need(c)]", set(), {"lof", "sb", "xp", "bt"}),
 "j_stood_up_and_in": ("[-12,.8]", {"bt"}, {"lof", "sb"}),
 "long_arc": ("[RODPAD.ideal(c),-.8]", {"lof"}, {"bt", "xp"}),
 "no_push_on_bottom": ("[RODPAD.ideal(c),c>4.6?-.25:0]", {"sb"}, {"bt", "xp"}),
 "laid_flat": ("[54,-.1]", {"lof"}, {"bt", "xp"}),
}
RUN = """(pad)=>{const G=WELD.G,f=pad?new Function('c','return '+pad):null;RODPAD.force=pad?true:null;let n=0;while(G.side===1&&G.u<1&&n++<9000){if(f&&G.ph==='weld'){const c=Math.abs(WELD.phAt(G.side,G.u))*6/Math.PI;RODPAD.set(...f(c))}tick(.05,1,false);if(G.side===2)break}
 const L=BEADLOG.L[0],m=(k,a,b)=>{let s=0,c=0;for(let i=0;i<L.set.length;i++){const h=Math.abs(WELD.phAt(1,i/(L.set.length-1)))*6/Math.PI;if(L.set[i]&&h>=a&&h<b){s+=L[k][i];c++}}return c?+(s/c).toFixed(2):null};
 return{n,u:G.u,side:G.side,faults:G.faults.concat(BEADLOG.faults().filter(x=>x.clock!==undefined)).map(x=>[x.kind,x.clock,x.why]),reps:(G.repairs||[]).map(r=>[(r.kind||'bt'),r.clock]),pen:[m('pen',0,2),m('pen',2,4.5),m('pen',5,7)],tr:m('tr',0,6),uc:m('uc0',0,6),lng:RUNROD.RR.lng}}"""
want = sys.argv[1:] or list(CASES); bad = 0
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    for name in want:
        pad, must, mustnt = CASES[name]; ctx = b.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True); cdn_cache.use(ctx); pg = ctx.new_page(); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
        pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&at=root&shift=day&role=welder&level={'journeyman' if name[:2] == 'j_' else 'apprentice'}"); pg.wait_for_function("window.ready===true", timeout=300000)
        pg.locator("#uiTitle .uiB.main").tap(); pg.evaluate("tick(.05,10,false)&&0"); pg.evaluate("window.NO_DEMO=1;__W.bot(1);RUNROD.bot('good');__W.enter()")
        r = pg.evaluate(RUN, pad); got = {f[0] for f in r["faults"]} | {x[0] for x in r["reps"]}; ok = must <= got and not (mustnt & got) and not errs; bad += not ok
        print(("PASS " if ok else "FAIL ") + name.ljust(18), "found", sorted(got) or "nothing", "| inside bead top/side/bottom", r["pen"], "mm | slag", r["tr"], "undercut", r["uc"], "" if ok else json.dumps([r["faults"][:6], r["reps"][:4], errs[:2], r["n"], r["u"]]), flush=True); ctx.close()
    b.close()
sys.exit(1 if bad else 0)
