"""Pack the play page as an installable web app for GitHub Pages (repo AlbertanCoder/welders-helper).
Runs build.py, copies its files into the target folder (a clone of that repo), adds the icon, the app manifest, a small offline
helper, the credits and a README. Usage (from welders-helper/): python -I concepts/site/play/deploy.py <target folder>
Only replaces what it writes; the target's .git is never touched."""
import hashlib, json, pathlib, shutil, subprocess, sys
here = pathlib.Path(__file__).resolve().parent; site = here.parent; out = site / "out"
dst = pathlib.Path(sys.argv[1]).resolve(); dst.mkdir(parents=True, exist_ok=True)
subprocess.run([sys.executable, "-I", str(here / "build.py")], check=True)
files = json.loads((out / "play_files.json").read_text(encoding="utf-8"))
# clear what an earlier deploy put there (everything but .git), then copy fresh
for p in dst.iterdir():
    if p.name == ".git": continue
    shutil.rmtree(p) if p.is_dir() else p.unlink()
for f in files:
    t = dst / f["as"]; t.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(f["path"], t)
for n in ("icon.svg", "icon-512.png", "icon-192.png", "apple-touch-icon.png", "favicon-32.png"):
    (dst / "icon").mkdir(exist_ok=True); shutil.copyfile(here / "icon" / n, dst / "icon" / n)
# the version is a fingerprint of everything packed, so any change (committed or not) gives phones a new version
hv = hashlib.sha1()
for f in sorted(files, key=lambda f: f["as"]): hv.update(f["as"].encode()); hv.update(pathlib.Path(f["path"]).read_bytes())
VER = hv.hexdigest()[:10]
# pictures, sounds and the crew model get their own saved copy that survives code updates; it's only replaced when one of them changes
ASSET = lambda a: a.endswith(('.jpg', '.png', '.mp3', '.woff2')) or a.endswith('crew-model.js') or a.endswith('crew_clips.json')
ha = hashlib.sha1()
for f in sorted(files, key=lambda f: f["as"]):
    if ASSET(f["as"]): ha.update(f["as"].encode()); ha.update(pathlib.Path(f["path"]).read_bytes())
AVER = ha.hexdigest()[:10]
# the page: app tags in the head, the offline helper registered, the artifact-only search note dropped
h = (dst / "index.html").read_text(encoding="utf-8")
h = "\n".join(l for l in h.split("\n") if 'name="claude:search"' not in l)
head = ('<link rel="manifest" href="manifest.webmanifest">\n<link rel="icon" type="image/png" href="icon/favicon-32.png">\n'
        '<link rel="apple-touch-icon" href="icon/apple-touch-icon.png">\n<meta name="theme-color" content="#0d0b0a">\n'
        '<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-capable" content="yes">\n'
        '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n<meta name="apple-mobile-web-app-title" content="Weld Helper">\n'
        '<meta name="description" content="Welder\'s Helper: a hands-on pipeline welding helper game. Buff the bevel, signal the joint in. Play on a phone, either way up, or on a computer.">\n'
        "<script>if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js'))</script>\n"
        # a home-screen app resumes without reloading: when it comes back to the front, check for a newer version and reload (never mid-job)
        "<script>window.WH_VER='" + VER + "';document.addEventListener('visibilitychange',()=>{if(document.hidden)return;"
        "fetch('version.json',{cache:'no-store'}).then(r=>r.json()).then(v=>{if(v.ver&&v.ver!==WH_VER&&!(window.PLAY&&PLAY.tool))location.reload()}).catch(()=>{})})</script>\n")
