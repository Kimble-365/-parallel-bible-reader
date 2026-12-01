"""Real reader navigation, source identity, bounded packs and saved offline refs."""
import json,pathlib,threading,urllib.request,urllib.error,hashlib
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[1]
PIN='6a90e1775edc62d14854416701ac6c8912c6714a'
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(ROOT),**kwargs)
 def log_message(self,*args):pass
 def do_GET(self):
  rel=self.path.split('?')[0].lstrip('/');p=ROOT/rel
  if rel and not p.exists() and '..' not in pathlib.PurePosixPath(rel).parts:
   try:
    raw=urllib.request.urlopen('https://raw.githubusercontent.com/Kimble-365/-parallel-bible-reader/'+PIN+'/'+rel.replace('releases/v1.31/','releases/v1.30/'),timeout=35).read();p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(raw)
   except Exception:pass
  super().do_GET()
server=ThreadingHTTPServer(('127.0.0.1',0),Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}/releases/v1.31/'
report={}
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
  for width in [390,1280]:
   context=browser.new_context(viewport={'width':width,'height':900},service_workers='block');page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   page.goto(base+'?edition=fin-rk2012&compare1=fin-rk2012-xrefs&compare2=&compare3=&layout=source#MAT.1.23')
   try:page.wait_for_selector('#s2-v23 a[data-reference-target="ISA.7.14"]',timeout=30000)
   except Exception:
    print('DEBUG',errors,page.locator('#status').inner_text(),page.locator('#reading-feedback').inner_text(),page.locator('#verses').inner_text()[:1000],flush=True)
    print(page.evaluate("async()=>{const d=await ReaderOffline.loadBook('MAT',['fin-rk2012-xrefs'],{partial:true});return {ids:Object.keys(d.editions),unavailable:d.unavailable};}"),flush=True)
    raise
   assert 'neitsyt' in page.locator('#s1-v23').inner_text().lower()
   target_url=page.locator('#s2-v23 a[data-reference-target="ISA.7.14"]').first.get_attribute('href')
   assert 'source1=ISA.7' in target_url and 'source2=ISA.7' in target_url and '#ISA.7.14' in target_url
   page.locator('#s2-v23 a[data-reference-target="ISA.7.14"]').first.click()
   page.wait_for_selector('#s1-v14 .main-text',timeout=90000)
   page.wait_for_function("document.querySelector('#book').value==='ISA'")
   assert 'neitsyt' in page.locator('#s1-v14').inner_text().lower()
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   identities=page.evaluate("""async()=>{const out={};for(const b of ['ISA','JER','LAM']){const d=await ReaderOffline.loadBook(b,['fin-rk2012']);out[b]={count:d.editions['fin-rk2012'].length,start:d.editions['fin-rk2012'][0][2]};}return out;}""")
   assert identities['ISA']['count']==1291 and identities['ISA']['start'].startswith('Jesajan')
   assert identities['JER']['count']==1364 and identities['JER']['start'].startswith('Jeremian')
   assert identities['LAM']['count']==154 and identities['LAM']['start'].startswith('Kuinka')
   ps=page.evaluate("""async()=>{const d=await ReaderOffline.loadBook('PSA',['fin-rk2012-xrefs']);const r=d.editions['fin-rk2012-xrefs'].find(r=>r[0]===44&&r[1]===22);return r[7].native_reference;}""")
   assert ps=='44:23'
   fallback=page.evaluate("""async()=>{const saved=globalThis.DecompressionStream;globalThis.DecompressionStream=undefined;try{const d=await ReaderOffline.loadBook('REV',['fin-rk2012-xrefs']);return d.editions['fin-rk2012-xrefs'].length;}finally{globalThis.DecompressionStream=saved;}}""")
   assert fallback>400
   saved=page.evaluate("""async()=>{await ReaderOffline.download(['fin-rk2012-xrefs']);return (await ReaderOffline.list()).filter(x=>x.id==='fin-rk2012-xrefs').length;}""")
   assert saved==66
   context.set_offline(True)
   offline=page.evaluate("""async()=>{const d=await ReaderOffline.loadBook('GEN',['fin-rk2012-xrefs'],{savedOnly:true});return d.editions['fin-rk2012-xrefs'].length;}""")
   assert offline==1533 and not errors,errors
   report[str(width)]={'click_opens_correct_isaiah_text':True,'three_source_books_correct':True,'psalm_native_to_stored_mapping':True,'pako_fallback':True,'saved_books':saved,'saved_data_read_offline':True,'page_errors':errors}
   context.close()
  context=browser.new_context(service_workers='block');page=context.new_page()
  original=(ROOT/'releases/v1.31/rk2012-xrefs/GEN.json.gz.b64').read_text();bad=('A' if original[0]!='A' else 'B')+original[1:]
  page.route('**/rk2012-xrefs/GEN.json.gz.b64',lambda route:route.fulfill(body=bad,content_type='text/plain'))
  page.goto(base+'?edition=fin-rk2012-xrefs&compare1=&compare2=&compare3=#GEN.1.1');page.wait_for_function("window.ReaderLayoutReady&&document.querySelector('#reading-feedback').textContent.includes('No selected text')",timeout=90000)
  result=page.evaluate("async()=>{const d=await ReaderOffline.loadBook('GEN',['fin-rk2012-xrefs'],{partial:true});return d.unavailable[0].reason;}")
  assert 'checksum mismatch' in result
  report['tampered_pack_rejected']=True;context.close();browser.close()
 out=ROOT/'releases/v1.31/verification/rk2012-xrefs-browser.json';out.parent.mkdir(exist_ok=True);out.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
finally:server.shutdown()
