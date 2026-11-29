"""RK selection, typography, source notes, quotes, saved text, and corrupt-pack rejection."""
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]
class H(SimpleHTTPRequestHandler):
 def __init__(self,*a,**k):super().__init__(*a,directory=str(R),**k)
 def log_message(self,*a):pass
s=ThreadingHTTPServer(('127.0.0.1',0),H);Thread(target=s.serve_forever,daemon=True).start()
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
  base=f'http://127.0.0.1:{s.server_port}/releases/v2.0/'
  for width in [390,768,1280]:
   ctx=browser.new_context(viewport={'width':width,'height':900},permissions=['clipboard-read','clipboard-write']);ctx.add_init_script('window.DecompressionStream=undefined');page=ctx.new_page();page.set_default_timeout(90000);errors=[];external=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:external.append(r.url) if not r.url.startswith('http://127.0.0.1:') else None)
   page.goto(base+'?edition=engwebp&compare1=swe-1917&compare2=fin-kr1938&compare3=fin-rk2012&layout=source&text=original#JHN.3.16');page.wait_for_selector('[data-slot="4"] .main-text');page.locator('#s4-v16').scroll_into_view_if_needed();text=page.locator('#s4-v16 .main-text').inner_text();assert 'Sillä niin on Jumala' in text
   if width>650:
    tops=page.locator('#verses>.source-pane').evaluate_all('(es)=>es.map(e=>e.getBoundingClientRect().top)');assert max(tops)-min(tops)<2
   page.locator('#s4-v16 .translation').click();page.get_by_role('button',name='Copy',exact=True).click();assert '© 2012 Raamattu Kansalle ry' in page.evaluate('navigator.clipboard.readText()')
   page.get_by_role('button',name='Copy to Notes',exact=True).click();assert 'Raamattu Kansalle' in page.locator('#notes-quotes').inner_text();page.click('#notes-close')
   page.goto(base+'?edition=fin-rk2012&compare1=&compare2=&compare3=&layout=auto&text=original#GEN.1.1');page.wait_for_selector('#v1 .main-text');page.wait_for_function('window.ReaderVerseActions');page.locator('#v1 .rk-source-notes summary').click();assert page.locator('#v1 .rk-source-notes').evaluate('(e)=>e.open');assert not page.locator('#verse-actions').is_visible();assert 'Jumalaa tarkoittava' in page.locator('#v1 .rk-source-notes').inner_text();assert 'Elohim' not in page.locator('#v1 .main-text').inner_text();assert 'Luominen' in page.locator('#v1 .rk-source-title').all_inner_texts()
   page.goto(base+'?edition=fin-rk2012&compare1=&compare2=&compare3=&layout=auto#GEN.2.5');page.wait_for_selector('#v5 [data-source-typography="small-caps"]');assert page.locator('#v5 [data-source-typography="small-caps"]').first.evaluate('(e)=>getComputedStyle(e).fontVariantCaps')=='small-caps'
   # Explicit saving retains all 66 books, without migrating or deleting other user stores.
   page.evaluate("localStorage.setItem('rk-test-unrelated-store','retained')")
   page.evaluate("ReaderOffline.download(['fin-rk2012'])");assert len([x for x in page.evaluate('ReaderOffline.list()') if x['id']=='fin-rk2012'])==66
   page.reload();page.wait_for_function('!!navigator.serviceWorker.controller');ctx.set_offline(True)
   page.goto(base+'?edition=fin-rk2012&compare1=&compare2=&compare3=&layout=auto#REV.22.21');page.wait_for_selector('#v21 .main-text');assert 'Herran Jeesuksen armo' in page.locator('#v21 .main-text').inner_text();assert page.evaluate("localStorage.getItem('rk-test-unrelated-store')")=='retained'
   assert not errors,errors;assert not external,external;ctx.close()
  ctx=browser.new_context();page=ctx.new_page();page.goto(base+'?edition=&compare1=&compare2=&compare3=');page.wait_for_function('window.RKTextPacks&&window.ReaderOffline');result=page.evaluate("async()=>{RKTextPacks.GEN.sha256='0'.repeat(64);try{await ReaderOffline.loadBook('GEN',['fin-rk2012']);return 'BAD'}catch(e){return e.message}}")
  assert 'checksum mismatch' in result,result;ctx.close();browser.close()
 print('PASS: RK 390/768/1280px; fourth independent column, attributed copy/Notes, headings/notes separate from Scripture, small capitals, all 66 books saved and Revelation read offline, unrelated store intact, forced JS gzip and checksum rejection')
finally:s.shutdown()
