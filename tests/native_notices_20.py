"""Actual browser notice/source UI; native export bridge explicitly mocked."""
import hashlib,json,shutil,tempfile
from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]


def main():
 with tempfile.TemporaryDirectory() as folder:
  out=Path(folder);notice=out/'native-notices';(notice/'crates').mkdir(parents=True)
  for name in ('index.html','notices.js'):shutil.copyfile(ROOT/'apps/native-20/notice-ui'/name,notice/name)
  runtime=out/'releases/v2.0/runtime.js';runtime.parent.mkdir(parents=True);shutil.copyfile(ROOT/'releases/v2.0/runtime.js',runtime)
  body='Original source שמע λόγος\x00\r\n'.encode();text='© Author\r\nOriginal permission fixture.\r\n'.encode()
  (notice/'crates/sample.crate').write_bytes(body);(notice/'ARCHIVED-NOTICES.txt').write_bytes(text)
  (notice/'source-index.json').write_text(json.dumps({'sourceCommit':'fixture','noticeSha256':hashlib.sha256(text).hexdigest(),'packages':[
   {'name':'<img src=x onerror=alert(1)>','version':'1.0+1','license':'MIT','reviewStatus':'review-open','path':'crates/sample.crate',
    'sha256':hashlib.sha256(body).hexdigest(),'bytes':len(body),'exportName':'sample-1.0_1.crate'}]}),encoding='utf-8')
  class H(SimpleHTTPRequestHandler):
   def __init__(self,*a,**k):super().__init__(*a,directory=str(out),**k)
   def log_message(self,*a):pass
  server=ThreadingHTTPServer(('127.0.0.1',0),H);Thread(target=server.serve_forever,daemon=True).start()
  try:
   with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    for native,width in ((False,390),(True,390),(True,1280)):
     ctx=browser.new_context(viewport={'width':width,'height':844},accept_downloads=True);page=ctx.new_page();errors=[];outside=[]
     page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:outside.append(r.url) if not r.url.startswith(('http://127.0.0.1:', 'blob:')) else None)
     page.add_init_script('window.calls=[];'+('window.__TAURI__={core:{invoke:async(cmd,args)=>{calls.push({cmd,args});if(cmd==="runtime_info")return {native:true,os:"windows",arch:"x86_64",version:"2.0.0"};if(cmd==="save_export")return "C:/fixture/source.crate"}}};' if native else ''))
     page.goto(f'http://127.0.0.1:{server.server_port}/native-notices/index.html');page.wait_for_selector('article button')
     before=page.evaluate('localStorage.setItem("parallel-reader-notes-v1","preserved שמע");localStorage.getItem("parallel-reader-notes-v1")')
     assert page.locator('img').count()==0;assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
     page.get_by_role('button',name='Read included licence texts').click();page.wait_for_selector('#notice-text:visible')
     assert page.locator('#notice-text').text_content()==text.decode()
     page.locator('#search').fill('absent');assert page.locator('article').count()==0;page.locator('#search').fill('')
     if native:
      page.once('dialog',lambda d:d.accept());page.get_by_role('button',name='Download original source').click()
      page.wait_for_function('calls.some(c=>c.cmd==="save_export")');assert bytes(page.evaluate('calls.find(c=>c.cmd==="save_export").args.bytes'))==body
     else:
      with page.expect_download() as download:page.get_by_role('button',name='Download original source').click()
      assert Path(download.value.path()).read_bytes()==body
     assert page.evaluate('localStorage.getItem("parallel-reader-notes-v1")')==before
     (notice/'crates/sample.crate').write_bytes(b'changed')
     count=page.evaluate('calls.filter(c=>c.cmd==="save_export").length')
     page.get_by_role('button',name='Download original source').click();page.wait_for_function('document.querySelector("#status").textContent.includes("checksum did not match")')
     assert page.evaluate('calls.filter(c=>c.cmd==="save_export").length')==count
     (notice/'crates/sample.crate').write_bytes(body)
     assert not errors,errors;assert not outside,outside;ctx.close()
    browser.close()
   print('PASS local notices: 390/1280px, literal metadata, exact CRLF/Unicode notices, actual source download, exact-byte native export dispatch (mocked), checksum rejection, preserved Notes, no outside requests')
  finally:server.shutdown()


if __name__=='__main__':main()
