# How the weld feels in the hand (plan of 16 Dec 2026). --only=tip,quick,touch,pace,sound,bottom   Pictures: concepts/site/out/feel/
#  tip    the rod tip stays straight above your thumb and your thumb stays on the screen with nothing in its way: every pass, all round the pipe,
#         on a phone upright (full screen, and Safari with its bars) and on its side
#  quick  a quick hand (1.5 times the pace, about the top of the Apprentice's green) on every pass: the puddle keeps coming down the screen to the end of the
#         side, the same bit of thumb is the same bit of travel all the way, and a full weave still reads as full
#  touch  real touches, not the bot: thumb on the green ring, then down the joint. The arc lights, the tip rides above the finger, a clean stretch of root
#  pace   the same weld with a fast, a right and a slow stretch in every pass: skinny and ropey, or wide and heaped, and the puddle, the cooled bead and the
#         cutaway agree. Dawdle on the fill, the cap and under the hot pass and it sags, then drips. One sheet: feel/pace.png
#  sound  the arc made three ways (wav files in feel/): fast is thin and sharp, slow is deep with a gurgle, the right pace is what it always was
#  bottom the same amps run hot underneath: leave them alone and it sags and drips on every pass (the root sags first and drips rarely: play/puddle.js), call it down 10 and it holds, speed up and it holds.
#         Down 10 never freezes the rod there, and it's cold for the top of the second side till you call it back up. Apprentice gets told, Journeyman doesn't
import sys, pathlib, threading, functools, http.server, socketserver, time
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
opt = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--")); ONLY = (opt.get("only") or "tip,quick,touch,pace,sound,bottom").split(","); OUT = P / "concepts/site/out/feel"; OUT.mkdir(parents=True, exist_ok=True); fails = []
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
# through the lens, is the rod (from the arc out along its length) or the arc under the amps remote? (the judge, 19 Dec: "the remote sits right on the rod and arc")
OVER = """(tick(1/60,1,true),(()=>{const H=window.HOOD,a=document.getElementById('rrA');if(!H||!H.on()||!a||getComputedStyle(a).display==='none')return false;const R=a.getBoundingClientRect(),C=H.HC,M=H.M,T=THREE,
 s=v=>{const p=v.clone().applyMatrix4(C.matrixWorldInverse).applyMatrix4(C.projectionMatrix);return[(p.x+1)/2*innerWidth,(1-p.y)/2*innerHeight]},Y=new T.Vector3(0,1,0),end=m=>m.position.clone().add(Y.clone().applyQuaternion(m.quaternion).multiplyScalar(m.scale.y)),
 r0=M.rod[0],r1=M.rod[1],A=r0.position,B=r1&&r1.visible?end(r1):end(r0);for(let i=0;i<=16;i++){const[x,y]=s(A.clone().lerp(B,i/16));if(x>R.left&&x<R.right&&y>R.top&&y<R.bottom)return true}return false})())"""  # one frame drawn first: the lens only places the rod when it draws
