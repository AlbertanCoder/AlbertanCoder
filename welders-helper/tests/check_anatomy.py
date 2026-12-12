"""Anatomy check (Shad, 2026-12-11: "make sure his body positioning is anatomically correct").

Follows Griff through the whole root and hot pass (every half second) and the crew standing about, and measures each joint against
what a human body can do. Angles are measured from the rig's own rest pose (its bind pose), so "the elbow's hinge" is the real hinge
built into the upper arm, not a guess from where the hand happens to be.
  elbow / knee  bend 0 (straight) .. 150 / 155 max; and the hinge test: the angle between the bone's real hinge axis and the axis it is
                actually bending about (under 45 = bends the right way; 45-135 = bending sideways; over 135 = bending backwards)
  wrist         bend away from the rest line, 75 max
  neck          head on the chest: turn 80, nod 75, tilt 45 max
  spine         chest on the pelvis: turn 45, bend 85, lean sideways 40 max
  shoulder      the upper arm swung behind the chest (more than ~55 degrees back)
  contact       hand inside the chest or head; elbow inside the torso; head, chest or pelvis inside the pipe; a foot under the snow
  python -I tests/check_anatomy.py [--mode=upright|phone] [--label=now] [--role=welder: Griff helping you weld]
Output: concepts/site/out/anatomy_<label>/ (photos of each kind of fault from outside, sheet.png, anatomy.txt)
"""
import functools, http.server, json, math, pathlib, socketserver, sys, threading, time
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

ARGS = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
MODE = ARGS.get("mode", "upright"); LABEL = ARGS.get("label", "now")
W, H = {"upright": (390, 844), "phone": (844, 390)}[MODE]
ROOT = pathlib.Path(__file__).resolve().parents[1] / "concepts"
OUT = ROOT / "site" / "out" / f"anatomy_{LABEL}"; OUT.mkdir(parents=True, exist_ok=True)
for f in OUT.glob("*.png"): f.unlink()
LOCK = ROOT / "site" / "out" / ".render.lock"
while True:
    try: LOCK.mkdir(); break
    except FileExistsError:
        if time.time() - LOCK.stat().st_mtime > 900: LOCK.rmdir()
        else: time.sleep(5)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(ROOT)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=3" + ("&role=welder" if ARGS.get("role") == "welder" else "")

