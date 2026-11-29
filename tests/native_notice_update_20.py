"""Existing cached 2.0 app must receive local-notice access after an explicit update."""
from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
# Fixture bytes pinned to the previous 2.0 shell commit 5ad95f9b42a6c51baf5cfb706e860ca3c142aeed.

def main():
    old={name:(ROOT/'tests/fixtures/native-notices20'/name).read_bytes() for name in ['sw.js','apps.html','runtime.js']}
    current=False
    class H(SimpleHTTPRequestHandler):
        def __init__(self,*a,**k):super().__init__(*a,directory=str(ROOT),**k)
        def log_message(self,*a):pass
        def do_GET(self):
            name=urlsplit(self.path).path.removeprefix('/releases/v2.0/')
            if not current and name in old:
                data=old[name];self.send_response(200);self.send_header('Content-Type','text/html' if name.endswith('.html') else 'text/javascript');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
            else:super().do_GET()
    server=ThreadingHTTPServer(('127.0.0.1',0),H);Thread(target=server.serve_forever,daemon=True).start()
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);ctx=browser.new_context(viewport={'width':390,'height':844});page=ctx.new_page()
            page.add_init_script('window.__TAURI__={core:{invoke:async cmd=>cmd==="runtime_info"?{native:true,os:"windows",arch:"x86_64",version:"2.0.0"}:undefined}}')
            base=f'http://127.0.0.1:{server.server_port}/releases/v2.0/'
            page.goto(base+'?edition=engwebp&compare1=&compare2=&compare3=#JHN.3.16');page.wait_for_function('window.ReaderVerseActions');page.wait_for_function('!!navigator.serviceWorker.controller');page.evaluate('localStorage.setItem("parallel-reader-notes-v1","preserved שמע")')
            page.evaluate('async()=>await (await caches.open("reader-salkinson-hebsg-upgrade-fixture")).put("kept-source",new Response("original saved source"))')
            page.goto(base+'apps.html');page.wait_for_selector('#runtime-summary');assert page.locator('#native-notices-link').count()==0
            current=True
            updated=page.evaluate('''async()=>{const r=await navigator.serviceWorker.getRegistration();await r.update();if(r.installing)await new Promise(resolve=>{const w=r.installing;w.addEventListener('statechange',()=>{if(['installed','redundant'].includes(w.state))resolve()})});if(!r.waiting)return false;await new Promise(resolve=>{navigator.serviceWorker.addEventListener('controllerchange',resolve,{once:true});r.waiting.postMessage({type:'ACTIVATE_UPDATE'})});return true}''')
            assert updated,'Changed app assets have no new waiting service worker; old cached licence menu remains'
            page.reload();page.wait_for_selector('#native-notices-link:visible');assert page.locator('#native-notices-link a').get_attribute('href')=='../../native-notices/index.html'
            assert page.evaluate('localStorage.getItem("parallel-reader-notes-v1")')=='preserved שמע'
            assert page.evaluate('async()=>await (await (await caches.open("reader-salkinson-hebsg-upgrade-fixture")).match("kept-source")).text()')=='original saved source'
            browser.close()
        print('PASS cached 2.0 upgrade: explicit worker activation exposes native licence/source menu and preserves Notes and saved-source cache')
    finally:server.shutdown()

if __name__=='__main__':main()