def tip(b):
    for name, w, h in [v for v in (("upright", 390, 844), ("Safari with its bars", 390, 664), ("sideways", 844, 390)) if not opt.get("sizes") or v[0].split()[0] in opt["sizes"].split(",")]:
        ctx, pg = page(b, w, h); ev = pg.evaluate; ev(BOTS); pg.locator("#uiTitle .uiB.main").tap(); n = 0; bad = []; seen = set(); up = []; low = 0; t0 = time.time(); shots = 0; done = False; alls = []; over = []
        while time.time() - t0 < 170:
            r = ev("""(tick(.05,5,false),(()=>{const j=WELDSIM.cur()||'film',G=WELD.G,R=RUNROD.RR;if(!['root','hot','fill','cap'].includes(j)||!WELD.arcOn()||!R.down||R.stuck||G.phT<.6)return[j];const s=RUNROD.spots(),e=document.elementFromPoint(R.tx,R.ty);
              const q=RUNROD.thumbAt(G.u)||{ax:1,ay:0};return[j,WELD.clockOf(WELD.phAt(G.side,G.u)),s.tip[0]-R.tx,R.ty-s.tip[1],R.tx,R.ty,e?e.id||e.className||e.tagName:'off the screen',G.side,RUNROD.GAP,q.ax,q.ay]})())""")
            if r[0] == "film": done = True; break
            if len(r) < 9: continue
            j, c, dx, dy, x, y, el, side, gap, ax, ay = r; alls.append([j, c, round(dx), round(dy), round(x), round(y), el, round(ax, 2), round(ay, 2)]); n += 1; seen.add((j, side, c)); up.append(dy); low = max(low, y)
            # on the fill and cap your thumb swings wider than the rod does
            if ev(OVER): over.append((j, side, c))
            if not (gap * .7 < dy < gap * 1.35 and abs(dx) < (34 if j in ('root', 'hot') else 50)) or not (8 < x < w - 8 and 60 < y < h - 20) or el != "touch": bad.append((j, c, round(dx), round(dy), round(x), round(y), el))
            if side == 1 and j in ("root", "cap") and c in (1, 3, 5) and (j, c, "pic") not in seen: seen.add((j, c, "pic")); ev("tick(1/60,12,true);" + THUMB); pg.screenshot(path=str(OUT / f"tip_{name.split()[0]}_{j}_{c}.png")); ev("document.getElementById('thumbPic').remove()"); shots += 1
        ok(len(over) <= n * .01, f"{name}: the rod and the arc clear of the amps remote through the lens (under it in {len(over)} of {n} looks: {sorted(set(over))[:12]})")
        clocks = {(j, s, c) for q in seen if len(q) == 3 and q[2] != "pic" for j, s, c in [q]}
        ok(done and len(clocks) >= 52, f"{name}: all four passes, {len(clocks)} clock spots looked at ({n} looks)")
        (OUT / f"tip_bad_{name.split()[0]}.json").write_text(__import__("json").dumps(bad)); (OUT / f"tip_all_{name.split()[0]}.json").write_text(__import__("json").dumps(alls))
        ok(len(bad) <= n * .01, f"{name}: tip above the thumb and the thumb free on the screen (gap {min(up):.0f} to {max(up):.0f} px, lowest thumb {low:.0f} of {h}); off {len(bad)}: {bad[:4]}"); ok(not pg.errs, f"{name}: no errors {pg.errs[:2]}"); ctx.close()
def quick(b):
    ctx, pg = page(b, 390, 844); ev = pg.evaluate; ev(BOTS); ev("RUNROD.bot('quick');0"); pg.locator("#uiTitle .uiB.main").tap(); run = {}; gaps = []; kinds = {}; t0 = time.time(); done = False
    while time.time() - t0 < 200:
        r = ev("""(tick(.05,4,false),(()=>{const j=WELDSIM.cur()||'film',G=WELD.G,R=RUNROD.RR;if(R.bot!=='quick')R.bot='quick';if(!['root','hot','fill','cap'].includes(j)||!WELD.arcOn()||!R.down||G.phT<.6||G.top)return[j];const s=RUNROD.spots();
          return[j,G.side,G.rodN+':'+G.repairs.length,G.u,s.tip[1],R.ty-s.tip[1],G.faults.map(f=>f.kind+' '+f.clock+' '+f.why),RUNROD.thumbAt(G.u).y/* the middle of the joint: the weave swings the tip up and down */]})())""")
        if r[0] == "film": done = True; break
        if len(r) < 8: continue
        j, side, rod, u, _, gap, k, y = r; run.setdefault((j, side, rod), []).append((u, y)); gaps.append(gap); kinds.setdefault(j, set()).update(k)
    ends = {}; back = []; rate = []
    for k, v in run.items():
        ends[k[:2]] = max(ends.get(k[:2], 0), v[-1][0]); back += [(k, round(a[0], 2)) for a, c in zip(v, v[1:]) if c[1] < a[1] - 3]
        q = [(c[1] - a[1]) / (c[0] - a[0]) for a, c in zip(v, v[8:]) if c[0] - a[0] > .03]; q and rate.append((k, min(q), max(q)))
    for k, a, c in rate: print(f"   {k[0]} side {k[1]} rod {k[2]}: {a:.0f} to {c:.0f} px a side")
    ok(done and len(ends) == 8 and min(ends.values()) > .97, f"quick: every side of every pass run to the end ({len(ends)} of 8)"); ok(not back, f"quick: the puddle always comes down the screen {back[:4]}")
    ok(bool(rate) and all(0 < a and c / a < 1.35 for _, a, c in rate), f"quick: thumb and travel stay in step, worst {max((c / max(a, 1e-3), k) for k, a, c in rate) if rate else None}"); ok(bool(gaps) and 80 < min(gaps) and max(gaps) < 150, f"quick: the tip stays above the thumb ({min(gaps or [0]):.0f} to {max(gaps or [0]):.0f} px)")
    ok(not [x for s in kinds.values() for x in s if x.split()[0] in ("lap", "uc")], f"quick: a full weave reads as full {({k: sorted(v) for k, v in kinds.items()})}"); ok(not pg.errs, f"quick: no errors {pg.errs[:2]}"); ctx.close()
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
            if not lit and i == 4: T("touchMove", [ring[0], ring[1] + 22])  # the rod's on the steel: scratch it like a match (play/runrod.js scratched)
            if st["arc"] and not lit: lit = True; u = st["u"]
            if lit and st["ph"] != "weld": break
            if lit:
                u += st["v"] * .05; p = ev(f"(()=>{{const p=RUNROD.thumbAt({u});return p&&[p.x,p.y]}})()"); p and T("touchMove", p)
                if i % 5 == 0 and st["down"]: gaps.append(st["ty"] - st["tip"][1])
            if st["u"] > .16: break
        T("touchEnd", None); ok(lit and st["u"] > .15, f"{name}: a real finger on the ring lights the arc and runs {st['u']*100:.0f}% of the side"); g = 110 if h > w else 94
        ok(bool(gaps) and all(g * .8 < x < g * 1.25 for x in gaps), f"{name}: the tip rides above the finger ({min(gaps or [0]):.0f} to {max(gaps or [0]):.0f} px)"); ok(not st["f"] and not pg.errs, f"{name}: clean, no errors {st['f'][:2]} {pg.errs[:2]}"); ctx.close()
