"""Run against the patched 1.30 checkout served on loopback."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
root = Path(__file__).parent
fixture = root/'generated/JHN.rk-revision-demo.json.gz'
url = sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8765'
with sync_playwright() as pw:
    browser = pw.chromium.launch(args=['--no-sandbox'])
    context=browser.new_context()
    page=context.new_page()
    page.goto(url+'/releases/v1.30/?edition=fin-kr1938&compare3=engwebp#JHN.3.16')
    select=page.locator('#compare3')
    opt=select.locator('option[value="rk-revision-demo"]')
    expect(select).to_have_value('engwebp')
    expect(opt).to_have_count(0)
    page.locator('#rk-revision-file').set_input_files(fixture)
    control=page.locator('#rk-revision-enabled')
    expect(control).to_be_enabled()
    expect(opt).to_have_count(0)
    control.evaluate('(el) => {el.closest("details").open = true; el.closest("details").parentElement.closest("details")?.setAttribute("open","");}')
    control.check(force=True)
    expect(opt).to_have_count(1)
    select.select_option('rk-revision-demo',force=True)
    expect(page.locator('#verses')).to_contain_text('RK-DEMO-001')
    assert page.locator('#primary').input_value() == 'fin-kr1938'
    assert 'rk-revision-demo' not in page.evaluate('ReaderStateUrl()')
    control.uncheck(force=True)
    expect(select).to_have_value('engwebp')
    expect(opt).to_have_count(0)
    expect(page.locator('#verses')).not_to_contain_text('RK-DEMO-001')
    page.goto(url+'/releases/v1.30/?edition=fin-kr1938&compare3=rk-revision-demo#JHN.3.16')
    expect(opt).to_have_count(0)
    expect(page.locator('#heading')).to_contain_text('3')
    expect(page.locator('#verses')).not_to_contain_text('RK-DEMO-001')
    print('PBR Chromium: import, opt-in, Text 4, restore, deep link OK')
