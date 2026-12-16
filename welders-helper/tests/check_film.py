# The X-ray film picture (play/film.js): plants one of each flaw in the weld record at known clocks and checks the film shows it there and nowhere else,
# that a clean weld comes out with no marks, and that the film and the verdict always agree. Almost no 3D is drawn, so it's easy on the laptop.
# Pictures in concepts/site/out/film/.  --jm: Journeyman (the marks start hidden).
import sys, pathlib, threading, functools, http.server, socketserver, json
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
OUT = P / "concepts/site/out/film"; OUT.mkdir(parents=True, exist_ok=True); JM = "--jm" in sys.argv; fails = []
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
srv = S(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
def ok(c, t): print(("PASS " if c else "FAIL ") + t); c or fails.append(t)
# a whole weld straight into the record. bad(pass, clock) -> what the hand did there
PLANT = """(flaws)=>{const W=WELD,N=W.N,ck=ph=>((ph/Math.PI*6)%12+12)%12,near=(ph,c,w)=>{let d=Math.abs(ck(ph)-c%12);d=Math.min(d,12-d);return d<w};
 BEADLOG.fresh();for(const n of['root','rootgrind','hot','brush1','fill','brush2','cap','buffcap'])PLAY.job[n]={faults:[],repairs:[],slagLeft:[],time:60};
 for(const s of[1,2])for(let i=0;i<=N;i++){const ph=W.phAt(s,i/N),u=i/N,f=p=>flaws.filter(x=>x.p===p&&near(ph,x.c,x.w||.3)).reduce((o,x)=>Object.assign(o,x.q),{}),h=Math.abs(ph)*6/Math.PI;
  BEADLOG.add(s,u,u,Object.assign({e:1,bal:0,lng:0,air:0,v:1,amp:1,c:h,over:0,err:0},f('root')));
  for(const p of['hot','fill','cap'])BEADLOG.put(p,s,u,u,Object.assign({e:1,lng:0,air:0,v:1,amp:1,err:0,s0:0,s1:0,h:1,off:0},f(p)))}
 for(const x of BEADLOG.faults())PLAY.job.root.faults.push(x);for(const x of flaws){if(x.kind)PLAY.job[x.p].faults.push({clock:x.c,kind:x.kind});if(x.slag){PLAY.job.brush1.slagLeft.push(x.c);const a=__RG.G.sl;a.forEach((_,i)=>{const p=(i+.5)/a.length*2*Math.PI;if(near(p,x.c,.35))a[i]=.9})}}
 __RG.G.sl.forEach((v,i)=>{if(v<.9||!flaws.some(x=>x.slag))__RG.G.sl[i]=0});const A=__RG.G.sl;for(const x of flaws)if(x.slag)A.forEach((_,i)=>{const p=(i+.5)/A.length*2*Math.PI;A[i]=near(p,x.c,.35)?.9:0});for(const k in __BC.SL)__BC.SL[k].fill(0);__RG.G.seeded=true;__RG.G.tr&&__RG.G.tr.fill(0);const v=__WC.show();return __WC.W.shown}"""
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist"])
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, has_touch=True, is_mobile=True); cdn_cache.use(ctx); pg = ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append("PAGE " + str(e)[:300])); pg.on("console", lambda m: m.type == "error" and errs.append(m.text[:300]))
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&shift=day&level={'journeyman' if JM else 'apprentice'}"); pg.wait_for_function("window.ready===true", timeout=300000); ev = pg.evaluate
    pg.locator("#uiTitle .uiB.main").tap(); ev("WELDSIM.D.on=false;tick(.05,4,false)&&0")
    strip = lambda name: ev("()=>{const f=FILM.get().films,c=document.createElement('canvas');c.width=f[0].width;c.height=f[0].height*3+20;const x=c.getContext('2d');x.fillStyle='#eef4f7';x.fillRect(0,0,c.width,c.height);f.forEach((g,i)=>x.drawImage(g,0,i*(g.height+10)));return c.toDataURL('image/png')}")
    import base64
    def save(name): (OUT / name).write_bytes(base64.b64decode(strip(name).split(",")[1]))
    agree = """()=>{const a=Object.entries(__WC.verdict().at).flatMap(([c,s])=>[...s].map(n=>c+' '+n)).sort(),m=FILM.get().marks.map(x=>x.clock+' '+__WC.XR[x.kind]).sort();return[a.join('|')===[...new Set(m)].join('|'),a,m]}"""
    # 1. a clean weld
    v = ev(PLANT, []); t = ev("()=>{const t=performance.now();FILM.make();return performance.now()-t}"); save("clean.png"); pg.screenshot(path=str(OUT / "card_clean.png"))
    ok(v == "good" and ev("FILM.get().marks.length") == 0, f"a clean weld: no marks on the film ({v})"); ok(ev("Object.keys(FILM.get().traced).length") == 0, f"and nothing in the picture that reads as a flaw {ev('Object.keys(FILM.get().traced)')}"); print(f"  made in {t:.0f} ms")
    # 2. one of each
    F = [dict(p="root", c=1, q=dict(e=.4)), dict(p="root", c=2, q=dict(bal=1)), dict(p="hot", c=3, q=dict(air=1, lng=1), kind="por"), dict(p="hot", c=4, slag=1, q={}), dict(p="root", c=5, q={}, kind="drip"),
         dict(p="root", c=7, q=dict(e=2.0)), dict(p="fill", c=8, q=dict(s1=1.8), kind="lap"), dict(p="cap", c=9, q={}, kind="tie"), dict(p="hot", c=10, q={}, kind="bt"), dict(p="root", c=11, q={}, kind="crack")]
    v = ev(PLANT, F); save("each.png"); pg.screenshot(path=str(OUT / "card_each.png")); g, a, m = ev(agree); ok(v == "cutout", f"one of each is a cut out ({v})"); ok(g, f"the film marks exactly what the verdict counts: {m}" + ("" if g else f" against {a}"))
    want = {1: "lof", 2: "lof", 3: "por", 4: "slag", 5: "drip", 7: "xp", 8: "lap", 9: "tie", 10: "bt", 11: "crack"}; got = ev("FILM.get().marks.map(x=>[x.clock,x.kind,x.put||false,x.s/FILM.get().C*12])")
    for c, k in want.items():
        h = [x for x in got if x[0] == c and x[1] == k]; ok(bool(h) and min(abs(h[0][3] - c), 12 - abs(h[0][3] - c)) < .6, f"{k} at {c} o'clock is drawn there" + (f" ({h[0][3]:.1f}{', placed' if h[0][2] else ', off the record'})" if h else " MISSING"))
    # 3. the close look, with real touches
    pg.locator("#wcFilm").scroll_into_view_if_needed(); pg.locator("#wcFilm").tap(); pg.wait_for_timeout(250); ok(ev("FILM.on()"), "tapping the film opens the close look"); ok(pg.locator("#flE .m").inner_text() == ("Show the marks" if JM else "Hide the marks"), "Journeyman finds them first" if JM else "Apprentice sees the marks")
    for c in (1, 2, 3, 4, 7, 8, 9, 10, 11): ev(f"FILM.go({c}/12*FILM.get().C)"); pg.wait_for_timeout(60); pg.screenshot(path=str(OUT / f"near_{c:02d}.png"))
    s0 = ev("FILM.go(60);document.querySelector('#flE .n').textContent"); pg.mouse.move(300, 350); pg.mouse.down(); pg.mouse.move(60, 350, steps=6); pg.mouse.up(); pg.wait_for_timeout(500); s1 = ev("document.querySelector('#flE .n').textContent"); ok(s0 != s1, f"dragging goes round: {s0} -> {s1}")
    pg.locator("#flE .d").tap(); ok(not ev("FILM.on()") and pg.locator("#endagain").is_visible(), "Done goes back to the card"); ok(not errs, f"no errors {errs[:2]}"); b.close()
print("FAILED" if fails else "ALL PASS", fails); sys.exit(bool(fails))