PACE_JS = """(secs=>{const R=RUNROD.RR,G=WELD.G,t0=G.t;let n=0,sag=0,kh=0;const u0=G.u;while(G.t-t0<secs&&WELD.arcOn()&&n++<400){tick(.025,1,false);sag=Math.max(sag,R.sag);kh=Math.max(kh,R.kh||0)}
 tick(1/120,1,true);const name=WELD.pass().name,i=Math.max(1,Math.round(G.u*WELD.N)-1),B=WELD.pass().beads[G.side-1],P=B.g.attributes.position,f=j=>{let z0=9,z1=-9,r=0,r0=9;for(let k=0;k<7;k++){const o=j*7+k,z=P.getZ(o),q=Math.hypot(P.getX(o),P.getY(o)-PY);z0=Math.min(z0,z);z1=Math.max(z1,z);r=Math.max(r,q);r0=Math.min(r0,q)}return[(z1-z0)*1000,(r-r0)*1000]};
 const[w,h]=f(i),C=CUTAWAY.section(WELD.phAt(G.side,i/WELD.N),null).L.find(l=>l.n===name);return{u0,u:G.u,arc:WELD.arcOn(),w,h,cr:C&&C.cr,q:C&&(name==='root'?C.q.w:C.q.h),pud:HOOD.M.pud.material.uniforms.uPw.value,rope:R.rope,wet:R.wet,sag,kh,drips:R.drips,splats:ARCSND.splats||0,snd:window.__snd&&[__snd.fast,__snd.wet],reps:G.repairs.length}})"""
