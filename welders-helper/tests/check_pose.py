"""Griff's welding body, measured against how a real pipeliner holds himself (Shad's pose brief, 2026-12-11, and his 17 answers).
Plays the root and the hot pass (the test helper does your jobs) and measures Griff every frame.

  rod        drag angle in the travel plane (+ = drag: the stinger end leans the way he's going, the tip trails), 8..32 deg while the arc
             is on and never negative; side lean across the joint 10 deg at most
  grip       his palm on the stinger handle: within 3 cm of the handle, between the jaws and the lead end; wrist bent 60 deg at most
  elbow      folds 145 deg at most, on its own hinge (off-hinge 35 deg at most)
  free hand  Shad's photos (12 Dec): his left glove braced on the pipe beside the joint at every clock (palm within 3 cm of the pipe, or of
             the clamp's ring when a clamp is on, and within 25 cm of the joint along the pipe)
  hood dist  the hood comes down over the arc: its nearest point 20 to 35 cm from the arc while welding
  stance     one per rod, picked when the rod starts: the one whose reach covers most of where it will run (stand 12 to 3:30, squat 2:30 to 4:45, kneel 3:30 to 6:20): Shad's stand (11-1), squat (2-4), one knee down (5-6) as reaches;
             no change while the arc is on; kneeling, the knee joint within 6 cm of the cardboard (the knee rests on the top of the shin, about 5 cm below the joint)
  hood       down whenever the arc is on; up again within 1 s of it going off (the strike's nod excepted)
  facing     his face within 45 deg of the arc while welding
  pops       no stinger, hand, elbow or head jump over 6 cm in a frame (his walking taken out); no jump of his whole body over 25 cm
  fade       no screen fade (the side change is walked, in view)
  pipe       no hand, forearm, head, chest, hood shell, thigh or shin inside the pipe

Usage (from welders-helper/): python -I tests/check_pose.py [--label=after] [--jobs=root,hot] [--photos] [--look=0|1] [--clamp=notack: the root with the no-tack clamp on] [--role=welder: you're Griff, the root run by the thumb bot (play/runrod.js); --nothumb: his own travel; --lens=0: the over-the-shoulder view, not through the hood]
  -> concepts/site/out/pose_check/<label>.json (+ photos at the top, side and bottom: front, side and hands views, with --photos)
Exit code 1 if any mark is missed."""
import pathlib, threading, functools, http.server, socketserver, sys, json, math, time
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import cdn_cache
ARGS = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
LABEL = ARGS.get("label", "after"); JOBS = (ARGS.get("jobs") or "root,hot").split(","); PHOTOS = "photos" in ARGS
root = pathlib.Path(__file__).resolve().parent.parent / "concepts"; OUT = root / "site" / "out" / "pose_check"; OUT.mkdir(parents=True, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.ThreadingTCPServer.daemon_threads = True; srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(root))); threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=3&shift=day" + (f"&look={ARGS['look']}" if ARGS.get("look") else "") + ("&clamp=notack" if ARGS.get("clamp") == "notack" else "") + ("&role=welder" if ARGS.get("role") == "welder" else "")  # --look=0 realistic, 1 comic (the game's default)
# one sample: everything measured on Griff this frame
M = r"""(()=>{const T=THREE,V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),Qt=()=>new T.Quaternion(),D=180/Math.PI,G=__W.G,g=CREW_S.byId.griff,B=g.bones,wp=b=>b.getWorldPosition(V()),wq=b=>b.getWorldQuaternion(Qt());
 const hS=B.Head.scale.x;if(hS!==1){B.Head.scale.setScalar(1);g.root.updateMatrixWorld(true)}/* through the hood (welder role) his head is shrunk out of the camera's way, hood and all: measured at full size */
 const sk=g.body.skeleton;if(!g._bind){g._bind={};sk.bones.forEach((b,i)=>{const p=V(),q=Qt(),s=V();new T.Matrix4().copy(sk.boneInverses[i]).invert().decompose(p,q,s);g._bind[b.name]={p,q}})}const bd=g._bind;
 const s=G.side===1?1:-1,ph=WELD.phAt(G.side,G.u),n=V(Math.sin(ph),Math.cos(ph),0),tv=V(Math.cos(ph),-Math.sin(ph),0).multiplyScalar(s),tip=WELD.arcPoint(V()),ST=__W.sting(),jaw=ST.position.clone();
 const rod=(G.tipD&&G.tipD.lengthSq()>.5?G.tipD.clone():jaw.clone().sub(tip)).normalize()/* a bent rod: the tip piece, the part in the joint */,drag=Math.atan2(rod.dot(tv),rod.dot(n))*D,lean=Math.asin(Math.max(-1,Math.min(1,rod.z)))*D;
 const sd=V(0,0,1).applyQuaternion(ST.quaternion),palm=(k)=>wp(B['hand_'+k]).add(wp(B['middle_01_'+k])).multiplyScalar(.5),pr=palm('r'),pl=palm('l'),rel=pr.clone().sub(jaw),along=rel.dot(sd),perp=rel.clone().addScaledVector(sd,-along).length();
 const pd=p=>Math.hypot(p.x,p.y-PY)-PR,seg=(p,a,b)=>{const ab=b.clone().sub(a),t=Math.max(0,Math.min(1,p.clone().sub(a).dot(ab)/(ab.lengthSq()||1)));return a.clone().addScaledVector(ab,t).distanceTo(p)};
 const up0=bd.Head.p.clone().sub(bd.pelvis.p).normalize(),fw0=bd.ball_l.p.clone().sub(bd.foot_l.p).add(bd.ball_r.p.clone().sub(bd.foot_r.p));fw0.addScaledVector(up0,-fw0.dot(up0)).normalize();
 const toWorld=(v,bn)=>v.clone().applyQuaternion(bd[bn].q.clone().invert()).applyQuaternion(wq(B[bn]));
 const el={},wr={};for(const k of['l','r']){const A=wp(B['upperarm_'+k]),K=wp(B['lowerarm_'+k]),C=wp(B['hand_'+k]),u=K.clone().sub(A),f=C.clone().sub(K),bend=u.angleTo(f)*D;
  const ub=bd['lowerarm_'+k].p.clone().sub(bd['upperarm_'+k].p).normalize(),hw=toWorld(V().crossVectors(ub,fw0).normalize(),'upperarm_'+k),nn=V().crossVectors(u,f);
  el[k]=[Math.round(bend),bend<20||nn.lengthSq()<1e-12?0:Math.round(hw.angleTo(nn.normalize())*D)];
  const Mi=wp(B['middle_01_'+k]),b0=bd['hand_'+k].p.clone().sub(bd['lowerarm_'+k].p).angleTo(bd['middle_01_'+k].p.clone().sub(bd['hand_'+k].p));wr[k]=Math.round(Math.abs(C.clone().sub(K).angleTo(Mi.clone().sub(C))-b0)*D)}
 const face=V(0,0,1).applyQuaternion(wq(g.sock.Head)),H=wp(B.Head),look=Math.acos(Math.max(-1,Math.min(1,face.dot(tip.clone().sub(H).normalize()))))*D;
 const inP=['hand_l','hand_r','Head','spine_03'].filter(k=>{const p=wp(B[k]);return Math.abs(p.z)<6&&pd(p)<-.01});let hg=null,ha=null;
 const F=window.__F,CLp=F&&F.G.placed&&F.clamp&&F.clamp()?F.clamp().position:null;let ring=null;if(CLp){const rr=Math.hypot(pl.x-CLp.x,pl.y-CLp.y),RO=PR+.0145+.045;ring=9;for(const zr of[-.07,.07]){const dz=Math.abs(pl.z-(CLp.z+zr));ring=Math.min(ring,Math.hypot(Math.max(0,dz-.006),Math.max(0,rr-RO-.012)))}ring=+ring.toFixed(3)}if(g.hoodG){const hs=g.hoodG.children[0],m=hs&&hs.children[0];if(m&&m.geometry){m.updateMatrixWorld(true);const ps=m.geometry.attributes.position,q=new THREE.Vector3();for(let i=0;i<ps.count;i+=3){q.fromBufferAttribute(ps,i).applyMatrix4(m.matrixWorld);if(Math.abs(q.z)<6){const d=pd(q);if(hg==null||d<hg)hg=d;const da=q.distanceTo(tip);if(ha==null||da<ha)ha=da}}if(hg!=null&&hg<-.005)inP.push('hood')}}
 for(const k of['l','r']){const p=wp(B['lowerarm_'+k]).add(wp(B['hand_'+k])).multiplyScalar(.5);if(Math.abs(p.z)<6&&pd(p)<-.01)inP.push('forearm_'+k)}
 for(const k of['l','r'])for(const[n,a,b]of[['thigh',B['thigh_'+k],B['calf_'+k]],['shin',B['calf_'+k],B['foot_'+k]]]){const A=wp(a),C=wp(b);for(let i=1;i<=3;i++){const p=A.clone().lerp(C,i/4);if(Math.abs(p.z)<6&&pd(p)<-.01){inP.push(n+'_'+k);break}}}/* step 5: his legs, climbing over */
 const knee=Math.min(wp(B.calf_l).y,wp(B.calf_r).y),cb=window.__CB?__CB():null;
 if(hS!==1){B.Head.scale.setScalar(hS);g.root.updateMatrixWorld(true)}
 return{ph:G.ph,side:G.side,u:+G.u.toFixed(3),clock:WELD.clockOf(ph),deg:Math.round(((ph*D)%360+360)%360),arc:WELD.arcOn(),drag:Math.round(drag),lean:Math.round(lean),
  grip:{perp:+(perp-.015).toFixed(3),along:+along.toFixed(3)},wrist:wr.r,wristL:wr.l,elbow:el.r,elbowL:el.l,
  free:{go:g.drv&&g.drv.hands.l.s?+g.drv.hands.l.s.distanceTo(g.drv.hands.l.t).toFixed(3):0,pipe:+(pd(pl)-.012).toFixed(3),arm:+(seg(pl,wp(B.lowerarm_r),wp(B.hand_r))-.04).toFixed(3)},mode:g.drv?g.drv.mode:null,hood:g.hoodA!=null?+g.hoodA.toFixed(2):0,
  look:Math.round(look),inPipe:inP,hoodArc:ha!=null?+ha.toFixed(3):null,ring,freeZ:+Math.abs(pl.z-(CLp?CLp.z:0)).toFixed(3),knee:+knee.toFixed(3),cb:cb!=null?+cb.toFixed(3):null,hoodGap:hg!=null?+hg.toFixed(3):null}})()"""
