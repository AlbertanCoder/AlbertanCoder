"""The game loads three.js and its add-ons from cdn.jsdelivr.net. When that fetch stalls, a test's page never finishes loading (the
five-minute window.ready timeouts of 12 Dec). use(context) serves those files to a Playwright browser context from a disk cache instead,
downloading each one the first time it's asked for. If a download fails, the request goes to the network as before.
In a test:  sys.path.insert(0, str(pathlib.Path(__file__).parent)); import cdn_cache; ... cdn_cache.use(ctx)"""
import hashlib, os, pathlib, urllib.request

CACHE = pathlib.Path(os.environ.get("LOCALAPPDATA") or pathlib.Path.home()) / "wh-cdn-cache"


def _file(url):
    return CACHE / (hashlib.sha1(url.encode()).hexdigest()[:12] + "_" + url.rsplit("/", 1)[-1].split("?")[0])


def fetch(url):
    p = _file(url)
    if not p.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(url, headers={"User-Agent": "test-cache"})
        with urllib.request.urlopen(req, timeout=30) as r:
            data = r.read()
        tmp = p.with_name(p.name + ".part")
        tmp.write_bytes(data)
        tmp.replace(p)
    return p.read_bytes()


def use(ctx):
    def handle(route):
        url = route.request.url
        try:
            body = fetch(url)
        except Exception:
            return route.continue_()
        kind = "application/javascript" if url.split("?")[0].endswith(".js") else "application/octet-stream"
        route.fulfill(status=200, body=body, headers={"content-type": kind, "access-control-allow-origin": "*"})
    ctx.route("https://cdn.jsdelivr.net/**", handle)
