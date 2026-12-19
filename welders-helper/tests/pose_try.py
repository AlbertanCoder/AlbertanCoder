# Griff kneeling at the bottom: run the root to --clock once, then try body settings live (a JSON list of {name, js, t}), measure his head and hood, and render two views of each.
#   python -I tests/pose_try.py tests/pose_try_bottom.json <name> [clock=5.4]   -> concepts/site/out/stills/<name>.jpg
import sys, pathlib, threading, functools, http.server, socketserver, time, io, json
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
P = pathlib.Path("C:/Users/SHADHUNTER/AlbertanCoder/welders-helper"); sys.path.insert(0, str(P / "tests")); import cdn_cache
VAR = json.loads(pathlib.Path(sys.argv[1]).read_text()); NAME = sys.argv[2]; CLOCK = float(sys.argv[3]) if len(sys.argv) > 3 else 5.4
OUT = P / "concepts/site/out/stills"; OUT.mkdir(parents=True, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
srv = S(("127.0.0.1", 0), functools.partial(Q, directory=str(P / "concepts"))); threading.Thread(target=srv.serve_forever, daemon=True).start()
CAMS = {"end": ((.55, .42, -1.75), (.28, .52, .1)), "under": ((-1.45, .3, .55), (.3, .45, .1)), "his": ((1.75, .85, 1.25), (.3, .5, .05)), "face": ((-.3, .32, .75), (.4, .42, .05))}
HIDE = "window.__HID=[];for(const k in CREW_S.byId)if(k!=='griff'&&CREW_S.byId[k].root.visible){CREW_S.byId[k].root.visible=false;__HID.push(CREW_S.byId[k].root)}if(PLAY.me&&PLAY.me.root.visible){PLAY.me.root.visible=false;__HID.push(PLAY.me.root)}"
PROBE = """(()=>{const g=CREW_S.byId.griff,B=g.bones,V=()=>new THREE.Vector3(),wp=b=>b.getWorldPosition(V()),H=wp(B.Head),t=WELD.arcPoint(V()),r=x=>+x.toFixed(3);
 const face=new THREE.Vector3(0,0,1).applyQuaternion(g.sock.Head.getWorldQuaternion(new THREE.Quaternion()));const pd=p=>Math.hypot(p.x,p.y-PY)-PR;
 const inP=['hand_l','hand_r','Head','spine_03','neck_01','upperarm_l','upperarm_r','lowerarm_l','lowerarm_r','clavicle_l','clavicle_r','spine_02'].filter(k=>B[k]&&pd(wp(B[k]))<.0);
 let hg=9,ha=9;if(g.hoodG){const hs=g.hoodG.children[0],m=hs&&hs.children[0];if(m&&m.geometry){m.updateMatrixWorld(true);const ps=m.geometry.attributes.position,q=V();for(let i=0;i<ps.count;i+=3){q.fromBufferAttribute(ps,i).applyMatrix4(m.matrixWorld);if(Math.abs(q.z)<3){hg=Math.min(hg,pd(q));ha=Math.min(ha,q.distanceTo(t))}}}}
 const D=g.drv,cq=B.spine_03.getWorldQuaternion(new THREE.Quaternion()),cf=g.faceN?g.faceN.clone().applyQuaternion(cq):V(),eye=(()=>{const p=V(),q=new THREE.Quaternion(),s=V();g.sock.Head.matrixWorld.decompose(p,q,s);return V().set(0,.07,.09).applyQuaternion(q).add(p)})(),wt=t.clone().sub(eye).normalize(),dg=x=>Math.round(Math.asin(Math.max(-1,Math.min(1,x)))*57.3);const hc=V();let hn=0;if(g.hoodG){const m=g.hoodG.children[0]&&g.hoodG.children[0].children[0];if(m&&m.geometry){m.updateMatrixWorld(true);const ps=m.geometry.attributes.position,q=V();for(let i=0;i<ps.count;i+=3){q.fromBufferAttribute(ps,i).applyMatrix4(m.matrixWorld);hc.add(q);hn++}hc.multiplyScalar(1/hn)}}const hf=hc.clone().sub(H).normalize();const ST=__W.sting(),sdv=V().set(0,0,1).applyQuaternion(ST.quaternion),td=__W.G.tipD||V();const hp=__W.sting().position.clone().addScaledVector(sdv,.13);return {arch:r(D.arch||0),archT:r(D.archT||0),lookOff:Math.round(face.angleTo(t.clone().sub(H).normalize())*57.3),rodLen:r(__W.G.rodLen||0),gripGap:r(hp.distanceTo(wp(B.hand_r))),stingDir:sdv.toArray().map(r),rodDir:td.toArray().map(r),jaw:ST.position.toArray().map(r),rodHandleDeg:Math.round(sdv.angleTo(td)*57.3),hoodFaceUp:dg(hf.y),hoodOff:Math.round(hf.angleTo(wt)*57.3),chestUp:dg(cf.y),faceUp2:dg(face.y),wantUp:dg(wt.y),faceOff:Math.round(face.angleTo(wt)*57.3),gazeT:D.gaze?D.gaze.toArray().map(r):null,clk:r(Math.abs(WELD.phAt(__W.G.side,__W.G.u))*6/Math.PI),st:__W.G.st,head:H.toArray().map(r),arc:t.toArray().map(r),pipeBot:r(PY-PR),faceUp:Math.round(Math.asin(face.y)*57.3),
  hoodGap:r(hg),hoodArc:r(ha),inPipe:inP,lean:r(D.lean),leanT:r(D.leanT),autoL:r(D.autoL||0),drop:r(D.drop),handR:wp(B.hand_r).toArray().map(r),pelvis:wp(B.pelvis).toArray().map(r),root:g.root.position.toArray().map(r),ry:r(g.root.rotation.y)}})()"""
rows = []; tiles = []
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=d3d11", "--ignore-gpu-blocklist"]); ctx = b.new_context(viewport={"width": 640, "height": 400}, device_scale_factor=1); cdn_cache.use(ctx); pg = ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:300]))
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?manual=1&ui=1&seed=3&shift=day&at=root"); pg.wait_for_function("window.ready===true", timeout=300000); ev = pg.evaluate
    pg.locator("#uiTitle .uiB.main").click(); ev("tick(.05,40,false)&&0")
    ev("__P.put(.85,-.55,Math.PI/2)"); ev("tick(.05,40,false)&&0"); ev("__P.act()"); ev("tick(.05,20,false)&&0"); ev("__W.G.bot=1")
    t0 = time.time()
    while time.time() - t0 < 600:
        s, arc, c, rt = ev("[tick(.05,4,false)&&__W.G.side,WELD.arcOn(),Math.abs(WELD.phAt(__W.G.side||1,__W.G.u))*6/Math.PI,__W.G.rodT||0]")
        if s == 1 and arc and c >= CLOCK and rt > 1: break
    print("reached in", round(time.time() - t0), "s", flush=True)
    ev("window.__SAVE={u:__W.G.u,rodT:__W.G.rodT,st:JSON.parse(JSON.stringify(__W.STN)),htt:JSON.parse(JSON.stringify(__W.HTT)),ht:JSON.parse(JSON.stringify(__W.HT)),htb:JSON.parse(JSON.stringify(__W.HTB))}")
    for v in VAR:
        ev("(()=>{const S=__SAVE;Object.assign(__W.STN.kneel,S.st.kneel);Object.assign(__W.HTT,S.htt);Object.assign(__W.HT,S.ht);for(const k in S.htb){const a=__W.HTB[k];a.length=0;S.htb[k].forEach((v,i)=>{if(v!=null)a[i]=v})};__W.G.u=S.u;__W.G.rodT=S.rodT;Object.assign(CREW_S.byId.griff,{archMax:undefined,neckUp:undefined,twistK:undefined});})()")
        ev(v.get("js", "0")); ev("(()=>{const s=__W.spotOf('kneel',1);CREW_S.byId.griff.place(s.x,s.z,s.ry)})()"); ev(f"tick(.05,{int(v.get('t', 3) / .05)},false)&&0"); ev("tick(1/60,2,true)&&0")
        pr = ev(PROBE); pr["name"] = v["name"]; rows.append(pr); print(json.dumps(pr), flush=True)
        ims = []; ev(HIDE)
        for cn, ((px, py, pz), (lx, ly, lz)) in CAMS.items():
            ev(f"CREW_S.byId.griff.bones.Head.scale.setScalar(1);document.body.style.visibility='hidden';R.domElement.style.visibility='visible';cam.fov=50;cam.aspect=640/400;cam.updateProjectionMatrix();cam.position.set({px},{py},{pz});cam.lookAt({lx},{ly},{lz});cam.updateMatrixWorld();R.render(scene,cam)")
            ims.append(Image.open(io.BytesIO(pg.screenshot(type="png"))).resize((480, 300)))
        ev("document.body.style.visibility='';R.domElement.style.visibility='';__HID.forEach(o=>o.visible=true)")
        row = Image.new("RGB", (480 * len(ims), 300)); [row.paste(im, (480 * i, 0)) for i, im in enumerate(ims)]; d = ImageDraw.Draw(row); d.rectangle((0, 0, 300, 18), fill=(0, 0, 0)); d.text((4, 3), v["name"], fill=(255, 255, 0)); tiles.append(row)
    b.close()
g = Image.new("RGB", (tiles[0].size[0], 300 * len(tiles))); [g.paste(t, (0, 300 * i)) for i, t in enumerate(tiles)]; g.save(OUT / f"{NAME}.jpg", quality=85)
print("errors:", errs[:3])
