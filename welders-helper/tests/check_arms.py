"""Arms and bodies check (audit 2, phase B).

Photographs every character's arms from outside (Griff welding the root and the hot pass, the crew standing about)
plus your own arms in the job views, and measures every elbow:
  bend   degrees the elbow is bent (0 = locked dead straight)
  up     cm the elbow sits above the shoulder (winged / flipped elbows sit high)
  out    how far the elbow points out to the side (-1 across the body .. +1 straight out)
Flags: bend < 12 (locked straight), elbow > 4 cm above the shoulder while the hand is below the shoulder (winged),
out < -.55 (elbow folded in across the chest).

  python -I tests/check_arms.py --label=before [--mode=upright|phone]
Output: concepts/site/out/arms_<label>_<mode>/ (pngs, sheet.png, arms.txt)
"""
import functools, http.server, json, math, pathlib, socketserver, sys, threading, time
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

ARGS = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
MODE = ARGS.get("mode", "upright"); LABEL = ARGS.get("label", "now")
W, H = {"upright": (390, 844), "phone": (844, 390)}[MODE]
ROOT = pathlib.Path(__file__).resolve().parents[1] / "concepts"
OUT = ROOT / "site" / "out" / f"arms_{LABEL}_{MODE}"; OUT.mkdir(parents=True, exist_ok=True)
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
BASE = f"http://127.0.0.1:{srv.server_address[1]}/site/play.html?mode=crew&manual=1&ui=1&seed=3"

ARMS = """(()=>{const V=()=>new THREE.Vector3(),o=[];const ppl=[...((window.CREW_S&&CREW_S.people)||[]),PLAY.me].filter(Boolean);
 for(const P of ppl){const B=P.bones;if(!B||!B.upperarm_r||(P.root&&!P.root.visible))continue;const id=P===PLAY.me?'me':((P.w&&P.w.id)||'?');
  for(const sd of['l','r']){const s=B['upperarm_'+sd].getWorldPosition(V()),e=B['lowerarm_'+sd].getWorldPosition(V()),h=B['hand_'+sd].getWorldPosition(V());
   const bend=e.clone().sub(s).angleTo(h.clone().sub(e))*180/Math.PI,sp=B.spine_03?B.spine_03.getWorldPosition(V()):s.clone(),side=s.clone().sub(sp);side.y=0;
   const eo=e.clone().sub(s);eo.y=0;const eoH=eo.length(),out=side.lengthSq()>1e-8&&eo.lengthSq()>1e-8?eo.normalize().dot(side.normalize()):0;
   const hd=(P.sock&&P.sock.Head||B.Head).getWorldPosition(V()),seg=(a,b)=>{const ab=b.clone().sub(a),t=Math.max(0,Math.min(1,hd.clone().sub(a).dot(ab)/(ab.lengthSq()||1)));return a.clone().addScaledVector(ab,t).distanceTo(hd)};
   const tip=B['middle_03_'+sd]?B['middle_03_'+sd].getWorldPosition(V()):h,head=Math.min(seg(e,h),seg(h,tip));
   const SG=P.stinger||(P.w&&P.w.id==='griff'&&window.__W&&__W.sting&&__W.sting().visible?__W.sting():null),st=SG&&sd==='r'?seg(SG.localToWorld(new THREE.Vector3(0,0,0)),SG.localToWorld(new THREE.Vector3(0,0,.3))):99;
   const sn=side.lengthSq()>1e-8?side.clone().normalize():V(),lat=q=>{const d=q.clone().sub(s);d.y=0;return Math.round(d.dot(sn)*100)};
   o.push({id,sd,bend:Math.round(bend),up:Math.round((e.y-s.y)*100),handUp:Math.round((h.y-s.y)*100),out:+out.toFixed(2),eoH:Math.round(eoH*100),eX:lat(e),hX:lat(h),head:Math.round(head*100),sting:Math.round(st*100)})}}return o})()"""
