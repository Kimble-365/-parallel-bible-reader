"""Original/derived export scope checks in the maintained Study bridge harness."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright


def run(derived,upstream,alternate,missing=None,composite=None,components=None,candidates=None):
    root=Path(__file__).resolve().parents[2];module=(root/'davarqadosh/concordance-viewer.js').read_text();bridge=(root/'davarqadosh/reader-integration.js').read_text();results=[]
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
        for width in [390,1280]:
            ctx=browser.new_context(viewport={'width':width,'height':900},has_touch=width==390);page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
            html='''<!doctype html><html lang="en"><head><meta charset="utf-8"></head><body><div id="verses"></div><button id="menu-study" onclick="document.getElementById('study-dialog').showModal()">Study</button><dialog id="study-dialog"><h2 id="study-title"></h2><p id="study-status"></p><div id="study-content"></div></dialog><script>window.ReaderLayoutReady=Promise.resolve()</script><script src="/davarqadosh/reader-integration.js"></script></body></html>'''
            def route(r):
                url=r.request.url
                if url.endswith('concordance-viewer.js'):r.fulfill(content_type='application/javascript',body=module)
                elif url.endswith('reader-integration.js'):r.fulfill(content_type='application/javascript',body=bridge)
                elif url=='https://reader.test/':r.fulfill(content_type='text/html',body=html)
                else:r.abort()
            page.route('https://reader.test/**',route);page.goto('https://reader.test/');page.wait_for_function('!!window.DavarQadoshConcordance')
            page.get_by_role('button',name='Study',exact=True).click();page.get_by_role('button',name='Open verse concordance export').click()
            file=page.locator('input[type=file]');file.set_input_files(derived)
            page.wait_for_function("document.getElementById('study-content').textContent.includes('8 words with candidates')")
            file.set_input_files(upstream)
            page.wait_for_function("document.getElementById('study-content').textContent.includes('8 original publisher word rows')")
            body=page.locator('#study-content').text_content();assert '0 adopted contextual assignments' in body and '8 related-view research attachments, not adopted' in body
            assert body.count('Related-view candidate — not adopted for original occurrence')==8
            assert 'Mat.1.1#01=NKO' in body and 'G0976' in body and 'N-NSF' in body
            page.evaluate("document.querySelectorAll('#study-content details').forEach(e=>e.open=true)")
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
            previous=page.locator('#study-content > div').inner_html();bad=json.loads(Path(upstream).read_text());bad['occurrences'][0]['cross_view_research'][0]['adopted_for_original_occurrence']=True
            file.set_input_files({'name':'bad-adoption.json','mimeType':'application/json','buffer':json.dumps(bad).encode()})
            page.wait_for_function("document.getElementById('study-content').textContent.includes('Previously opened concordance retained')")
            assert page.locator('#study-content > div').inner_html()==previous
            malicious=json.loads(Path(upstream).read_text());malicious['dictionary_inventory'][0]['publisher_fields'][7]='<img src=x onerror="window.injectionExecuted=true">'
            file.set_input_files({'name':'inert-publisher.json','mimeType':'application/json','buffer':json.dumps(malicious).encode()})
            page.wait_for_function("document.getElementById('study-content').textContent.includes('<img src=x')")
            assert page.locator('#study-content img').count()==0 and not page.evaluate('!!window.injectionExecuted')
            file.set_input_files(alternate)
            page.wait_for_function("document.getElementById('study-content').textContent.includes('Mat.15.6{15.5} — original source')")
            assert '11 original publisher word rows' in page.locator('#study-content').text_content()
            if missing:
                file.set_input_files(missing);page.wait_for_function("document.getElementById('study-content').textContent.includes('1 missing exact keys')");assert 'Missing exact dictionary key — unresolved.' in page.locator('#study-content').text_content()
            if composite:
                file.set_input_files(composite);page.wait_for_function("document.getElementById('study-content').textContent.includes('1 composite/unparsed tags')");assert 'No surface segments inferred.' in page.locator('#study-content').text_content()
            if components:
                file.set_input_files(components)
                page.wait_for_function("document.getElementById('study-content').textContent.includes('2 publisher annotation units across 1 words')")
                body=page.locator('#study-content').text_content()
                assert body.count('Greek surface span unavailable. Contextual meaning unreviewed.')==2
                assert 'Publisher annotation units — not surface segments' in body and '1 composite/unparsed tags' in body
                page.evaluate("document.querySelectorAll('#study-content details').forEach(e=>e.open=true)")
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
                previous=page.locator('#study-content > div').inner_html()
                bad=json.loads(Path(components).read_text());word=next(w for w in bad['occurrences'] if w['publisher_annotation_components']);word['publisher_annotation_components']['units'][0]['surface_start']=0
                file.set_input_files({'name':'bad-surface.json','mimeType':'application/json','buffer':json.dumps(bad).encode()})
                page.wait_for_function("document.getElementById('study-content').textContent.includes('Previously opened concordance retained')")
                assert page.locator('#study-content > div').inner_html()==previous
                malicious=json.loads(Path(components).read_text());malicious['publisher_component_dictionary_inventory'][0]['publisher_fields'][7]='<img src=x onerror="window.componentInjection=true">'
                file.set_input_files({'name':'inert-component.json','mimeType':'application/json','buffer':json.dumps(malicious).encode()})
                page.wait_for_function("document.getElementById('study-content').textContent.includes('<img src=x')")
                assert page.locator('#study-content img').count()==0 and not page.evaluate('!!window.componentInjection')
            if candidates:
                file.set_input_files(candidates)
                page.wait_for_function("document.getElementById('study-content').textContent.includes('8 original-occurrence candidates')")
                body=page.locator('#study-content').text_content()
                assert body.count('Original candidate — pending independent review')==8
                assert body.count('Related-view candidate — not adopted for original occurrence')==8
                assert '7 editorial senses · 0 independently approved meanings' in body
                sections=page.locator('#study-content').get_by_role('heading',name='Original candidate — pending independent review',exact=True,include_hidden=True).locator('..')
                assert sections.count()==8, {'candidate_sections':sections.count(),'headings':page.locator('#study-content h4').all_text_contents()}
                assert 'David (#06)' in sections.nth(4).text_content() and 'Abraham (#08)' in sections.nth(6).text_content()
                page.evaluate("document.querySelectorAll('#study-content details').forEach(e=>e.open=true)")
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
                previous=page.locator('#study-content > div').inner_html();bad=json.loads(Path(candidates).read_text());bad['candidate_layer']['occurrence_links'][0]['status']='reviewed'
                file.set_input_files({'name':'bad-candidate-review.json','mimeType':'application/json','buffer':json.dumps(bad).encode()})
                page.wait_for_function("document.getElementById('study-content').textContent.includes('Previously opened concordance retained')")
                assert page.locator('#study-content > div').inner_html()==previous
                malicious=json.loads(Path(candidates).read_text());malicious['candidate_layer']['occurrence_links'][0]['decision']['rationale']+='<img src=x onerror="window.candidateInjection=true">'
                file.set_input_files({'name':'inert-candidate.json','mimeType':'application/json','buffer':json.dumps(malicious).encode()})
                page.wait_for_function("document.getElementById('study-content').textContent.includes('<img src=x')")
                assert page.locator('#study-content img').count()==0 and not page.evaluate('!!window.candidateInjection')
            file.set_input_files(derived)
            page.wait_for_function("document.getElementById('study-content').textContent.includes('8 words with candidates')")
            assert not errors,errors
            results.append({'width':width,'derived_and_original_formats':True,'original_adopted_senses':0,'unadopted_related_drafts':8,'literal_alternate_versification':True,'bad_adoption_retains_previous_view':True,'source_markup_inert':True,'expanded_details_fit_width':True,'real_missing_and_composite_examples':bool(missing and composite),'publisher_components_explicit':bool(components),'bad_component_span_retains_view':bool(components),'component_markup_inert':bool(components),'original_candidates_separate_from_derived_drafts':bool(candidates),'original_rationales_match_word_positions':bool(candidates),'bad_candidate_review_retains_view':bool(candidates),'candidate_markup_inert':bool(candidates),'page_errors':errors});ctx.close()
        browser.close()
    return {'checks':results,'scope':'Minimal maintained Study-dialog harness at 390/1280px; full maintained release, physical devices, whole-stream browsing and book-shard integration not asserted'}


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--derived',required=True);p.add_argument('--upstream',required=True);p.add_argument('--alternate',required=True);p.add_argument('--report');p.add_argument('--missing');p.add_argument('--composite');p.add_argument('--components');p.add_argument('--candidates');a=p.parse_args();result=run(a.derived,a.upstream,a.alternate,a.missing,a.composite,a.components,a.candidates)
    if a.report:Path(a.report).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