assert h.count("</title>") == 1; h = h.replace("</title>", "</title>\n" + head, 1).replace("<title>Welder's Helper · Play</title>", "<title>Welder's Helper</title>")
(dst / "index.html").write_text(h, encoding="utf-8")
(dst / "manifest.webmanifest").write_text(json.dumps({
    "name": "Welder's Helper", "short_name": "Weld Helper", "description": "A hands-on pipeline welding helper game.",
    "start_url": "./", "scope": "./", "display": "fullscreen", "orientation": "landscape",
    "background_color": "#07090c", "theme_color": "#0d0b0a",
    "icons": [{"src": "icon/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any maskable"},
              {"src": "icon/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}]}, indent=1), encoding="utf-8")
# offline helper: always try the network first (so updates show up), keep a copy for when there's no signal
(dst / "sw.js").write_text(f"""// Welder's Helper offline helper ({VER}): network first, cached copy when there's no signal.
const C='wh-{VER}',A='wha-{AVER}',isAsset=u=>/\\.(jpg|png|mp3|woff2)$/.test(u)||/crew-model\\.js$|crew_clips\\.json$/.test(u);
// pages: the network (skipping the browser's own cache) with a 4 s limit, then the saved copy; files from this site: the network (always checked
// with the server, so a new deploy shows up at once), then the saved copy; anything else (the 3D engine from its CDN): left to the browser
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n!==C&&n!==A).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
const keep=(req,r)=>{{if(r.ok){{const c=r.clone();return caches.open(C).then(x=>x.put(req,c)).then(()=>r,()=>r)}}return r}};
self.addEventListener('fetch',e=>{{const q=e.request;if(q.method!=='GET'||new URL(q.url).origin!==location.origin)return;
 if(q.mode==='navigate'){{const net=fetch(q.url,{{cache:'no-cache',credentials:'same-origin'}}).then(r=>keep(q,r));
  e.respondWith(Promise.race([net,new Promise(ok=>setTimeout(ok,4000))]).then(r=>r||caches.match(q,{{ignoreSearch:true}}).then(c=>c||net)).catch(()=>caches.match(q,{{ignoreSearch:true}})));return}}
 const p=new URL(q.url).pathname;
 if(isAsset(p)){{e.respondWith(caches.open(A).then(x=>x.match(q).then(hit=>hit||fetch(q).then(r=>{{if(r.ok)x.put(q,r.clone());return r}}))));return}}// saved pictures and sounds: straight from the phone
 e.respondWith(fetch(q,{{cache:'no-cache'}}).then(r=>keep(q,r)).catch(()=>caches.match(q)))}});
""", encoding="utf-8")
(dst / ".nojekyll").write_text("", encoding="utf-8")
(dst / "version.json").write_text(json.dumps({"ver": VER}), encoding="utf-8")
snd = (site / "parts" / "snd" / "CREDITS.txt").read_text(encoding="utf-8")
(dst / "CREDITS.md").write_text("""# Credits

Built by AlbertanCoder with Claude. Griff and Dylan are real pipeliners who agreed to be in the game.

- 3D engine: three.js (MIT), loaded from jsDelivr.
- Crew body and animations: Quaternius Universal Base Characters and Universal Animation Library (CC0).
- Textures: ambientCG and Poly Haven (CC0).
- Comic lettering: Bangers, by The Bangers Project Authors, SIL Open Font License 1.1 (parts/fonts/OFL-Bangers.txt).
- **Welding crackle by YleArkisto (freesound.org/s/367200), CC BY 4.0, trimmed.**
- Other sounds (CC0, Freesound), as listed below.

```
""" + snd + "\n```\n", encoding="utf-8")
(dst / "README.md").write_text("""# Welder's Helper

**Play: https://albertancoder.github.io/welders-helper/**

A hands-on pipeline welding helper game, set on a winter night on a mainline spread in Alberta. You're the helper:
buff the bevel with a grinder, then signal the sideboom to bring the next joint in. More of the joint (clamp-up, preheat,
the root with Griff, grinding, moving up) is on the way.

- **Phone:** hold it sideways. Left thumb walks, right thumb looks, the orange button does the job. Add it to your home screen
  (Safari: Share, Add to Home Screen) and it opens full screen like an app.
- **Computer:** W A S D to walk, drag to look and to work the tools, E for the job, C for the camera, Esc to back out.
  In Chrome or Edge, the install button in the address bar adds it as an app.

Work in progress. Credits in [CREDITS.md](CREDITS.md).
""", encoding="utf-8")
print("deployed", len(files), "files +", "icon, manifest, sw.js, CREDITS.md, README.md to", dst)
