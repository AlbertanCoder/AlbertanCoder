# Before and after pictures of the arms on the grinder (ROADMAP Chapter 0 step 6, floating arms while grinding). Plays the weld by
# itself (mode=weld) from the root grind (--at=rootgrind) or the hot pass brush (--at=brush1), the grind bot running your grinder, and
# grabs a frame as the wheel passes each clock: 12:30, 2, 3:30 and 5 on each half. Each frame is two pictures side by side: what you see
# (the game's own camera) and a camera in front of you, past the grinder, looking back at your arms and hands (the crew hidden for it). Prints each palm's distance to
# its grip (a hand on the grip is a few cm; more is a floating arm). --old=<commit> serves that commit's play/*.js and parts/*.js.
# --crew plays the crew game in the welder role with a bot welding, so the crew hand (your helper) grinds and brushes: the pictures and
# the palms are his, and the second picture looks at him.
# --trace also measures both palms every 0.1 s of game time all the way round and prints the worst per half hour of clock on each half
# (frames between the four pictures can hide a floating hand).
# --settle (with --crew): instead, a strip of 10 frames .15 s apart from one fixed camera as the crew hand sets the grinder on the pipe for
# his second half (it used to jump there from his hand, his hands catching up).
# --clocks=.85,1.2,5.45 picks the clocks (hours past 12 on each half, default .5,2,3.5,5); --tol=.1 how near the frame must be (default .25).
#   python -I tests/grind_shots.py <name> [--old=HEAD] [--at=rootgrind|brush1] [--crew] [--trace] [--settle] [--clocks=...] [--tol=...]
# Output: concepts/site/out/stills/<name>.jpg (not in git)
import sys, pathlib, threading, functools, http.server, socketserver, time, subprocess, io, json
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "tests")); import cdn_cache
A = sys.argv; NAME = A[1]
arg = lambda k, d: next((a[len(k) + 3:] for a in A if a.startswith("--" + k + "=")), d)
OLD = arg("old", None); AT = arg("at", "rootgrind"); CREW = "--crew" in A; TRACE = "--trace" in A; SETTLE = "--settle" in A; VP = (960, 540); worst = {}; offs = []
CLOCKS = [float(c) for c in arg("clocks", ".5,2,3.5,5").split(",")]; TOL = float(arg("tol", ".25"))
OUT = P / "concepts/site/out/stills"; OUT.mkdir(parents=True, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
srv = S(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
def old(route):
    u = route.request.url.split("/site/")[1].split("?")[0]; r = subprocess.run(["git", "show", f"{OLD}:./concepts/site/{u}"], cwd=str(P), capture_output=True)
    route.fulfill(status=200, content_type="application/javascript", body=r.stdout) if r.returncode == 0 else route.continue_()
# the grinder in your hands (found in the scene, so it works on old code too), your palms, and each palm's distance to its grip
MEASURE = """(()=>{let gr=null;scene.traverse(o=>{if(!gr&&o.visible&&o.userData&&o.userData.grips&&o.userData.grips.rear){let v=true,p=o;while(p){if(!p.visible)v=false;p=p.parent}if(v)gr=o}});
 const me=__WHO__;if(!gr||!me)return null;gr.updateMatrixWorld(true);me.root.updateMatrixWorld(true);const g=gr.userData.grips,B=me.bones,W=b=>b.getWorldPosition(new THREE.Vector3());
 const palm=k=>W(B['hand_'+k]).add(W(B['middle_01_'+k])).multiplyScalar(.5),gc=h=>gr.localToWorld(h.c.clone());
 const r=gc(g.rear),l=gc(g.side||g.rear),pr=palm('r'),pl=palm('l'),m=me.root.position,gp=gr.getWorldPosition(new THREE.Vector3()),f=v=>v.toArray().map(x=>+x.toFixed(3));
 return {r:+pr.distanceTo(r).toFixed(3),l:+pl.distanceTo(l).toFixed(3),me:f(m),gr:f(gp),shR:f(W(B.upperarm_r)),shL:f(W(B.upperarm_l)),handR:f(pr),gripR:f(r),handL:f(pl),gripL:f(l)}})()"""
tiles = []; rows = []
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist", "--mute-audio"]); ctx = b.new_context(viewport={"width": VP[0], "height": VP[1]}, device_scale_factor=1); cdn_cache.use(ctx)
    pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)[:300])); ev = pg.evaluate
    if OLD: pg.route("**/site/play/*.js*", old); pg.route("**/site/parts/*.js*", old)
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=5&shift=day&level=apprentice" + (f"&role=welder&at={AT}" if CREW else f"&mode=weld&at={AT}")); pg.wait_for_function("window.ready===true", timeout=300000)
    ev(("window.NO_OWN_RODS=1;" if CREW else "") + "window.NO_DEMO=1;AMPS.A.bot=1;__W.bot(1);RUNROD.bot('good');__HP.bot(1);0"); pg.locator("#uiTitle .uiB.main").click()
    t0 = time.time(); t1 = t0
    while time.time() - t0 < 600 and not ev("(()=>{tick(.05,3,false);return !!(__RG.G.on&&__RG.G.glide>=1||__RG.G.cw&&__RG.G.cw.st==='work')})()"):
        if time.time() - t1 > 30: t1 = time.time(); print(f"{t1 - t0:4.0f}s", ev("[WELDSIM.cur&&WELDSIM.cur(),__RG.G.on,__RG.G.mode,__RG.G.glide]"), flush=True)
    if not ev("!!(__RG.G.on||__RG.G.cw)"): print("the grind never started", errs[:2]); b.close(); sys.exit(1)
    if SETTLE:
        WHO = 'CREW_S.byId.helper'; gt = 0
        while gt < 200 and not ev("!!(__RG.G.cw&&__RG.G.cw.halves===1&&__RG.G.cw.st==='settle')"): ev("tick(1/30,3,false)&&0"); gt += .1
        if not ev("!!__RG.G.cw"): print("no second half", errs[:2]); b.close(); sys.exit(1)
        mes0 = ev(MEASURE.replace('__WHO__', WHO)); cam = None; fr = []
        for i in range(10):
            if i: ev("tick(.05,3,false)&&0")
            ev("tick(1/60,1,true)&&0"); mes = ev(MEASURE.replace('__WHO__', WHO))
            if cam is None:
                (mx, my, mz), (gx, gy, gz) = mes0["me"], (0, .87, -.05); sx = 1 if mx >= 0 else -1  # (aimed at the top of the joint, not the grinder: the same spot before and after)
                cam = (mx + sx * .45, 1.05, gz + 1.0, (mx + gx) / 2, (gy + .75) / 2, (mz + gz) / 2)
            ev("document.body.style.visibility='hidden';R.domElement.style.visibility='visible';0")
            ev(f"""(()=>{{const c=new THREE.PerspectiveCamera(50,{VP[0]}/{VP[1]},.05,60);c.position.set({cam[0]},{cam[1]},{cam[2]});c.lookAt({cam[3]},{cam[4]},{cam[5]});c.updateMatrixWorld();
              const W={WHO},hid=[];for(const o of [...Object.values(CREW_S.byId),PLAY.me].filter(Boolean))if(o!==W&&o.root.visible){{o.root.visible=false;hid.push(o.root)}}R.render(scene,c);hid.forEach(o=>o.visible=true);return 0}})()""")
            t = Image.open(io.BytesIO(pg.screenshot(type="png"))).resize((480, 270), Image.LANCZOS); ev("document.body.style.visibility='';0")
            st = ev("(()=>{const w=__RG.G.cw;return w?w.st:'-'})()"); d = ImageDraw.Draw(t); lab = f"{i * (.15 + 1 / 60):.2f} s {st}  palm to grip R {mes['r']*100:.0f} cm, L {mes['l']*100:.0f} cm" if mes else f"{i * (.15 + 1 / 60):.2f} s"
            d.rectangle((0, 0, 8 + 6 * len(lab), 18), fill=(0, 0, 0)); d.text((4, 3), lab, fill=(255, 255, 255)); fr.append(t); print(lab, flush=True)
        b.close(); sheet = Image.new("RGB", (480 * 5, 270 * 2))
        for i, t in enumerate(fr): sheet.paste(t, (480 * (i % 5), 270 * (i // 5)))
        sheet.save(OUT / f"{NAME}.jpg", quality=88); print(OUT / f"{NAME}.jpg", "| errors", errs[:2] or "none"); sys.exit(0)
    want = [(s, c) for s in (1, -1) for c in CLOCKS]; got = {}; gt = 0
    while (want or TRACE) and gt < 400 and ev("!!(__RG.G.on||__RG.G.cw)"):
        ev("tick(1/30,3,false)&&0"); gt += .1
        ph = ev("Math.atan2(Math.sin(__RG.G.ph),Math.cos(__RG.G.ph))"); s = 1 if ph >= 0 else -1; h = abs(ph) * 6 / 3.14159265
        if TRACE and (not CREW or ev("!!(__RG.G.cw&&__RG.G.cw.work)")):
            m = ev(MEASURE.replace('__WHO__', 'CREW_S.byId.helper' if CREW else 'PLAY.me'))
            if m:
                k = (s, round(h * 2) / 2); w = worst.get(k, (0, 0)); worst[k] = (max(w[0], m["r"]), max(w[1], m["l"]))
                if max(m["r"], m["l"]) > .1 and len(offs) < 60: offs.append((round(gt, 1), ev("(()=>{const w=__RG.G.cw;return w?w.st+' '+w.t.toFixed(2)+' half '+w.halves:(__RG.G.dir>0?'on':'off')})()"), round(h * (1 if s > 0 else -1), 2), m["r"], m["l"]) + ((m,) if "--full" in A else ()))
        hit = next((k for k in want if k[0] == s and abs(h - k[1]) < TOL), None) if not CREW or ev("!!(__RG.G.cw&&__RG.G.cw.work)") else None
        if not hit: continue
        want.remove(hit); ev("tick(1/60,1,true)&&0")
        mes = ev(MEASURE.replace('__WHO__', 'CREW_S.byId.helper' if CREW else 'PLAY.me')); rows.append((hit, round(h, 2), mes))
        ev("document.body.style.visibility='hidden';R.domElement.style.visibility='visible';0")
        a = Image.open(io.BytesIO(pg.screenshot(type="png"))).resize((480, 270), Image.LANCZOS)
        if mes:
            # in front of you, past the grinder along the pipe and out on your side, looking back at your chest, arms and hands
            (mx, my, mz), (gx, gy, gz) = mes["me"], mes["gr"]; sx = 1 if mx >= 0 else -1
            cx, cy, cz = mx + sx * .45, 1.05, gz + 1.0; lx, ly, lz = (mx + gx) / 2, (gy + .75) / 2, (mz + gz) / 2
            ev(f"""(()=>{{const c=new THREE.PerspectiveCamera(50,{VP[0]}/{VP[1]},.05,60);c.position.set({cx},{cy},{cz});c.lookAt({lx},{ly},{lz});c.updateMatrixWorld();
              const W=__WHO__,U=window.__ME_U,cut=U&&U.meCut.value,hd=W.bones.Head,hs=hd.scale.x,vis=W.root.visible;if(U&&W===PLAY.me)U.meCut.value=0;hd.scale.setScalar(1);W.root.visible=true;
              const hid=[];for(const o of [...Object.values(CREW_S.byId),PLAY.me].filter(Boolean))if(o!==W&&o.root.visible){{o.root.visible=false;hid.push(o.root)}}
              const M=window.__B&&__B.G&&__B.G.mats||[],op=M.map(m=>m.opacity);M.forEach(m=>m.opacity=1);/* (solid from out here: the see-through arm is for your own eye) */R.render(scene,c);M.forEach((m,i)=>m.opacity=op[i]);hid.forEach(o=>o.visible=true);if(U)U.meCut.value=cut;hd.scale.setScalar(hs);W.root.visible=vis;return 0}})()""".replace('__WHO__', 'CREW_S.byId.helper' if CREW else 'PLAY.me'))
            o = Image.open(io.BytesIO(pg.screenshot(type="png"))).resize((480, 270), Image.LANCZOS)
        else: o = Image.new("RGB", (480, 270))
        ev("document.body.style.visibility='';0")
        t = Image.new("RGB", (960, 270)); t.paste(a, (0, 0)); t.paste(o, (480, 0)); d = ImageDraw.Draw(t)
        lab = f"{'right' if hit[0] > 0 else 'left'} half, {h:.1f} h" + (f"  palm to grip R {mes['r']*100:.0f} cm, L {mes['l']*100:.0f} cm" if mes else "")
        d.rectangle((0, 0, 8 + 6 * len(lab), 18), fill=(0, 0, 0)); d.text((4, 3), lab, fill=(255, 255, 255)); tiles.append((CLOCKS.index(hit[1]) + (0 if hit[0] > 0 else len(CLOCKS)), t))
    b.close()
tiles.sort(key=lambda x: x[0]); cols = 2; n = len(tiles); sheet = Image.new("RGB", (960 * cols, 270 * ((n + cols - 1) // cols)))
for i, (_, t) in enumerate(tiles): sheet.paste(t, (960 * (i % cols), 270 * (i // cols)))
sheet.save(OUT / f"{NAME}.jpg", quality=88); print(OUT / f"{NAME}.jpg", "| frames", n, "| errors", errs[:2] or "none")
for hit, h, mes in rows: print(hit, h, json.dumps(mes))
if TRACE:
    print("moments a palm was over 10 cm off (game s, job state, clock with the left half minus, R m, L m):"); [print("  ", o) for o in offs]
    print("worst palm to grip, cm, by half and clock (R, L):")
    for k in sorted(worst): print(f"  {'right' if k[0] > 0 else 'left'} {k[1]:.1f} h: R {worst[k][0]*100:.0f}, L {worst[k][1]*100:.0f}" + ("   <- off" if max(worst[k]) > .08 else ""))
