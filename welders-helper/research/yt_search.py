"""List YouTube search results (id, title, channel, length). Usage: python yt_search.py "<query>" [...]"""
import sys, json, re, urllib.parse
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(locale="en-US")
    for q in sys.argv[1:]:
        pg.goto("https://www.youtube.com/results?search_query=" + urllib.parse.quote(q), wait_until="domcontentloaded")
        pg.wait_for_timeout(2500)
        if "consent" in pg.url: print("CONSENT PAGE:", pg.url); break
        data = pg.evaluate("JSON.stringify(window.ytInitialData||null)")
        print("==", q)
        if data == "null": print("no data; page title:", pg.title()); continue
        seen = 0
        for m in re.finditer(r'"videoRenderer":\{"videoId":"([\w-]{11})"', data):
            vid = m.group(1); chunk = data[m.end():m.end()+4000]
            t = re.search(r'"title":\{"runs":\[\{"text":"(.*?)"\}', chunk); c = re.search(r'"ownerText":\{"runs":\[\{"text":"(.*?)"', chunk)
            ln = re.search(r'"lengthText":\{.*?"simpleText":"([\d:]+)"', chunk)
            print(vid, "|", t and t.group(1), "|", c and c.group(1), "|", ln and ln.group(1)); seen += 1
            if seen >= 8: break
    b.close()
