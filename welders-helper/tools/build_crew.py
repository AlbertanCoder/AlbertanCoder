"""Builds crew-model.js (window.CREW_GLB = base64 GLB) from the CC0 Quaternius packs in _assets_src/.
Needs a local server in welders-helper:  python -m http.server 8765 --bind 127.0.0.1
Usage: python -I tools/build_crew.py"""
import pathlib, base64
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).resolve().parent.parent
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto("http://127.0.0.1:8765/tools/build_crew.html")
    for _ in range(120):
        pg.wait_for_timeout(1000)
        if pg.evaluate("OUT.done||OUT.err"): break
    out = pg.evaluate("OUT"); b.close()
if out.get("err"): raise SystemExit("build failed: " + out["err"])
glb = base64.b64decode(out["b64"]); (here / "_assets_src" / "crew.glb").write_bytes(glb)
(here / "crew-model.js").write_text(
    "// Crew body (dressed in plain coveralls the game tints) and a beard. Built from CC0 (public domain) models and animations by Quaternius\n"
    "// (Universal Base Characters, Universal Animation Library) with tools/build_crew.py.\n"
    "window.CREW_GLB='" + out["b64"] + "';\n", encoding="ascii")
print("glb", len(glb) // 1024, "KB; crew-model.js", (here / "crew-model.js").stat().st_size // 1024, "KB")
