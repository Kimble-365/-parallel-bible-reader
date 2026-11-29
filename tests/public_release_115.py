"""Verify deployed Pages bytes after the main URL switches to the new release."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin
import urllib.request,hashlib,os,re,time
ROOT=Path(__file__).resolve().parents[1];VERSION=os.environ.get('READER_VERSION','1.15');APP=ROOT/'releases'/('v'+VERSION);BASE='https://kimble-365.github.io/-parallel-bible-reader/';SHA=os.environ.get('GITHUB_SHA','verify-115')
def fetch(path):
 req=urllib.request.Request(urljoin(BASE,path)+'?verify='+SHA,headers={'Cache-Control':'no-cache','User-Agent':'ParallelBibleReader-release-verification'})
 with urllib.request.urlopen(req,timeout=45) as r:
  assert r.status==200;return r.read()
expected=(ROOT/'index.html').read_bytes();deadline=time.monotonic()+300
while True:
 try:
  if fetch('index.html')==expected:break
 except Exception as e:print('Deployment pending:',str(e),flush=True)
 if time.monotonic()>=deadline:raise RuntimeError('The current Pages root did not reach the expected commit within five minutes')
 time.sleep(10)
paths={'index.html','legacy/index.html','releases/index.html'}
for value in re.findall(r"'([^']+)'",(APP/'sw.js').read_text().split('const ASSETS=[',1)[1].split('];',1)[0]):
 p=(APP/value).resolve()
 if p.is_dir():p=p/'index.html'
 paths.add(str(p.relative_to(ROOT)))
if VERSION in ['1.27','1.28','1.29','1.30']:paths.add('releases/v'+VERSION+'/lxxl-source-register.jsonl')
for v in ['1.14','1.15']:
 for folder in ['extra-data','sources']:
  for p in (ROOT/'releases'/('v'+v)/folder).iterdir():
   if p.is_file():paths.add(str(p.relative_to(ROOT)))
paths.add('releases/v1.13/extra-data/JHN.js')
if VERSION in ['1.19','1.20','1.21','1.22','1.23','1.24','1.25','1.26','1.27','1.28','1.29','1.30']:
 for p in (ROOT/'releases/v1.19/ruby-data').iterdir():
  if p.is_file():paths.add(str(p.relative_to(ROOT)))
if VERSION in ['1.18','1.19','1.20','1.21','1.22','1.23','1.24','1.25','1.26','1.27','1.28','1.29','1.30']:
 for folder in ['packed-data','japanese-data','sources']:
  for p in (ROOT/'releases/v1.18'/folder).iterdir():
   if p.is_file():paths.add(str(p.relative_to(ROOT)))
if VERSION in ['1.25','1.26','1.27','1.28','1.29','1.30']:
 for folder in ['syriac-data','syriac-index','syriac-lexicon','sources']:
  for p in ((ROOT/'releases/v1.25' if VERSION in ('1.26','1.27','1.28','1.29','1.30') and folder!='sources' else APP)/folder).rglob('*'):
   if p.is_file():paths.add(str(p.relative_to(ROOT)))
if VERSION in ['1.28','1.29','1.30']:
 for folder in ['study-data','sources/tsk']:
  for p in (APP/folder).rglob('*'):
   if p.is_file():paths.add(str(p.relative_to(ROOT)))

def check(path):
 expected_hash=hashlib.sha256((ROOT/path).read_bytes()).digest();until=time.monotonic()+180
 while True:
  try:
   data=fetch(path)
   if hashlib.sha256(data).digest()==expected_hash:return path
   problem=AssertionError('Published bytes have not reached this commit: '+path)
  except Exception as e:problem=e
  if time.monotonic()>=until:raise problem
  time.sleep(5)
with ThreadPoolExecutor(max_workers=4) as pool:results=list(pool.map(check,sorted(paths)))
assert ("'releases/v"+VERSION+"/'").encode() in fetch('index.html')
print('PASS: live Pages root is '+VERSION+';',len(results),'public files HTTP 200 and byte-identical, including app shell, reused texts, all new book bundles and source archives; verification commit',SHA,flush=True)
