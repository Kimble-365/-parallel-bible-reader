"""Reproduce licensed RK 2012 packs from pinned CrossWire module/raw SWORD export.

Run mod2imp FinRK without rendering/stripping (SWORD 1.9.0). No source fetch,
rewriting of existing editions, pronunciation generation, or private store access.
"""
from pathlib import Path
from lxml import etree
import argparse, gzip, hashlib, json, re, shutil, zipfile

ROOT = Path(__file__).resolve().parents[2]
EDITION = 'fin-rk2012'
SOURCE_SHA = '7bfc1525317be3dc4c73bc5b2c6ea7275471a1c5cbfb9d961548906c49ea2c19'
IMP_SHA = '3b05dbcf0cfe225eb580f53e3153949857f2663cd84d9ea074412aa6fd7ebb95'
BOOK_NAMES = 'Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|I Samuel|II Samuel|I Kings|II Kings|I Chronicles|II Chronicles|Ezra|Nehemiah|Esther|Job|Psalms|Proverbs|Ecclesiastes|Song of Solomon|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|John|Acts|Romans|I Corinthians|II Corinthians|Galatians|Ephesians|Philippians|Colossians|I Thessalonians|II Thessalonians|I Timothy|II Timothy|Titus|Philemon|Hebrews|James|I Peter|II Peter|I John|II John|III John|Jude|Revelation of John'.split('|')
BOOK_CODES = 'GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV'.split()
BOOKS = dict(zip(BOOK_NAMES, BOOK_CODES))
def sha(b):
    return hashlib.sha256(b).hexdigest()
def compact(obj):
    return json.dumps(obj,ensure_ascii=False,separators=(',',':'))
def fragment(raw):
    root=etree.fromstring(('<root>'+raw+'</root>').encode(),etree.XMLParser(resolve_entities=False,no_network=True))
    runs=[];notes=[];titles=[]
    def add(text,style=None):
        if not text:return
        if runs and runs[-1].get('style')==style:runs[-1]['text']+=text
        else:runs.append({'text':text,**({'style':style} if style else {})})
    def walk(node,style=None):
        add(node.text,style)
        for child in node:
            if child.tag=='note':
                notes.append({'type':child.get('type','note'),'text':''.join(child.itertext()).strip()})
            elif child.tag=='title':
                # Notes attached to a section title are notes, not title words.
                for note in list(child.iter('note')):
                    notes.append({'type':note.get('type','note'),'text':''.join(note.itertext()).strip()})
                    parent=note.getparent()
                    if note.tail:
                        previous=note.getprevious()
                        if previous is not None:previous.tail=(previous.tail or '')+note.tail
                        else:parent.text=(parent.text or '')+note.tail
                    parent.remove(note)
                titles.append({'type':child.get('type','title'),'text':''.join(child.itertext()).strip()})
            elif child.tag in {'q','hi','divineName','reference','div','chapter'}:
                walk(child,'small-caps' if child.tag=='divineName' else 'italic' if child.tag=='hi' and child.get('type')=='italic' else style)
            else:raise ValueError('Unreviewed OSIS element: '+child.tag)
            add(child.tail,style)
    walk(root)
    while runs and not runs[0]['text'].lstrip():runs.pop(0)
    while runs and not runs[-1]['text'].rstrip():runs.pop()
    if runs:runs[0]['text']=runs[0]['text'].lstrip();runs[-1]['text']=runs[-1]['text'].rstrip()
    return ''.join(r['text'] for r in runs),{'runs':runs,'notes':notes,'titles':titles}
