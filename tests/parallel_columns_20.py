"""All four selected texts fit beside each other on desktop/tablet, in both layouts."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
import json
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)
    def log_message(self, *args):
        pass

def main():
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    Thread(target=server.serve_forever, daemon=True).start()
    measurements = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
            for width, height in [(1440,900),(1280,900),(1024,768),(820,1180),(768,1024),(744,1133),(667,375),(390,844)]:
                for layout in ['auto','source']:
                    context = browser.new_context(viewport={'width':width,'height':height})
                    page = context.new_page()
                    errors = []
                    page.on('pageerror', lambda e: errors.append(str(e)))
                    page.goto(f'http://127.0.0.1:{server.server_port}/releases/v2.0/?edition=engwebp&compare1=swe-1917&compare2=fin-kr1938&compare3=nob-1930&layout={layout}&text=original#JHN.3.16')
                    selector = '#verses>.source-pane' if layout=='source' else '#v16 .translation'
                    page.wait_for_selector(selector+' .main-text')
                    boxes = page.locator(selector).evaluate_all('(es)=>es.map(e=>{const b=e.getBoundingClientRect();return {x:b.x,y:b.y,right:b.right,width:b.width}})')
                    assert len(boxes)==4, (width,layout,boxes)
                    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'), (width,layout,'horizontal overflow')
                    assert all(b['x']>=0 and b['right']<=width+1 and b['width']>0 for b in boxes), (width,layout,boxes)
                    if width>650:
                        assert max(b['y'] for b in boxes)-min(b['y'] for b in boxes)<2, (width,layout,'fourth text wrapped',boxes)
                        assert all(boxes[i]['right']<=boxes[i+1]['x']+1 for i in range(3)), (width,layout,boxes)
                    else:
                        assert all(abs(b['x']-boxes[0]['x'])<2 for b in boxes), boxes
                    assert not errors, errors
                    measurements.append({'width':width,'height':height,'layout':layout,'columns':boxes})
                    context.close()
            browser.close()
        print(json.dumps(measurements,indent=2))
        print('PASS: four texts inside viewport in both layouts at seven desktop/tablet sizes; phone retains stacked texts')
    finally:
        server.shutdown()

if __name__=='__main__':
    main()