WHO = """(n=>{const P=((window.CREW_S&&CREW_S.people)||[]).find(p=>p.w&&new RegExp(n,'i').test(p.w.id));if(!P)return null;
 const h=(P.sock&&P.sock.Head||P.bones.Head).getWorldPosition(new THREE.Vector3());return[h.x,h.y,h.z,P.root.rotation.y]})"""
rows, shots, fails = [], [], []

def flags(a):
    f = []
    if a["bend"] < 12: f.append("locked straight")
    if a["up"] > 4 and a["handUp"] < 0: f.append("elbow winged up")
    # an upper arm hanging straight down has no sideways direction; and reaching across the body (his free hand holding his stinger wrist)
    # the upper arm has to cross too: then it is only folded if the elbow is further across than the hand
    if a["out"] < -.55 and a.get("eoH", 99) > 6 and not (a.get("hX", 0) < -10 and a.get("eX", 0) >= a["hX"] - 3): f.append("elbow folded across the chest")
    if a["head"] < 16: f.append("hand or forearm in the head")
    if a.get("sting", 99) < 13: f.append("stinger in the head")
    return f

try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        ctx = b.new_context(viewport={"width": W, "height": H}, has_touch=True, is_mobile=True)
        pg = ctx.new_page(); errs = []; cdp = ctx.new_cdp_session(pg)
        def touch(kind, x=0, y=0): cdp.send("Input.dispatchTouchEvent", {"type": kind, "touchPoints": [] if kind == "touchEnd" else [{"x": x, "y": y, "id": 3}]})
        pg.on("pageerror", lambda e: errs.append(str(e)))
        E = pg.evaluate
        T = lambda n=1: E(f"tick(.05,{n},false)&&0")

        def load(at):
            pg.goto(BASE + f"&at={at}"); pg.wait_for_function("window.ready===true", timeout=300000)
            pg.locator("#uiTitle .uiB.main").tap(); T(40)

        def measure(name):
            for a in E(ARMS):
                a["scene"] = name; a["flags"] = flags(a); rows.append(a)

        def first(name):  # what you see
            E("tick(.05,1,true)"); f = OUT / f"{len(shots):02d}_{name}.png"; pg.screenshot(path=str(f)); shots.append(f); measure(name)

        def outside(name, who, views):  # cameras round a person's head, UI hidden
            h = E(WHO + f"({json.dumps(who)})")
            if not h: fails.append(f"{name}: nobody called {who}"); return
            print("  ", name, E("window.__W?__W.G.ph+' top='+__W.G.top+' u='+(__W.G.u||0).toFixed(2):''"))
            x, y, z, yaw = h
            E("document.body.classList.add('_arms');(document.getElementById('_armsS')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'_armsS',textContent:'body._arms>*:not(canvas){visibility:hidden!important}'})))")
            for k, (ang, dy, dist) in enumerate(views):
                a = yaw + ang
                E(f"tick(.05,1,false);cam.position.set({x}+Math.sin({a})*{dist},{y}+{dy},{z}+Math.cos({a})*{dist});cam.lookAt({x},{y}-.35,{z});cam.updateMatrixWorld();R.render(scene,cam)")
                f = OUT / f"{len(shots):02d}_{name}_{k}.png"; pg.screenshot(path=str(f)); shots.append(f)
            E("document.body.classList.remove('_arms')"); measure(name)

        AROUND = [(0, .1, 1.5), (math.pi / 2, .2, 1.5), (-math.pi / 2, .2, 1.5), (math.pi, .3, 1.6)]
        # 1. the crew standing about at the start
        load("thaw"); T(60); first("start")
        for who in ("kurt", "dylan", "smitty"): outside(f"idle_{who}", who, [(0, .1, 2.2), (math.pi / 2, .1, 2.2)])
        # 2. Griff on the root, you helping
        load("root"); E("__P.put(.85,-.55,Math.PI/2)"); T(40); E("__P.act()"); T(20); E("__W.G.bot=1"); T(260); first("root_helper")
        outside("griff_root", "griff", AROUND)
        seen_marks = set(); worst = None  # follow Griff through the whole root, every half second, and photograph the worst moment
        for k in range(320):
            T(10)
            if E("__W.G.ph==='done'||!!PLAY.job.root"): break
            ph = E("__W.G.ph+' side '+__W.G.side+' u '+(__W.G.u||0).toFixed(2)")
            for a in E(ARMS):
                if a["id"] != "griff": continue
                a["scene"] = "root " + ph; a["flags"] = flags(a); rows.append(a)
                sc = min(a["head"], a.get("sting", 99))
                if worst is None or sc < worst[0]: worst = (sc, k, ph)
            if worst and worst[1] == k and worst[0] < 16: outside("griff_worst", "griff", AROUND[:3])
            g = E("[__W.G.ph,__W.G.side,__W.G.u||0]")
            for mark in (.1, .35, .6, .85):
                key = (g[1], mark)
                if g[0] == "weld" and g[2] >= mark and key not in seen_marks:
                    seen_marks.add(key); outside(f"griff_s{g[1]}_{int(mark*100)}", "griff", [(0, .55, 1.7), (math.pi / 2, .5, 1.7), (-math.pi / 2, .5, 1.7)])
        print("   closest Griff's hand or stinger came to his head:", worst)
        # 3. the hot pass
        load("hot"); E("__P.put(.85,-.55,Math.PI/2)"); T(20); E("AMPS.amps=180;__HP.H.ph='ready';__HP.start()"); T(20); E("__HP.bot(1)"); T(260); first("hot_helper")
        outside("griff_hot", "griff", AROUND)
        # 4. your own arms: buff, root grind
        load("buff"); pg.wait_for_function("__B.ready()", timeout=60000); E("__P.put(.85,-.95,Math.PI);__P.S.pitch=-.35"); T(30); E("__B.enter()"); T(30)
        touch("touchStart", W * .5, H * .6); T(2)
        for k in range(8): touch("touchMove", W * .5 + 8 * k, H * .6 - 4 * k); T(1)
        first("buff_hands"); touch("touchEnd"); T(2)
        load("rootgrind"); E("__P.put(.85,-.55,Math.PI/2)"); T(40); E("__P.act()"); T(40); E("__RG.bot(1)"); T(40); first("grind_hands")
        if errs: fails.append("console errors: " + "; ".join(errs[:3]))
        b.close()