# every frame: the worst jump since the last frame, with his whole-body move taken out
POP = r"""(()=>{const g=CREW_S.byId.griff,B=g.bones,V=()=>new THREE.Vector3(),ks=['hand_r','hand_l','Head','lowerarm_r','lowerarm_l'],r=g.root.position.clone();
 const cur=Object.fromEntries(ks.map(k=>[k,B[k].getWorldPosition(V())]));const st=__W.sting().position.clone();const L=window.__pp;window.__pp={cur,r,st};
 const fd=document.getElementById('wfade'),fo=fd?+getComputedStyle(fd).opacity:0;if(!L)return{d:0,k:'',walk:false,jump:0,fade:fo};
 const dr=r.distanceTo(L.r);let worst=['',0];for(const k of ks){const d=cur[k].distanceTo(L.cur[k])-dr;if(d>worst[1])worst=[k,d]}const ds=st.distanceTo(L.st)-dr;if(__W.sting().visible&&ds>worst[1])worst=['stinger',ds];
 return{k:worst[0],d:+worst[1].toFixed(3),walk:dr>.004||(g.drv&&g.drv.path&&g.drv.path.length>0),jump:+dr.toFixed(3),fade:+fo.toFixed(2),ph:__W.G.ph,side:__W.G.side,u:+__W.G.u.toFixed(3)}})()"""