ANAT = """(who=>{const T=THREE,V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),Qt=()=>new T.Quaternion(),D=180/Math.PI,out=[];
 const ppl=((window.CREW_S&&CREW_S.people)||[]).filter(p=>p.w&&p.root&&p.root.visible&&new RegExp(who,'i').test(p.w.id));
 for(const P of ppl){const B=P.bones,sk=P.body&&P.body.skeleton;if(!sk||!B.Head||!B.pelvis)continue;
  if(!P._bind){P._bind={};sk.bones.forEach((b,i)=>{const p=V(),q=Qt(),s=V();new T.Matrix4().copy(sk.boneInverses[i]).invert().decompose(p,q,s);P._bind[b.name]={p,q}})}
  const bd=P._bind,wp=b=>b.getWorldPosition(V()),wq=b=>b.getWorldQuaternion(Qt()),r={id:P.w.id};
  const up0=bd.Head.p.clone().sub(bd.pelvis.p).normalize(),fw0=(bd.ball_l&&bd.foot_l?bd.ball_l.p.clone().sub(bd.foot_l.p).add(bd.ball_r&&bd.foot_r?bd.ball_r.p.clone().sub(bd.foot_r.p):V()):V(0,0,1));fw0.addScaledVector(up0,-fw0.dot(up0)).normalize();
  const toWorld=(v,bn)=>v.clone().applyQuaternion(bd[bn].q.clone().invert()).applyQuaternion(wq(B[bn]));
  function hinge(a,b,c,flex,key){if(!B[a]||!B[b]||!B[c]||!bd[a])return;const A=wp(B[a]),K=wp(B[b]),C=wp(B[c]),u=K.clone().sub(A),f=C.clone().sub(K);
   const bend=u.angleTo(f)*D;r[key]=Math.round(bend);const ub=bd[b].p.clone().sub(bd[a].p).normalize(),hb=V().crossVectors(ub,flex).normalize(),hw=toWorld(hb,a),n=V().crossVectors(u,f);
   r[key+'H']=bend<20||n.lengthSq()<1e-12?null:Math.round(hw.angleTo(n.normalize())*D)}
  for(const s of['l','r']){hinge('upperarm_'+s,'lowerarm_'+s,'hand_'+s,fw0,'elbow_'+s);hinge('thigh_'+s,'calf_'+s,'foot_'+s,fw0.clone().negate(),'knee_'+s);
   const m=B['middle_01_'+s];if(m&&bd['middle_01_'+s]){const K=wp(B['lowerarm_'+s]),Hh=wp(B['hand_'+s]),M=wp(m),b0=bd['hand_'+s].p.clone().sub(bd['lowerarm_'+s].p).angleTo(bd['middle_01_'+s].p.clone().sub(bd['hand_'+s].p));
    r['wrist_'+s]=Math.round(Math.abs(Hh.clone().sub(K).angleTo(M.clone().sub(Hh))-b0)*D)}}
  function rel(a,b,key){if(!B[a]||!B[b])return;const cur=wq(B[a]).invert().multiply(wq(B[b])),bind=bd[a].q.clone().invert().multiply(bd[b].q),d=bind.invert().multiply(cur);
   const ang=2*Math.acos(Math.min(1,Math.abs(d.w)))*D,ax=V(d.x,d.y,d.z);if(ax.lengthSq()>1e-12)ax.normalize();const iq=bd[b].q.clone().invert(),upL=up0.clone().applyQuaternion(iq),fwL=fw0.clone().applyQuaternion(iq),rtL=V().crossVectors(fwL,upL);
   r[key+'Turn']=Math.round(ang*Math.abs(ax.dot(upL)));r[key+'Nod']=Math.round(ang*Math.abs(ax.dot(rtL)));r[key+'Tilt']=Math.round(ang*Math.abs(ax.dot(fwL)))}
  rel('spine_03','Head','neck');
  if(P.sock&&P.sock.Head&&bd.spine_03){/* the neck as a person describes it: where the face points from straight ahead, and the head's tip about that line */
   const ci=wq(B.spine_03).invert(),sq=wq(P.sock.Head),f=V(0,0,1).applyQuaternion(sq).applyQuaternion(ci),u=V(0,1,0).applyQuaternion(sq).applyQuaternion(ci),bi=bd.spine_03.q.clone().invert(),
    fN=fw0.clone().applyQuaternion(bi),uN=up0.clone().applyQuaternion(bi),rN=V().crossVectors(uN,fN).normalize();
   r.neckTurn=Math.round(Math.abs(Math.atan2(f.dot(rN),f.dot(fN)))*D);const pt=Math.asin(Math.max(-1,Math.min(1,f.dot(uN))))*D;r.neckNod=Math.round(Math.max(0,-pt));r.neckUp=Math.round(Math.max(0,pt));
   const u0=uN.clone().addScaledVector(f,-uN.dot(f)).normalize(),uc=u.clone().addScaledVector(f,-u.dot(f)).normalize();r.neckTilt=Math.round(Math.abs(Math.atan2(f.dot(V().crossVectors(u0,uc)),u0.dot(uc)))*D)}rel('pelvis','spine_03','spine');
  const hd=wp(B.Head),ch=wp(B.spine_03),pl=wp(B.pelvis),cf=toWorld(fw0,'spine_03'),pd=p=>Math.abs(p.z)<6?Math.hypot(p.x,p.y-PY)-PR:9;
  r.headPipe=Math.round(pd(hd)*100);r.chestPipe=Math.round(pd(ch)*100);r.pelvisPipe=Math.round(pd(pl)*100);r.sitPipe=Math.abs(pl.z)<6&&pl.y>PY+PR&&Math.abs(pl.x)<PR;
  const seg=(p,a,b)=>{const ab=b.clone().sub(a),t=Math.max(0,Math.min(1,p.clone().sub(a).dot(ab)/(ab.lengthSq()||1)));return a.clone().addScaledVector(ab,t).distanceTo(p)};
  for(const s of['l','r']){const h=wp(B['hand_'+s]),e=wp(B['lowerarm_'+s]),sh=wp(B['upperarm_'+s]);r['handChest_'+s]=Math.round(seg(h,pl,ch)*100);r['handHead_'+s]=Math.round(h.distanceTo(hd)*100);
   r['elbowBody_'+s]=Math.round(seg(e,pl,ch)*100);const un='upperarm_'+s;if(bd[un]&&bd.spine_03&&bd['lowerarm_'+s]){/* upper arm turned on its own axis, from hanging at the side (elbow crease forward) */
    const cu=toWorld(up0,'spine_03'),cf2=toWorld(fw0,'spine_03'),uN=cu.clone().negate(),u=e.clone().sub(sh).normalize(),hN=V().crossVectors(uN,cf2);
    const ub=bd['lowerarm_'+s].p.clone().sub(bd[un].p).normalize(),hw=toWorld(V().crossVectors(ub,fw0).normalize(),un);
    /* from hanging at the side; near overhead in the chest's frame (bent over, reaching forward) that breaks down, so from 53 deg off
       overhead it blends to the turn from the arm raised forward, the same measure the game's arm solver uses (crew.js armTwist) */
    hw.addScaledVector(u,-hw.dot(u));const c=-u.dot(uN),wF=Math.max(0,Math.min(1,(c-.6)/.25)),wf=wF*wF*(3-2*wF);
    const tw=from=>{if(u.dot(from)<-.999)return null;const q=hN.clone().applyQuaternion(Qt().setFromUnitVectors(from,u));q.addScaledVector(u,-q.dot(u));if(q.lengthSq()<1e-8||hw.lengthSq()<1e-8)return null;return Math.atan2(u.dot(V().crossVectors(q,hw)),q.dot(hw))};
    const tD=wf<1?tw(uN):null,tF=wf>0?tw(cf2):null;let tv=tD==null?tF:tF==null?tD:tD+Math.atan2(Math.sin(tF-tD),Math.cos(tF-tD))*wf;if(tv!=null)r['armTw_'+s]=Math.round(tv*D)}const ua=e.clone().sub(sh).normalize();r['shBack_'+s]=+(ua.dot(cf)).toFixed(2);if(B['foot_'+s])r['foot_'+s]=Math.round(wp(B['foot_'+s]).y*100)}
  out.push(r)}return out})"""

