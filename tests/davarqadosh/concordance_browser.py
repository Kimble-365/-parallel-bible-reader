"""Bounded viewer/Study-dialog checks; reuse an existing export, never rebuild packs."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright


def run(export, browser='/usr/bin/chromium'):
    root=Path(__file__).resolve().parents[2]
    module=(root/'davarqadosh/concordance-viewer.js').read_text()
    bridge=(root/'davarqadosh/reader-integration.js').read_text()
    export=Path(export)
    with sync_playwright() as p:
        chromium=p.chromium.launch(executable_path=browser,headless=True,args=['--no-sandbox'])
        page=chromium.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        html='''<!doctype html><html lang="en"><head><meta charset="utf-8"></head><body><div id="verses"></div><button id="menu-study" onclick="document.getElementById('study-dialog').showModal()">Study</button><dialog id="study-dialog"><h2 id="study-title"></h2><p id="study-status"></p><div id="study-content"></div></dialog><script>window.ReaderLayoutReady=Promise.resolve()</script><script src="/davarqadosh/reader-integration.js"></script></body></html>'''
        def route(r):
            url=r.request.url
            if url.endswith('concordance-viewer.js'):r.fulfill(content_type='application/javascript',body=module)
            elif url.endswith('reader-integration.js'):r.fulfill(content_type='application/javascript',body=bridge)
            elif url=='https://reader.test/':r.fulfill(content_type='text/html',body=html)
            else:r.abort()
        page.route('https://reader.test/**',route);page.goto('https://reader.test/')
        page.wait_for_function('!!window.DavarQadoshConcordance')
        page.get_by_role('button',name='Study',exact=True).click()
        page.get_by_role('button',name='Open verse concordance export').click()
        page.locator('input[type=file]').set_input_files(export)
        page.wait_for_function("document.getElementById('study-content').textContent.includes('8 words with candidates')")
        body=page.locator('#study-content').text_content()
        assert '0 with stored reviewed labels' in body and '0 direct segment assignments' in body
        assert body.count('Candidate — pending independent review')==8, (body.count('Candidate — pending independent review'),body[-2000:])
        assert 'oneway-tagnt-omf:' in body and 'G0976' in body and 'N-NSF' in body
        assert page.locator('#study-content img').count()==0
        old=page.locator('#study-content > div').inner_html()
        bad=json.loads(export.read_text());bad['occurrences'][1]['id']=bad['occurrences'][0]['id']
        page.locator('input[type=file]').set_input_files({'name':'invalid.json','mimeType':'application/json','buffer':json.dumps(bad).encode()})
        page.wait_for_function("document.getElementById('study-content').textContent.includes('Previously opened concordance retained')")
        assert page.locator('#study-content > div').inner_html()==old
        # Any source markup is source text, never an HTML instruction.
        malicious=json.loads(export.read_text());malicious['occurrences'][0]['contextual_assignments'][0]['sense']['definition']='<img src=x onerror="window.injectionExecuted=true">'
        page.locator('input[type=file]').set_input_files({'name':'inert.json','mimeType':'application/json','buffer':json.dumps(malicious).encode()})
        page.wait_for_function("document.getElementById('study-content').textContent.includes('<img src=x')")
        assert page.locator('#study-content img').count()==0 and not page.evaluate('!!window.injectionExecuted')
        assert not errors,errors
        chromium.close()
    return {'maintained_study_dialog':'passed','real_export_words':8,'candidates':8,'stored_reviewed_labels':0,'direct_segment_assignments':0,'invalid_import_retains_previous_view':True,'source_markup_inert':True,'page_errors':errors,'scope':'Optional viewer and minimal maintained-reader bridge harness; full corpus packs, physical devices and production deployment not tested'}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--export',required=True);parser.add_argument('--browser',default='/usr/bin/chromium');parser.add_argument('--report')
    a=parser.parse_args();result=run(a.export,a.browser)
    if a.report:Path(a.report).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