SHOTS = {"top": .35, "side": 1.6, "bottom": 2.8}  # joint angle from 12 o'clock (rad), on the way down: where the photos are taken
def photos(pg, E, tag):
    g = E("(()=>{const g=CREW_S.byId.griff,c=g.bones.spine_03.getWorldPosition(new THREE.Vector3()),t=WELD.arcPoint(new THREE.Vector3()),h=g.bones.hand_r.getWorldPosition(new THREE.Vector3());return{c:c.toArray(),t:t.toArray(),h:h.toArray()}})()")
    c, t, h = g["c"], g["t"], g["h"]; m = [(c[i] + t[i]) / 2 for i in range(3)]
    dx, dz = t[0] - c[0], t[2] - c[2]; l = math.hypot(dx, dz) or 1; dx, dz = dx / l, dz / l
    views = {"front": ([m[0] + dx * 1.9, max(.45, m[1] + .35), m[2] + dz * 1.9], m), "side": ([m[0] - dz * 1.9, max(.45, m[1] + .25), m[2] + dx * 1.9], m),
             "hands": ([h[0] - dz * .75 + dx * .25, h[1] + .25, h[2] + dx * .75 + dz * .25], h)}
    for name, (p, look) in views.items():
        E(f"CREW_S.byId.griff.bones.Head.scale.setScalar(1);document.body.style.visibility='hidden';R.domElement.style.visibility='visible';cam.fov=50;cam.updateProjectionMatrix();cam.position.set({p[0]},{p[1]},{p[2]});cam.lookAt({look[0]},{look[1]},{look[2]});cam.updateMatrixWorld();R.render(scene,cam)")
        pg.screenshot(path=str(OUT / f"{LABEL}_{tag}_{name}.png"))
    E("document.body.style.visibility='';R.domElement.style.visibility=''")