def parse(raw):
    parts=re.split(r'^\$\$\$(.+)\n',raw,flags=re.M);books={c:[] for c in BOOK_CODES};pending={};seen=set()
    for label,xml in zip(parts[1::2],parts[2::2]):
        m=re.fullmatch(r'(.+) (\d+):(\d+)',label)
        if not m:continue
        code=BOOKS[m[1]];c,v=map(int,m.group(2,3))
        if not c:continue  # Book/testament structural headings remain in verbatim raw export.
        assert (code,c,v) not in seen;seen.add((code,c,v))
        text,extra=fragment(xml)
        if v==0 and not text and not extra['notes']:
            pending[(code,c)]=extra['titles'];continue
        extra['titles']=pending.pop((code,c),[])+extra['titles']
        if not text and not extra['titles'] and not extra['notes']:continue
        books[code].append([c,v,text,None,None,None,None,extra])
    assert not pending, pending
    assert len(books)==66 and all(books.values())
    return books
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--module-zip',type=Path,required=True);ap.add_argument('--imp',type=Path,required=True);ap.add_argument('--root',type=Path,default=ROOT);args=ap.parse_args();root=args.root
    source=args.module_zip.read_bytes();raw=args.imp.read_bytes()
    assert sha(source)==SOURCE_SHA,'Unexpected module archive'
    assert sha(raw)==IMP_SHA,'Unexpected raw SWORD export'
    books=parse(raw.decode('utf-8'));archive=root/'original-documents/reference-editions/raamattu-kansalle-2012';archive.mkdir(parents=True,exist_ok=True)
    (archive/'FinRK-1.8.3.zip').write_bytes(source)
    (archive/'FinRK-1.8.3.imp.gz').write_bytes(gzip.compress(raw,mtime=0))
    with zipfile.ZipFile(args.module_zip) as z:conf=z.read('mods.d/finrk.conf')
    (archive/'finrk.conf').write_bytes(conf)
    sources=root/'releases/v2.0/sources/rk2012';sources.mkdir(parents=True,exist_ok=True);(sources/'finrk.conf.txt').write_bytes(conf)
    out=root/'releases/v2.0/rk-data';out.mkdir(parents=True,exist_ok=True);manifest={};positions=[]
    for code,rows in books.items():
        data=compact({'book':code,'editions':{EDITION:rows}}).encode();packed=gzip.compress(data,mtime=0);(out/(code+'.json.gz')).write_bytes(packed)
        manifest[code]={'bytes':len(data),'sha256':sha(data),'packed_bytes':len(packed),'packed_sha256':sha(packed)}
        positions.extend([code,c] for c in sorted({r[0] for r in rows}))
    release=root/'releases/v2.0';(release/'rk-manifest.js').write_text('window.RKTextPacks='+compact(manifest)+';\n',encoding='utf-8')
    catpath=release/'catalog.js';cat=json.loads(catpath.read_text().split('=',1)[1].rstrip(';\n'));cat['editions']=[e for e in cat['editions'] if e['id']!=EDITION]
    cat['editions'].append({'id':EDITION,'label':'Raamattu Kansalle (2012) — Finnish','title':'Raamattu Kansalle (2012), CrossWire FinRK 1.8.3','language':'fi','latin_language':'fi','script':'Latin','direction':'ltr','available':True,'books':66,'scope':'Full Bible','book_codes':BOOK_CODES,'positions':positions,'verses':sum(len(rs) for rs in books.values()),'license':'Copyright © 2012 Raamattu Kansalle ry. Non-commercial distribution in this project by permission confirmed by the user on 2026-11-29. No general redistribution licence.','required_attribution':'Raamattu Kansalle (2012). © 2012 Raamattu Kansalle ry. Non-commercial use.','attribution':'© 2012 Raamattu Kansalle ry. CrossWire FinRK 1.8.3; SWORD module / OSIS XML by Tuomas Airaksinen. Project-specific non-commercial permission recorded separately.','source':'https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/FinRK.zip','data_group':'rk-2012','preserve_source_refs':True,'versification_label':'CrossWire German source numbering retained; equal verse labels do not verify alignment'})
    # Keep catalog version/store keys unchanged: existing saved texts remain accessible.
    catpath.write_text('window.BibleCatalog='+compact(cat)+';\n',encoding='utf-8')
    meta=release/'translations/metadata.js';s=meta.read_text();directory=json.loads(s.split('=',1)[1].rstrip(';\n'));directory=[e for e in directory if e['id']!=EDITION];entry=dict(next(e for e in directory if e['id']=='fin-kr1938'));entry.update(id=EDITION,variety='Raamattu Kansalle (2012)',aliases=['RK','FinRK','Raamattu Kansalle','suomi','Finnish']);directory.append(entry);meta.write_text('window.TranslationDirectory='+compact(directory)+';\n',encoding='utf-8')
    report={'edition':EDITION,'module_version':'1.8.3','source_url':'https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/FinRK.zip','source_sha256':SOURCE_SHA,'raw_imp_sha256':IMP_SHA,'sword_version':'1.9.0','versification':'German','books':66,'chapters':len(positions),'rows':sum(len(rs) for rs in books.values()),'notes':sum(len(r[7]['notes']) for rs in books.values() for r in rs),'titles':sum(len(r[7]['titles']) for rs in books.values() for r in rs),'packed_bytes':sum(m['packed_bytes'] for m in manifest.values()),'manifest':manifest,'permission_record':'sources/rk2012/PERMISSION.md','source_bytes_preserved':True,'existing_store_keys_unchanged':True}
    (sources/'PROVENANCE.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(compact({k:v for k,v in report.items() if k!='manifest'}))
if __name__=='__main__':main()
