"""Chromium regression with preserved Genesis SQLite; no source reimport or paid CI."""
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright
import argparse,json,hashlib


def run(site,export,upstream=None):
    upstream_data=json.loads(Path(upstream).read_text()) if upstream else None
    upstream_count=len(upstream_data.get('source_verse',upstream_data)['occurrences']) if upstream else None
    candidate_format=bool(upstream_data and upstream_data.get('format')=='davarqadosh-original-candidate-concordance/1')
    site=Path(site).resolve();results=[]
    class Handler(SimpleHTTPRequestHandler):
        def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(site),**kwargs)
        def log_message(self,*args):pass
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler);Thread(target=server.serve_forever,daemon=True).start()
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
            for width in [390,1280]:
                ctx=browser.new_context(viewport={'width':width,'height':900},has_touch=width==390)
                page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
                page.goto(f'http://127.0.0.1:{server.server_port}/#book=GEN&chapter=1&verse=1')
                page.wait_for_function('window.DavarQadosh?.book?.manifest.book==="GEN"',timeout=60000)
                page.select_option('#comparison','')
                first=page.locator('.word').first;assert first.inner_text()=='בְּרֵאשִׁ֖ית'
                if width==390:first.tap()
                else:first.focus();page.keyboard.press('Enter')
                page.wait_for_selector('#study .token-id');assert 'Gen.1.1:1:0' in page.locator('#study').inner_text()
                assert 'Pending: this occurrence' in page.locator('#study').inner_text()
                assert page.evaluate('''()=>{const b=DavarQadosh.book;return [...document.querySelectorAll('.verse')].every(n=>n.querySelector('.source').textContent===b.verses.find(v=>v.chapter==='1'&&v.verse_label===n.dataset.verse).display_text)}''')
                assert page.locator('.source').first.get_attribute('dir')=='rtl'
                page.locator('#concordance-export input').set_input_files(export)
                page.wait_for_function("document.getElementById('concordance-export').textContent.includes('8 words with candidates')")
                assert '0 with stored reviewed labels' in page.locator('#concordance-export').text_content()
                if upstream:
                    page.locator('#concordance-export input').set_input_files(upstream)
                    page.wait_for_function("n=>document.getElementById('concordance-export').textContent.includes(n+' original publisher word rows')",arg=upstream_count)
                    assert '0 adopted contextual assignments' in page.locator('#concordance-export').text_content()
                    if candidate_format: assert page.locator('#concordance-export').text_content().count('Original candidate — pending independent review')==upstream_count
                first.click();assert 'Gen.1.1:1:0' in page.locator('#study').inner_text()
                result=page.evaluate('''async()=>{const m=DavarQadosh.book.manifest,r=await fetch('packs/GEN.wlexpack'),b=new Uint8Array(await r.arrayBuffer());b[120]^=1;try{await LexicalPackReader.open(b,m);return 'accepted'}catch(e){return e.message}}''')
                assert 'checksum' in result.lower()
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),page.evaluate("({root:document.documentElement.scrollWidth,inner:innerWidth,items:[...document.querySelectorAll('body *')].filter(e=>e.scrollWidth>e.clientWidth+1).slice(0,15).map(e=>({tag:e.tagName,id:e.id,width:e.clientWidth,scroll:e.scrollWidth,cls:e.className,text:e.textContent.slice(0,60)}))})")
                if width==1280:
                    variant=page.evaluate("DavarQadosh.book.tokens.find(t=>t.attestation==='qere')?.id")
                    if variant:
                        page.evaluate('(id)=>DavarQadosh.study(id)',variant);assert variant in page.locator('#study').inner_text()
                    page.click('#save');page.wait_for_function('document.querySelector("#status").textContent.includes("saved offline")',timeout=60000)
                    page.wait_for_function('navigator.serviceWorker.controller!==null',timeout=15000)
                    ctx.set_offline(True);page.reload();page.wait_for_function('window.DavarQadosh?.book?.manifest.book==="GEN"',timeout=60000)
                    page.wait_for_selector('.word');assert page.locator('#concordance-export input').count()==1
                    # Local JSON can be reopened offline; no source upload or remote fetch is required.
                    page.locator('#concordance-export input').set_input_files(export)
                    page.wait_for_function("document.getElementById('concordance-export').textContent.includes('8 words with candidates')")
                    if upstream:
                        page.locator('#concordance-export input').set_input_files(upstream)
                        page.wait_for_function("n=>document.getElementById('concordance-export').textContent.includes(n+' original publisher word rows')",arg=upstream_count)
                        assert '0 adopted contextual assignments' in page.locator('#concordance-export').text_content()
                        if candidate_format: assert page.locator('#concordance-export').text_content().count('Original candidate — pending independent review')==upstream_count
                    ctx.set_offline(False)
                assert not errors,errors
                results.append({'width':width,'keyboard_or_touch':True,'exact_source_projection':True,'stable_word_lookup':True,'corrupt_pack_rejected':True,'greek_export_coexists':True,'original_source_export_coexists':bool(upstream),'original_source_word_rows':upstream_count,'candidate_format_checked':candidate_format,'offline_reload_and_local_export':width==1280,'page_errors':errors})
                ctx.close()
            browser.close()
    finally:server.shutdown()
    return {'genesis_manifest':json.loads((site/'packs/GEN.manifest.json').read_text()),'checks':results,'scope':'Full preserved Genesis pack plus derived and optional original-source single-verse exports; not 39-book/physical-device/parallel-sidecar/full maintained-release regression','paid_ci_runs_started':0,'source_reimports':0,'independent_approvals':0}


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--site',required=True);p.add_argument('--export',required=True);p.add_argument('--report');p.add_argument('--upstream');a=p.parse_args();result=run(a.site,a.export,a.upstream)
    if a.report:Path(a.report).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
