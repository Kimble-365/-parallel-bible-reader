"""Pin source identities; reproduce every RK row/pack and preserve the old baseline."""
from pathlib import Path
import sys,json,gzip,hashlib,subprocess,zipfile
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'tools/local'))
from import_rk_20 import parse,fragment,SOURCE_SHA,IMP_SHA,BOOK_CODES,compact
def js(p):return json.loads(p.read_text().split('=',1)[1].rstrip(';\n'))
def sha(b):return hashlib.sha256(b).hexdigest()
arc=R/'original-documents/reference-editions/raamattu-kansalle-2012'
assert sha((arc/'FinRK-1.8.3.zip').read_bytes())==SOURCE_SHA
raw=gzip.decompress((arc/'FinRK-1.8.3.imp.gz').read_bytes());assert sha(raw)==IMP_SHA
with zipfile.ZipFile(arc/'FinRK-1.8.3.zip') as z:
 assert z.testzip() is None
 assert z.read('mods.d/finrk.conf')==(arc/'finrk.conf').read_bytes()==(R/'releases/v2.0/sources/rk2012/finrk.conf.txt').read_bytes()
books=parse(raw.decode());manifest=js(R/'releases/v2.0/rk-manifest.js');assert list(manifest)==BOOK_CODES
notes=titles=rows=0
for code,source in books.items():
 p=R/f'releases/v2.0/rk-data/{code}.json.gz';packed=p.read_bytes();data=gzip.decompress(packed);m=manifest[code]
 assert len(data)==m['bytes'] and sha(data)==m['sha256']
 assert len(packed)==m['packed_bytes'] and sha(packed)==m['packed_sha256']
 assert gzip.compress(data,mtime=0)==packed
 assert json.loads(data)=={'book':code,'editions':{'fin-rk2012':source}}
 assert data==compact(json.loads(data)).encode()
 for r in source:
  assert ''.join(x['text'] for x in r[7]['runs'])==r[2]
  assert all(x.get('style') in (None,'italic','small-caps') for x in r[7]['runs'])
  notes+=len(r[7]['notes']);titles+=len(r[7]['titles']);rows+=1
assert (rows,notes,titles)==(31290,13873,3031)
catalog=js(R/'releases/v2.0/catalog.js');base=js(R/'releases/v1.28/catalog.js');by={e['id']:e for e in catalog['editions']}
assert len(by)==len(catalog['editions'])==201
assert len(base['editions'])==84 and all(by[e['id']]==e for e in base['editions'])
assert len([e for e in by.values() if e.get('data_group')=='europe-english-1.29'])==116
assert len(by['fin-rk2012']['positions'])==1189
directory=js(R/'releases/v2.0/translations/metadata.js');assert len([e for e in directory if e['id']=='fin-rk2012'])==1
# Notes must not become Scripture or heading words, while punctuation/tails survive.
text,extra=fragment('A<note type="study">Not Bible text.</note> B <divineName>Herra</divineName> <hi type="italic">sana</hi>.<title type="sub">Title<note type="crossReference">Ref</note></title>')
assert text=='A B Herra sana.' and len(extra['notes'])==2 and extra['titles'][0]['text']=='Title'
assert any(r.get('style')=='small-caps' for r in extra['runs'])
assert (R/'releases/v2.0/sources/rk2012/PERMISSION.md').is_file()
sys.path.insert(0,str(R/'tools'));from package_reader_20 import inventory
files=inventory(R);assert all(f'releases/v2.0/rk-data/{code}.json.gz' in files for code in BOOK_CODES)
assert 'releases/v2.0/sources/rk2012/PERMISSION.md' in files
print('PASS: exact original module/raw export; 66 deterministic checksummed packs; 31,290 source records, 13,873 notes, 3,031 headings; all existing 84+116 identities retained; licence, directory and native/package inventory')