lock = root / "site" / "out" / ".render.lock"
while True:
    try: lock.mkdir(); break
    except FileExistsError:
        if time.time() - lock.stat().st_mtime > 900: lock.rmdir()
        else: time.sleep(2)
res = {"samples": {}, "pops": [], "errors": {}}
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        for job in JOBS:
            ctx = b.new_context(viewport={"width": 700, "height": 700}); cdn_cache.use(ctx); pg = ctx.new_page(); errs = []
            pg.on("console", lambda m: m.type == "error" and errs.append(m.text)); pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(BASE + f"&at={job}"); pg.wait_for_function("window.ready===true", timeout=300000); E = pg.evaluate
            pg.locator("#uiTitle .uiB.main").click(); E("tick(.05,40,false)&&0")
            if ARGS.get("role") == "welder" and job == "root": E("__W.bot(1);" + ("RUNROD.active=()=>false;" if "nothumb" in ARGS else "") + "__W.enter()" + (";__W.G.lens=false" if ARGS.get("lens") == "0" else "")); E("tick(.05,20,false)&&0")  # the thumb bot runs the rod (--nothumb: Griff's own travel, for a baseline)
            elif job == "root": E("__P.put(.85,-.55,Math.PI/2)"); E("tick(.05,40,false)&&0"); E("__P.act()"); E("tick(.05,20,false)&&0"); E("__W.G.bot=1")
            else: E("__P.put(.85,-.55,Math.PI/2)"); E("tick(.05,40,false)&&0"); E("AMPS.amps=180;__HP.H.ph='ready';__HP.start()"); E("tick(.05,20,false)&&0"); E("__HP.bot(1)")
            took, rows, rod, last = set(), [], 0, None
            for f in range(14000):
                E("tick(.05,1,false)&&0"); pp = E(POP); ph = pp.get("ph")
                if ph == "strike" and last != "strike": rod += 1
                last = ph
                if ph and ph not in ("idle", "done"):
                    if (pp["d"] > .06 and not pp["walk"]) or pp["jump"] > .25 or pp["fade"] > .01: res["pops"].append(dict(pp, job=job))
                    if f % 2 == 0: r = E(M); r["rod"] = rod; r["f"] = f; rows.append(r)
                if ph == "weld" and PHOTOS:
                    deg = E("WELD.phAt(__W.G.side,__W.G.u)")
                    for name, a in SHOTS.items():
                        key = (E("__W.G.side"), name)
                        if key not in took and abs(deg) >= a and (job == "root" or key[0] == 1):
                            took.add(key); E("tick(.05,1,true)&&0"); photos(pg, E, f"{job}_s{key[0]}_{name}")
                if E(f"!!PLAY.job.{job}"): break
            res["samples"][job] = rows; res["errors"][job] = errs; pg.close()
        b.close()
