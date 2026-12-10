"""Pack the play page as an installable web app for GitHub Pages (repo AlbertanCoder/welders-helper).
Runs build.py, copies its files into the target folder (a clone of that repo), adds the icon, the app manifest, a small offline
helper, the credits and a README. Usage (from welders-helper/): python -I concepts/site/play/deploy.py <target folder>
Only replaces what it writes; the target's .git is never touched."""
import json, pathlib, shutil, subprocess, sys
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
VER = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=site).stdout.strip() or "dev"
# the page: app tags in the head, the offline helper registered, the artifact-only search note dropped
h = (dst / "index.html").read_text(encoding="utf-8")
h = "\n".join(l for l in h.split("\n") if 'name="claude:search"' not in l)
head = ('<link rel="manifest" href="manifest.webmanifest">\n<link rel="icon" type="image/png" href="icon/favicon-32.png">\n'
        '<link rel="apple-touch-icon" href="icon/apple-touch-icon.png">\n<meta name="theme-color" content="#0d0b0a">\n'
        '<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-capable" content="yes">\n'
        '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n<meta name="apple-mobile-web-app-title" content="Weld Helper">\n'
        '<meta name="description" content="Welder\'s Helper: a hands-on pipeline welding helper game. Buff the bevel, signal the joint in. Play on a phone held sideways or on a computer.">\n'
        "<script>if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js'))</script>\n")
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
const C='wh-{VER}';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n!==C).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{{if(e.request.method!=='GET')return;e.respondWith(fetch(e.request).then(r=>{{if(r.ok){{const c=r.clone();caches.open(C).then(x=>x.put(e.request,c))}}return r}}).catch(()=>caches.match(e.request)))}});
""", encoding="utf-8")
(dst / ".nojekyll").write_text("", encoding="utf-8")
snd = (site / "parts" / "snd" / "CREDITS.txt").read_text(encoding="utf-8")
(dst / "CREDITS.md").write_text("""# Credits

Built by AlbertanCoder with Claude. Griff and Dylan are real pipeliners who agreed to be in the game.

- 3D engine: three.js (MIT), loaded from jsDelivr.
- Crew body and animations: Quaternius Universal Base Characters and Universal Animation Library (CC0).
- Textures: ambientCG and Poly Haven (CC0).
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