def pace(b):
    from PIL import Image
    ctx, pg = page(b, 390, 844); ev = pg.evaluate; ev(BOTS); ev("(()=>{const s=ARCSND.set;ARCSND.set=p=>{window.__snd=p;s(p)}})()"); pg.locator("#uiTitle .uiB.main").tap(); got = {}; pics = {}; t0 = time.time(); drip = {}; cold = []; HOLD = lambda: ev("HOOD.real&&!WELD.arcOn()&&WELD.G.ph!=='weld'")
    plan = [("good", .22, "good", 1.5), ("fast", .30, "fast", 2.2), ("slow", .52, "slow", 0)]
    while time.time() - t0 < 420:
        j, arc, side, u, rt = ev("[tick(.05,4,false)&&WELDSIM.cur()||'film',WELD.arcOn()&&!(WELD.G.top>0),WELD.G.side,WELD.G.u,WELD.G.rodMax-WELD.G.rodT]")
        if j == "film" or cold: break
        if j == "cap" and "cap" in drip and not cold and u > .55 and HOLD():
            # the cooled bead in daylight: the cap you just ran, looked at square on where you went fast, right and slow
            for k in ("fast", "good", "slow"):
                a = got[("cap", k)]; u_ = (a["u0"] + 2 * a["u"]) / 3 if k != "slow" else drip["cap"]["u"] - .012
                d = ev("""u=>{const ph=WELD.phAt(1,u),n=WELD.toWD(new THREE.Vector3(Math.sin(ph),Math.cos(ph),0)),p=WELD.toW(new THREE.Vector3(Math.sin(ph)*PR,PY+Math.cos(ph)*PR,0)),t=WELD.toWD(new THREE.Vector3(Math.cos(ph),-Math.sin(ph),0)),c=cam.clone();c.up.copy(t).negate();c.position.copy(p).addScaledVector(n,.11);c.fov=34;c.aspect=.6;c.near=.01;c.layers.mask=cam.layers.mask;c.updateProjectionMatrix();c.lookAt(p);c.updateMatrixWorld();
                  const s=new THREE.Vector2();R.getSize(s);const q=R.getPixelRatio();R.setPixelRatio(1);R.setSize(480,800,false);const tm=R.toneMapping,ex=R.toneMappingExposure;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=.55;R.setRenderTarget(null);R.render(scene,c);const o=R.domElement.toDataURL();R.toneMapping=tm;R.toneMappingExposure=ex;R.setPixelRatio(q);R.setSize(s.x,s.y,false);return o}""", u_); cold.append(d)
        if j == "hot" and "hot" not in drip and arc and .83 < u < .95 and rt > 3 and ev("WELD.pass().name") == "hot": ev("RUNROD.RR.bot='slow';0"); drip[j] = ev(PACE_JS + "(2.4)"); ev("RUNROD.RR.bot='good';0"); continue
        if j not in ("root", "hot", "fill", "cap") or not arc or side != 1 or rt < 7: continue
        for k, u0, bot, secs in plan:
            if u < u0 or (j, k) in got or ev("WELD.pass().name") != j: continue
            ev(f"RUNROD.RR.bot='{bot}';0"); r = ev(PACE_JS + f"({secs or (1.4 if j in ('root', 'hot') else 1.9)})"); got[(j, k)] = r; print("  ", j, k, {a: round(r[a], 3) for a in ("u0", "u", "wet", "rope", "sag", "kh", "drips", "reps")}, ev("WELD.G.repairs.map(r=>(r.kind||'bt')+r.clock).join()"))
            ev("tick(1/60,2,true)&&0"); f = OUT / f"pace_{j}_{k}.png"; pg.screenshot(path=str(f)); pics[(j, k)] = f
            if k == "slow" and j in ("fill", "cap"): drip[j] = ev(PACE_JS + "(2.6)"); ev("tick(1/60,2,true)&&0"); pg.screenshot(path=str(OUT / f"pace_{j}_drip.png"))
            ev("RUNROD.RR.bot='good';0"); break
    ok(len(got) == 12 and len(drip) == 3, f"pace: every stretch run ({len(got)} of 12, {len(drip)} of 3 long ones)")
    for j in ("root", "hot", "fill", "cap"):
        g, f, s = (got.get((j, k)) for k in ("good", "fast", "slow"))
        if not (g and f and s): continue
        sh = lambda r: f"{r['w']:.1f} wide {r['h']:.1f} high"
        ok(f["w"] < g["w"] * .85 and s["w"] > g["w"] * (1.08 if j in ("root", "hot") else 1.03) and s["h"] > g["h"] * 1.2, f"pace: {j} bead, mm: fast {sh(f)}, right {sh(g)}, slow {sh(s)}")
        ok(f["pud"] < g["pud"] * .8 and s["pud"] > g["pud"] * 1.15, f"pace: {j} puddle: fast {f['pud']:.2f}, right {g['pud']:.2f}, slow {s['pud']:.2f}")
        ok(f["cr"] < g["cr"] < s["cr"], f"pace: {j} look inside agrees, crown mm: {f['cr']:.2f} {g['cr']:.2f} {s['cr']:.2f}")
        ok(f["snd"][0] > .8 and f["snd"][1] < .1 and max(g["snd"]) < .1 and s["snd"][1] > .5 and s["snd"][0] < .1, f"pace: {j} sound follows [thin, wet]: {[[round(x, 2) for x in r['snd']] for r in (f, g, s)]}"); ok(g["sag"] < .05 and g["drips"] == 0, f"pace: {j}: the right pace never sags")
    for j, r in drip.items(): ok(r["drips"] > 0 and r["splats"] > 0 and (j == "hot" or r["reps"] == 0), f"pace: {j}: keep dawdling and it sags and drips ({r['drips']} drips, {r['splats']} splats, {r['reps']} blow-throughs)")
    ok(not pg.errs, f"pace: no errors {pg.errs[:2]}"); sh = Image.new("RGB", (390 * 6, 844 * 2))
    for n, j in enumerate(("root", "hot", "fill", "cap")):
        for m, k in enumerate(("fast", "good", "slow")):
            if (j, k) in pics: i = n * 3 + m; sh.paste(Image.open(pics[(j, k)]).convert("RGB"), ((i % 6) * 390, (i // 6) * 844))
    sh.save(OUT / "pace.png")
    import base64, io; ok(len(cold) == 3, "pace: the cooled cap in daylight: feel/pace_cold.png"); sh = Image.new("RGB", (1440, 800))
    for i, d in enumerate(cold): sh.paste(Image.open(io.BytesIO(base64.b64decode(d.split(",")[1]))).convert("RGB"), (i * 480, 0))
    sh.save(OUT / "pace_cold.png"); ctx.close()
def bottom(b):
    for level in (opt.get("level") or "apprentice,journeyman").split(","):
        for bot in opt["bots"].split(",") if opt.get("bots") else ("good", "hotstay", "hotgo", "noup"):
            ctx, pg = page(b, 390, 844, level); ev = pg.evaluate; ev(BOTS); ev(f"RUNROD.bot('{bot}');window.__say=[];(()=>{{const s=PLAY.say;PLAY.say=(t,x)=>{{__say.push(t);return s(t,x)}}}})();0"); pg.locator("#uiTitle .uiB.main").tap()
            got = {}; t0 = time.time(); done = False; shot = False; lit = 0
            while time.time() - t0 < 280:
                r = ev("""(tick(.05,4,false),(()=>{const j=WELDSIM.cur()||'film',G=WELD.G,R=RUNROD.RR;if(G.ph!=='weld'&&G.ph!=='strike')R.bot='%s';if(!['root','hot','fill','cap'].includes(j)||!WELD.arcOn())return[j];
                  return[j,G.side,RUNROD.hrs(G.u),G.t,AMPS.amps-G.want,R.sag,R.drips,R.stk,R.sticks,G.repairs.length,G.faults.map(f=>f.kind+' '+f.clock+' '+f.why),R.k]})())""" % bot)
                if r[0] == "film": done = True; break
                if len(r) < 12: continue
                lit += .2; r[3] = lit  # seconds with the arc lit: a rod change in the middle doesn't count
                j, side, c, t, da, sag, dr, stk, sticks, rep, f, k = r; g = got.setdefault(j, dict(drips=0, sticks=0, f=[], first={}, at={}, down=set(), up=set(), stk=0, rep=0, k=0)); g["drips"] = max(g["drips"], dr); g["sag"] = max(g.get("sag", 0), sag); g["sticks"] = max(g["sticks"], sticks); g["f"] = f; g["rep"] = max(g["rep"], rep)
                if c > 4.5: g["at"].setdefault(side, t); g["down"].add(da); g["stk"] = max(g["stk"], stk); g["k"] = max(g["k"], k)
                if 1 < c < 3.5: g["up"].add(da)
                if dr and side == 1: g["first"].setdefault(side, t)
                if bot == "hotstay" and level == "apprentice" and j == "root" and sag > .5 and not shot: shot = True; ev("tick(1/60,2,true)&&0"); pg.screenshot(path=str(OUT / "bottom_sag.png"))
            tag = f"bottom: {level} {dict(good='called down 10', hotstay='left at the same amps', hotgo='same amps but sped up', noup='never called back up')[bot]}"; ok(done and len(got) == 4, f"{tag}: all four passes run")
            for j, g in got.items():
                secs = round(g["first"][1] - g["at"][1], 1) if 1 in g["first"] and 1 in g["at"] else None; print("  ", level, bot, j, "drips", g["drips"], "first after", secs, "s, amps off below", sorted(g["down"]), "up top", sorted(g["up"]), "hottest", round(g["k"], 2), "freeze", round(g["stk"], 2), g["f"][:3])
                if bot == "hotstay" and j == "root": ok(g["sag"] > (.05 if level == "apprentice" else .2) and g["drips"] <= (0 if level == "apprentice" else 2) and not g["rep"], f"{tag}: root sags first and drips rarely (Shad 17 Dec; an apprentice's pool is gentler, so it sags a little and never drips): sagged to {g['sag']:.2f}, {g['drips']} drips, no blow-through")
                elif bot == "hotstay": ok(g["drips"] > 0 and secs is not None and .8 < secs < 6 and not g["rep"], f"{tag}: {j} sags and drips ({g['drips']}, the first {secs} s past 4:30), no blow-through")
                elif bot == "noup": j == "root" and ok(g["sticks"] > 0, f"{tag}: the root runs cold up top on the second side, and the rod sticks ({g['sticks']})")
                else: ok(g["drips"] == 0 and not g["f"] and not g["rep"], f"{tag}: {j} holds, no faults {g['f'][:2]}")
                if bot == "good": ok(g["sticks"] == 0 and g["stk"] < .1 and -10 in g["down"] and 0 in g["up"], f"{tag}: {j} never starts to freeze down there, and it's called back up for the second side")
            said = ev("[__say.filter(x=>/underneath|Bottom's coming/.test(x)&&/to \\d/.test(x)).length,__say.filter(x=>/up top|for the top/.test(x)).length]"); ok(said[0] > 0 if level == "apprentice" and bot == "hotstay" else said[1] > 0 if level == "apprentice" and bot == "noup" else said == [0, 0] if level == "journeyman" else True, f"{tag}: {'the heads-up at 4 o’clock' if level == 'apprentice' else 'no heads-up'} {said}")
            ok(not pg.errs, f"{tag}: no errors {pg.errs[:2]}"); ctx.close()
def sound(b):
    import base64, wave, numpy as np
    ctx, pg = page(b, 390, 844); m = {}
    for k, fast, wet, sp in (("right", 0, 0, 0), ("fast", 1, 0, 0), ("slow", 0, 1, 0), ("drip", 0, .9, 1)):
        x = pg.evaluate("""async([f,w,sp])=>{const sr=44100,c=new OfflineAudioContext(1,sr*4,sr),g=c.createGain();g.gain.value=.25;g.connect(c.destination);const a=ARCSND.make(c,g);for(let t=0;t<4;t+=.05)a.set({on:true,kh:2,chill:0,lng:0,push:.12,fast:f,wet:w},t);if(sp)a.splat(2);
         const d=(await c.startRendering()).getChannelData(0),o=new Int16Array(d.length);for(let i=0;i<d.length;i++)o[i]=Math.max(-1,Math.min(1,d[i]))*32000;const u=new Uint8Array(o.buffer);let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s)}""", [fast, wet, sp])
        raw = base64.b64decode(x); w = wave.open(str(OUT / f"sound_{k}.wav"), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100); w.writeframes(raw); w.close()
        y = np.frombuffer(raw, "<i2").astype(float)[22050:] / 32000; X = abs(np.fft.rfft(y)) ** 2; fr = np.fft.rfftfreq(len(y), 1 / 44100); e = lambda a, z: X[(fr >= a) & (fr < z)].sum()
        m[k] = dict(rms=float(y.std()), low=float(e(150, 900) / e(80, 16000)), high=float(e(4000, 16000) / e(80, 16000)), mid=float((X * fr).sum() / X.sum()), top=float(abs(y).max()))
    print("  ", {k: {a: round(b, 3) for a, b in v.items()} for k, v in m.items()}); r, f, s = m["right"], m["fast"], m["slow"]
    ok(f["low"] < r["low"] * .45 and f["mid"] > r["mid"] * 1.15, f"sound: fast is thin and sharp (body {f['low']:.2f} against {r['low']:.2f}, pitch {f['mid']:.0f} against {r['mid']:.0f} Hz)")
    ok(s["low"] > r["low"] * 1.6 and s["mid"] < r["mid"] * .65, f"sound: slow is deep and wet (body {s['low']:.2f}, pitch {s['mid']:.0f} Hz)")
    ok(all(.5 < m[k]["rms"] / r["rms"] < 1.9 for k in m), f"sound: none of them a lot louder or quieter than the right pace {[round(m[k]['rms'] / r['rms'], 2) for k in m]}"); ok(not pg.errs, f"sound: no errors {pg.errs[:2]}"); ctx.close()
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist"])
    for k in ONLY: globals()[k](b)
    b.close()
print("FAILED" if fails else "ALL PASS", fails); sys.exit(bool(fails))