finally:
    lock.rmdir(); srv.shutdown()

# ---- marks
REACH = {"stand": (0, 3.5), "squat": (2.5, 4.75), "kneel": (3.5, 6.3)}  # Shad's Q3 (stand 11-1, squat 2-4, one knee 5-6) as reaches
def mclock(side, u): return abs((-.07 + u * (math.pi + .14)) if side == 1 else (.07 - u * (math.pi + .14))) / (2 * math.pi) * 12
def fits(side, u0, u1):  # the stance whose reach covers the most of where the rod ran (side 2 mirrored onto 12 to 6)
    a, b = mclock(side, u0), mclock(side, u1); best, bv = "stand", -1
    for n in ("stand", "squat", "kneel"):
        v = min(b, REACH[n][1]) - max(a, REACH[n][0])
        if v > bv + 1e-6: best, bv = n, v
    return best
def region(clock):  # side 2 mirrors side 1: 11 -> 1, 10..8 -> 2..4, 7 -> 5
    c = clock % 12; c = 12 - c if c > 6 else c; return "stand" if c in (0, 1) else "squat" if c in (2, 3, 4) else "kneel"
MODE = {"idle": "stand", "crouch": "squat", "kneel": "kneel"}
fails = {}
def miss(kind, r, why):
    fails.setdefault(kind, []).append(f"{r.get('job','')} s{r['side']} {r['clock']}h u{r['u']} {r['ph']}: {why}")