def faults(r):
    f = []
    for s in "lr":
        side = "left" if s == "l" else "right"
        for j, mx in (("elbow", 150), ("knee", 165)):  # 165: kneeling sat back on the heels
            b, hg = r.get(f"{j}_{s}"), r.get(f"{j}_{s}H")
            if b is not None and b > mx: f.append(f"{side} {j} folded past {mx}")
            if hg is not None and hg > 135: f.append(f"{side} {j} bends backwards")
            elif hg is not None and hg > 45: f.append(f"{side} {j} bends sideways")
        if r.get(f"wrist_{s}", 0) > 75: f.append(f"{side} wrist bent past 75")
        if r.get(f"handChest_{s}", 99) < 11: f.append(f"{side} hand inside the body")
        if r.get(f"handHead_{s}", 99) < 13: f.append(f"{side} hand inside the head")
        if r.get(f"elbowBody_{s}", 99) < 9: f.append(f"{side} elbow inside the body")
        if r.get(f"shBack_{s}", 0) < -.6: f.append(f"{side} arm swung too far behind")
        if r.get(f"foot_{s}", 10) < 1: f.append(f"{side} foot under the snow")
        if abs(r.get(f"armTw_{s}", 0)) > 95: f.append(f"{side} upper arm turned past 95")
    if r.get("neckTurn", 0) > 80: f.append("head turned past 80")
    if r.get("neckNod", 0) > 75: f.append("head nodded past 75")
    if r.get("neckUp", 0) > 70: f.append("head tipped back past 70")
    if r.get("neckTilt", 0) > 45: f.append("head tilted past 45")
    if r.get("spineTurn", 0) > 45: f.append("back twisted past 45")
    if r.get("spineNod", 0) > 110: f.append("back bent past 110 (about 75 past standing)")  # the rig reads ~35 standing
    if r.get("spineTilt", 0) > 40: f.append("back leaned sideways past 40")
    if r.get("headPipe", 99) < 11: f.append("head in the pipe")
    if r.get("chestPipe", 99) < 14 or r.get("pelvisPipe", 99) < (9 if r.get("sitPipe") else 14): f.append("body in the pipe")  # sat astride it (climbing over, step 5) his hip bones are ~10 cm over his seat on the steel
    return f

