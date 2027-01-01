from playwright.sync_api import sync_playwright
from pathlib import Path
import os
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from functools import partial
import urllib.request
ROOT=Path(__file__).resolve().parents[1]
serv=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
Thread(target=serv.serve_forever,daemon=True).start()
base=f"http://127.0.0.1:{serv.server_port}/"
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get("CHROMIUM_EXECUTABLE"))
 for origin in [ROOT.as_uri()+"/",base]:
  for width in [375,1440]:
   ctx=b.new_context(viewport={"width":width,"height":900},offline=origin.startswith("file:"))
   attempted=[]
   ctx.on("request",lambda req: attempted.append(req.url) if not req.url.startswith(origin) else None)
   for f,lang in [("index.html","en"),("ms.html","ms"),("zh.html","zh-Hans")]:
    page=ctx.new_page()
    page.goto(origin+f)
    assert page.locator("html").get_attribute("lang")==lang
    assert page.locator("main").is_visible()
    assert page.locator(".stock-roster").evaluate("(el)=>getComputedStyle(el).display")=="grid", (origin,f,"CSS not loaded")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"),(origin,f,width)
    for d in page.locator('details').all():
      assert not d.get_attribute('open')
      d.locator("summary").focus()
      page.keyboard.press('Enter')
      assert d.evaluate("(el)=>el.open")
      assert d.locator('p').first.is_visible()
    nextf={"index.html":"ms.html","ms.html":"zh.html","zh.html":"index.html"}[f]
    page.locator(f'nav a[href="{nextf}"]').click()
    assert page.url==origin+nextf
    assert page.locator('a[href="stock-practice-labels-scale.pdf"]').evaluate("(el)=>el.href")==origin+"stock-practice-labels-scale.pdf"
    page.close()
   assert not attempted,attempted
   ctx.close()
   print("PASS",origin.split(":")[0],width,"three pages, six keyboard details, localization links, no outside requests")
 b.close()
assert urllib.request.urlopen(base+"stock-practice-labels-scale.pdf").read()==(ROOT/"stock-practice-labels-scale.pdf").read_bytes()
serv.shutdown()
