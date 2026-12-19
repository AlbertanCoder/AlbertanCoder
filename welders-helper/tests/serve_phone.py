"""Play the game on a phone over home Wi-Fi, and measure how smoothly it runs while welding.
Three addresses: /root/ goes straight to running the root, /now/ is the game as it is in this folder, /before/ is the copy saved before the real weld was built
(concepts/site/out/before_realweld). Nothing is cached, so a reload always gets the newest files. While the arc's on, the page counts its own
frames and sends the average back here; each report is printed and kept in concepts/site/out/phone_fps.jsonl.

Usage (from welders-helper/): python -I tests/serve_phone.py [--port=8123] [--local] [--no-https]   (--local: this computer only, for testing it)
Two addresses each: http on the port, and https on the next one up (8124). Calling your amps out loud needs the https one: phones only let a
page use the microphone over https (Shad 19 Dec: on http the mic was refused and Griff said "Can't hear you"). The https certificate is this
PC's own (made once with Git's openssl, kept in the wh-https folder in AppData\\Local, not in git), so the phone warns once: tap "Show Details" then
"visit this website" on an iPhone, or "Advanced" then "Proceed" on Android. Nothing else changes.
Only the game's own folder is served, and nothing can be written except the frame rate reports."""
import sys, os, ssl, json, time, socket, pathlib, subprocess, threading, http.server, socketserver, urllib.parse
sys.stdout.reconfigure(encoding="utf-8")
opt = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--")); PORT = int(opt.get("port") or 8123); LOCAL = "local" in opt
base = pathlib.Path(__file__).resolve().parent.parent / "concepts"; LOG = base / "site" / "out" / "phone_fps.jsonl"
ROOTS = {"now": base, "before": base / "site" / "out" / "before_realweld" / "concepts"}
# counts frames only while the arc is on, and sends a report for every 5 seconds of welding
COUNT = """<script>(()=>{let n=0,t=0,worst=0,last=0;const go=now=>{requestAnimationFrame(go);const on=window.WELD&&WELD.arcOn&&WELD.arcOn()&&!document.hidden;
if(on&&last){const d=now-last;n++;t+=d;worst=Math.max(worst,d);if(t>=5000){fetch('/fps',{method:'POST',body:JSON.stringify({which:location.pathname.split('/')[1],fps:+(n*1000/t).toFixed(1),worstMs:Math.round(worst),
pass:WELD.pass?WELD.pass().name:'',w:innerWidth,h:innerHeight,pixels:window.R&&R.getPixelRatio?+R.getPixelRatio().toFixed(2):null})}).catch(()=>{});n=t=worst=0}}
last=on?now:0};requestAnimationFrame(go)})()</script>"""

# the /root/ address: once you've tapped Play, step straight up to the weld instead of walking over
GO = """<script>(()=>{if(!/[?&]go=1/.test(location.search))return;const k=setInterval(()=>{if(window.PLAY&&PLAY._started&&window.__W&&WELD.G.ph==='idle'&&!PLAY.job.root){clearInterval(k);setTimeout(()=>__W.enter(),600)}},200)})()</script>"""