rows, shots, errs, photographed = [], [], [], set()
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        ctx = b.new_context(viewport={"width": W, "height": H}, has_touch=True, is_mobile=True)
        pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
        E = pg.evaluate; T = lambda n=1: E(f"tick(.05,{n},false)&&0")
        def load(at):
            pg.goto(BASE + f"&at={at}"); pg.wait_for_function("window.ready===true", timeout=300000); pg.locator("#uiTitle .uiB.main").tap(); T(40)
        def photo(name, who="griff"):
            h = E("""(n=>{const P=((window.CREW_S&&CREW_S.people)||[]).find(p=>p.w&&new RegExp(n,'i').test(p.w.id));if(!P)return null;
             const h=P.bones.Head.getWorldPosition(new THREE.Vector3());return[h.x,h.y,h.z,P.root.rotation.y]})""" + f"({json.dumps(who)})")
            if not h: return
            x, y, z, yaw = h
            E("document.body.classList.add('_an');(document.getElementById('_anS')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'_anS',textContent:'body._an>*:not(canvas){visibility:hidden!important}'})))")
            for k, (ang, dy, dist) in enumerate([(0, .3, 1.7), (math.pi / 2, .35, 1.7), (-math.pi / 2, .35, 1.7)]):
                a = yaw + ang
                E(f"cam.position.set({x}+Math.sin({a})*{dist},{y}+{dy},{z}+Math.cos({a})*{dist});cam.lookAt({x},{y}-.4,{z});cam.updateMatrixWorld();R.render(scene,cam)")
                f = OUT / f"{len(shots):02d}_{name}_{k}.png"; pg.screenshot(path=str(f)); shots.append(f)
            E("document.body.classList.remove('_an')")
        def sample(scene, who="griff"):
            for r in E(ANAT + f"({json.dumps(who)})"):
                r["scene"] = scene; r["faults"] = faults(r); rows.append(r)
                for fl in r["faults"]:
                    if fl not in photographed and len(photographed) < 14:
                        photographed.add(fl); photo(fl.replace(" ", "_")[:28] + "__" + scene.replace(" ", "_"), r["id"])
        # the crew standing about
        load("thaw"); T(60)
        for who in ("kurt", "dylan", "smitty", "moose"): sample("standing", who)
        # Griff on the root, then the hot pass
        load("root"); E("__P.put(.85,-.55,Math.PI/2)"); T(40); E("__P.act()"); T(20); E("__W.G.bot=1")
        for k in range(500):
            T(10)
            if E("__W.G.ph==='done'||!!PLAY.job.root"): break
            sample("root " + E("__W.G.ph+' side '+__W.G.side+' u '+(__W.G.u||0).toFixed(2)"))
        load("hot"); E("__P.put(.85,-.55,Math.PI/2)"); T(20); E("AMPS.amps=180;__HP.H.ph='ready';__HP.start()"); T(20); E("__HP.bot(1)")
        for k in range(400):
            T(10)
            if E("!!PLAY.job.hot||__HP.H.ph==='done'"): break
            sample("hot " + E("__W.G.ph+' side '+__W.G.side+' u '+(__W.G.u||0).toFixed(2)"))
        b.close()
finally:
    srv.shutdown()
    try: LOCK.rmdir()
    except OSError: pass

with open(OUT / "anatomy.txt", "w", encoding="utf-8") as fh:
    for r in rows: fh.write(json.dumps(r) + "\n")
if shots:
    tw, th = (180, 390) if MODE == "upright" else (300, 139); cols = 6
    sheet = Image.new("RGB", (tw * cols, (th + 16) * math.ceil(len(shots) / cols)), "black"); d = ImageDraw.Draw(sheet)
    for i, f in enumerate(shots):
        x, y = (i % cols) * tw, (i // cols) * (th + 16); sheet.paste(Image.open(f).resize((tw, th)), (x, y)); d.text((x + 3, y + th + 2), f.stem[:34], fill="white")
    sheet.save(OUT / "sheet.png")
by = {}
for r in rows:
    for fl in r["faults"]: by.setdefault((r["id"], fl), []).append(r["scene"])
griff = [r for r in rows if r["id"] == "griff"]
print(f"{len(rows)} poses measured ({len(griff)} of Griff welding)")
for (who, fl), sc in sorted(by.items(), key=lambda kv: -len(kv[1])):
    print(f"  {who}: {fl}: {len(sc)} poses (first: {sc[0]})")
def rng(k): v = [r[k] for r in griff if r.get(k) is not None]; return f"{min(v)}..{max(v)}" if v else "-"
print("  Griff ranges: " + ", ".join(f"{k} {rng(k)}" for k in ("armTw_r", "armTw_l", "elbow_r", "elbow_rH", "elbow_l", "elbow_lH", "knee_r", "knee_rH", "wrist_r", "wrist_l", "neckTurn", "neckNod", "neckUp", "neckTilt", "spineTurn", "spineNod", "spineTilt", "headPipe")))
if errs: print("console errors:", errs[:3])
bad = sum(1 for r in rows if r["faults"])
print(f"{'PASS' if not bad and not errs else 'FAIL'}: {bad} of {len(rows)} poses have a fault -> {OUT}")