finally:
    srv.shutdown()
    try: LOCK.rmdir()
    except OSError: pass

bad = [r for r in rows if r["flags"]]
with open(OUT / "arms.txt", "w", encoding="utf-8") as fh:
    for r in rows: fh.write(json.dumps(r) + "\n")
ims = [Image.open(f) for f in shots]
if ims:
    tw, th = (180, 390) if MODE == "upright" else (300, 139); cols = 6
    sheet = Image.new("RGB", (tw * cols, (th + 16) * math.ceil(len(ims) / cols)), "black"); d = ImageDraw.Draw(sheet)
    for i, (im, f) in enumerate(zip(ims, shots)):
        x, y = (i % cols) * tw, (i // cols) * (th + 16); sheet.paste(im.resize((tw, th)), (x, y)); d.text((x + 3, y + th + 2), f.stem[:30], fill="white")
    sheet.save(OUT / "sheet.png")
by = {}
for r in bad: by.setdefault((r["id"], r["sd"], ",".join(r["flags"])), []).append(r["scene"])
for (who, sd, fl), sc in sorted(by.items()): print(f"  {who} {'left' if sd == 'l' else 'right'} arm: {fl}  ({', '.join(sorted(set(sc)))})")
for f in fails: print("FAIL", f)
print(f"{'PASS' if not bad and not fails else 'FAIL'}: {len(rows)} arms measured, {len(bad)} look wrong -> {OUT}")