class Phone(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def translate_path(self, path):
        parts = [p for p in urllib.parse.unquote(urllib.parse.urlsplit(path).path).split("/") if p]
        if not parts or parts[0] not in ROOTS: return str(base / "no-such-file")
        top = ROOTS[parts[0]].resolve(); full = top.joinpath(*parts[1:]).resolve()
        return str(full) if full == top or top in full.parents else str(base / "no-such-file")
    def list_directory(self, path): self.send_error(404); return None
    def end_headers(self): self.send_header("Cache-Control", "no-store"); super().end_headers()
    def do_GET(self):
        path = urllib.parse.urlsplit(self.path).path
        if path.strip("/") == "root": self.send_response(302); self.send_header("Location", "/now/site/play.html?at=root&role=welder&shift=day&go=1"); self.end_headers(); return  # straight to the root, on the stinger
        if path.strip("/") in ROOTS: self.send_response(302); self.send_header("Location", f"/{path.strip('/')}/site/play.html"); self.end_headers(); return
        if path.endswith("/play.html"):
            f = pathlib.Path(self.translate_path(self.path))
            if f.is_file():
                body = f.read_text(encoding="utf-8").replace("</body>", COUNT + GO + "</body>", 1)
                if COUNT not in body: body += COUNT + GO
                body = body.encode("utf-8"); self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body); return
        super().do_GET()
    def do_POST(self):
        size = int(self.headers.get("Content-Length") or 0)
        if self.path != "/fps" or size > 2000: self.send_error(404); return
        try: r = json.loads(self.rfile.read(size)); r = {k: r.get(k) for k in ("which", "fps", "worstMs", "pass", "w", "h", "pixels")}
        except Exception: self.send_error(400); return
        r["at"] = time.strftime("%H:%M:%S"); LOG.parent.mkdir(parents=True, exist_ok=True)
        with LOG.open("a", encoding="utf-8") as f: f.write(json.dumps(r) + "\n")
        print(f"{r['at']}  {r['which']}: {r['fps']} frames a second welding the {r['pass']} (slowest frame {r['worstMs']} ms)", flush=True)
        self.send_response(204); self.end_headers()

class Server(socketserver.ThreadingTCPServer):
    daemon_threads = True; allow_reuse_address = True
    def handle_error(self, *a): pass  # a phone that hasn't accepted the certificate yet drops the connection: not worth a page of errors

def cert(ip):
    """this PC's own https certificate for ip (made once, again if the Wi-Fi address changes); None if openssl isn't there"""
    d = pathlib.Path(os.environ.get("LOCALAPPDATA") or pathlib.Path.home()) / "wh-https"; d.mkdir(parents=True, exist_ok=True)
    c, k, f = d / "cert.pem", d / "key.pem", d / "for.txt"
    if c.exists() and k.exists() and f.exists() and f.read_text() == ip: return c, k
    exe = next((x for x in (r"C:\Program Files\Git\usr\bin\openssl.exe", r"C:\Program Files\Git\mingw64\bin\openssl.exe", "openssl") if x == "openssl" or pathlib.Path(x).exists()), None)
    try:
        subprocess.run([exe, "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-keyout", str(k), "-out", str(c), "-days", "825", "-subj", "/CN=Welders Helper on this PC",
                        "-addext", f"subjectAltName=IP:{ip},IP:127.0.0.1,DNS:localhost"], check=True, capture_output=True)
    except Exception as e:
        print(f"(no https: couldn't make a certificate, {e})"); return None
    f.write_text(ip); return c, k

if __name__ == "__main__":
    ip = "127.0.0.1"
    if not LOCAL:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try: s.connect(("192.0.2.1", 9)); ip = s.getsockname()[0]  # picks this computer's Wi-Fi address; nothing is sent
        finally: s.close()
    srv = Server((ip, PORT), Phone)
    print(f"The root:    http://{ip}:{PORT}/root/\nNew game:    http://{ip}:{PORT}/now/\nBefore:      http://{ip}:{PORT}/before/", flush=True)
    ck = None if "no-https" in opt else cert(ip)
    if ck:
        sec = Server((ip, PORT + 1), Phone); cx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER); cx.load_cert_chain(str(ck[0]), str(ck[1]))
        sec.socket = cx.wrap_socket(sec.socket, server_side=True); threading.Thread(target=sec.serve_forever, daemon=True).start()
        print(f"\nTo call your amps out loud, use the https one (the phone warns once about this PC's own certificate: go on anyway):\nNew game:    https://{ip}:{PORT + 1}/now/\nThe root:    https://{ip}:{PORT + 1}/root/", flush=True)
    srv.serve_forever()