for job, rows in res["samples"].items():
    off = 0.0
    for i, r in enumerate(rows):
        r["job"] = job; welding = r["ph"] == "weld" and r["arc"]
        off = 0.0 if r["arc"] else off + .1
        if welding:
            if not (8 <= r["drag"] <= 32): miss("rod drag", r, f"{r['drag']} deg")
            if abs(r["lean"]) > 10: miss("rod side lean", r, f"{r['lean']} deg")
            if r["grip"]["perp"] > .03 or not (.04 <= r["grip"]["along"] <= .24): miss("grip", r, f"palm {r['grip']['perp']*100:.0f} cm off the handle, {r['grip']['along']*100:.0f} cm along")
            if r["wrist"] > 60: miss("wrist", r, f"{r['wrist']} deg")
            if r["elbow"][0] > 145 or r["elbow"][1] > 35: miss("elbow", r, f"bend {r['elbow'][0]}, off its hinge {r['elbow'][1]}")
            st = MODE.get(r["mode"], r["mode"])
            brace = min(r["free"]["pipe"], r["ring"] if r.get("ring") is not None else 9)  # Shad's photos: braced on the pipe (or the clamp ring) at every clock
            if r["free"].get("go", 0) > .03: pass  # gliding to its new hold (a miss again if it never gets there)
            elif brace > .03: miss("free hand", r, f"{st}, palm {brace*100:.0f} cm off the pipe{' and ring' if r.get('ring') is not None else ''}")
            elif r.get("freeZ", 0) > .25: miss("free hand", r, f"{st}, palm {r['freeZ']*100:.0f} cm along the pipe from the joint")
            if r.get("hoodArc") is not None and not (.20 <= r["hoodArc"] <= .35): miss("hood distance", r, f"{st}, hood {r['hoodArc']*100:.0f} cm from the arc")
            if st == "kneel" and (r["cb"] is None or r["knee"] - r["cb"] > .06): miss("kneel", r, f"knee {r['knee']*100:.0f} cm up, cardboard {r['cb']}")
            if r["hood"] > .1: miss("hood", r, f"up ({r['hood']}) with the arc on")
            if r["look"] > 45: miss("facing", r, f"face {r['look']} deg off the arc")
        elif off > 1.0 and r["ph"] != "strike" and r["hood"] < .9: miss("hood", r, f"still down ({r['hood']}) {off:.1f} s after the arc went off")
        if r["inPipe"]: miss("inside the pipe", r, ",".join(r["inPipe"]))
    by = {}
    for r in rows:
        if r["ph"] == "weld" and r["arc"]: by.setdefault((r["side"], r["rod"]), []).append(r)
    for (sd, rd), rs in by.items():
        modes = sorted(set(MODE.get(x["mode"], x["mode"]) for x in rs)); want = fits(rs[0]["side"], rs[0]["u"], rs[-1]["u"])
        if len(modes) > 1: miss("stance", rs[0], f"rod {rd} changed stance under the arc: {modes}")
        elif modes[0] != want: miss("stance", rs[len(rs) // 2], f"rod {rd} ({rs[0]['clock']}h to {rs[-1]['clock']}h) {modes[0]}, wants {want}")
for pp in res["pops"]:
    kind = "fade" if pp["fade"] > .01 else "whole-body jump" if pp["jump"] > .25 else "pop"
    fails.setdefault(kind, []).append(f"{pp['job']} s{pp['side']} u{pp['u']} {pp['ph']}: {pp['k']} {pp['d']*100:.0f} cm, body {pp['jump']*100:.0f} cm, fade {pp['fade']}")
for job, e in res["errors"].items():
    if e: fails.setdefault("console errors", []).extend(f"{job}: {x}" for x in e[:5])
res["fails"] = {k: len(v) for k, v in fails.items()}
(OUT / f"{LABEL}.json").write_text(json.dumps(res, indent=1))
# read-out: one line per side and clock
for job, rows in res["samples"].items():
    w = [r for r in rows if r["ph"] == "weld" and r["arc"]]; print(f"== {job}: {len(rows)} samples, {len(w)} under the arc")
    by = {}
    for r in w: by.setdefault((r["side"], r["clock"]), []).append(r)
    for (sd, c), rs in sorted(by.items()):
        rg = lambda f: f"{min(f(x) for x in rs)}..{max(f(x) for x in rs)}"
        print(f" s{sd} {c:>2}h drag {rg(lambda x: x['drag']):>9} lean {rg(lambda x: x['lean']):>7} grip {max(x['grip']['perp'] for x in rs)*100:3.0f}cm wrist {max(x['wrist'] for x in rs):3}"
              f" elbow {max(x['elbow'][0] for x in rs):3}/{max(x['elbow'][1] for x in rs):2} face {rg(lambda x: x['look']):>7} hood {rg(lambda x: round((x.get('hoodArc') or 0)*100)):>7}cm"
              f" brace {max(min(x['free']['pipe'], x['ring'] if x.get('ring') is not None else 9) for x in rs)*100:3.0f}cm z{max(x.get('freeZ', 0) for x in rs)*100:3.0f} stance {sorted(set(MODE.get(x['mode'], x['mode']) for x in rs))}")
print()
for k, v in fails.items(): print(f"MISS {k}: {len(v)}  e.g. {v[0]}")
print(("PASS" if not fails else "FAIL") + f": {LABEL} -> {OUT / (LABEL + '.json')}")
sys.exit(1 if fails else 0)
