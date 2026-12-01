"""Export identical, bounded RK2012 xrefs packages for both readers; no Bible text."""
import argparse,base64,collections,gzip,hashlib,json,pathlib
OSIS='Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev'.split()
USFM='GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV'.split()
MAP=dict(zip(OSIS,USFM))
BW='Gen Exo Lev Num Deu Jos Jdg Rut 1Sa 2Sa 1Ki 2Ki 1Ch 2Ch Ezr Neh Est Job Psa Pro Ecc Sol Isa Jer Lam Eze Dan Hos Joe Amo Oba Jon Mic Nah Hab Zep Hag Zec Mal Mat Mar Luk Joh Act Rom 1Co 2Co Gal Eph Phi Col 1Th 2Th 1Ti 2Ti Tit Phm Heb Jam 1Pe 2Pe 1Jo 2Jo 3Jo Jud Rev'.split()
def main():
 p=argparse.ArgumentParser();p.add_argument('--rows',required=True,type=pathlib.Path);p.add_argument('--bible',required=True,type=pathlib.Path);p.add_argument('--review',required=True,type=pathlib.Path);p.add_argument('--output',required=True,type=pathlib.Path);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
 rows=[json.loads(l) for l in a.rows.read_text().splitlines()];reviews=[json.loads(l) for l in a.review.read_text().splitlines()];verses=json.loads(a.bible.read_text())['verses']
 source_index=json.loads((pathlib.Path(__file__).parent/'source-index.json').read_text());bw_to_usfm=dict(zip(BW,USFM));aliases={b['code']:bw_to_usfm[b['source_book']] for b in source_index['books']};assert set(aliases.values())==set(USFM)
 import re
 shifts={}
 for v in verses:
  ms=re.findall(r'\((\d{1,3}):(\d+)\)',v['text'])
  if ms and aliases[v['book']]=='PSA':
   assert aliases[v['book']]=='PSA' and all(int(m[0])==v['chapter'] for m in ms) and v['verse']==1
   shifts[str(v['chapter'])]=int(ms[-1][1])-1
 stored_to_native={};native_to_stored={}
 for v in verses:
  b=aliases[v['book']];stored=(b,v['chapter'],v['verse']);native=(b,v['chapter'],v['verse']+(shifts.get(str(v['chapter']),0) if b=='PSA' else 0))
  stored_to_native[stored]=native;native_to_stored[native]=stored
  if b=='PSA' and v['verse']==1:
   for heading in range(1,native[2]):native_to_stored[(b,v['chapter'],heading)]=stored
  if b=='3JN':
   for c,n in re.findall(r'\((\d{1,3}):(\d+)\)',v['text']):native_to_stored[(b,int(c),int(n))]=stored
 valid=set(native_to_stored);assert len(stored_to_native)==len(verses)==31102
 entries={k:[k[1],k[2],{},[],stored_to_native[k][2]] for k in stored_to_native};sources=collections.defaultdict(list);unlinked=[]
 for r in rows:
  s=r['source'];book=MAP[s['book']];sources[book].append(r);nativekeys=[(book,s['chapter'],v) for v in range(s['verse_start'],s['verse_end']+1)]
  if not nativekeys or any(k not in valid for k in nativekeys):unlinked.append({'row':r['id'],'kind':'invalid_source','source':s});continue
  keys=list(dict.fromkeys(native_to_stored[k] for k in nativekeys))
  if r['parse_errors']:
   for k in keys:entries[k][3].append('Lähderivin '+r['id']+' jäsennyksessä on epäselvyyttä; tarkista alkuperäisrivi.')
  for t in r['targets']:
   tb=MAP.get(t['book']);ec=t.get('end_chapter',t['chapter']);ev=t['verse_end'];start=(tb,t['chapter'],t['verse_start']);end=(tb,ec,ev)
   if start not in valid or end not in valid or (ec,ev)<(t['chapter'],t['verse_start']):
    unlinked.append({'row':r['id'],'kind':'invalid_target','target':t})
    for k in keys:entries[k][3].append('Lähderivin '+r['id']+' olematon tai epäselvä jaeosoite on säilytetty lähdeaineistossa ilman navigointilinkkiä.')
    continue
   storage_start=native_to_stored[start];storage_end=native_to_stored[end]
   target=(tb,t['chapter'],t['verse_start'],ec,ev,storage_start[1],storage_start[2],storage_end[1],storage_end[2])
   for k in keys:entries[k][2].setdefault(target,set()).add(r['id'])
 for r in reviews:
  bits=r['source'].split('.')
  if len(bits)!=3 or bits[0] not in MAP:continue
  k=(MAP[bits[0]],int(bits[1]),int(bits[2]))
  if k in native_to_stored:entries[native_to_stored[k]][3].append(r['id']+' · Ehdotus/selite: '+r['recommendation']+' '+r['review_note'])
 def write(name,obj,max_size):
  raw=json.dumps(obj,ensure_ascii=False,separators=(',',':')).encode();assert len(raw)<=max_size,(name,len(raw));z=gzip.compress(raw,compresslevel=9,mtime=0);p=a.output/(name+'.json.gz.b64');p.parent.mkdir(parents=True,exist_ok=True);p.write_text(base64.b64encode(z).decode());return {'path':str(p.relative_to(a.output)),'bytes':len(raw),'gzip_bytes':len(z),'sha256':hashlib.sha256(z).hexdigest()}
 manifest={'format':'rk2012-xrefs-v1','id':'RK2012','version':'2026-12-01','status':'original_unreviewed_with_separate_proposals','semantic_exhaustive_review_complete':False,'proposals_applied':False,'rights':'User-provided cross-reference lists; no Bible text included','source_rows_sha256':hashlib.sha256(a.rows.read_bytes()).hexdigest(),'rk_text_sha256':hashlib.sha256(a.bible.read_bytes()).hexdigest(),'review_sha256':hashlib.sha256(a.review.read_bytes()).hexdigest(),'source_rows':len(rows),'text_verse_positions':len(valid),'books':{},'sources':{},'positions':{},'target_tuple':['USFM','chapter','verse','end_chapter','end_verse','source_row_ids'],'reports':'https://github.com/Kimble-365/TheWay/tree/main/projects/ristiviitteiden-sisaltotarkistus'}
 for book in USFM:
  out=[]
  for k in sorted(x for x in entries if x[0]==book):
   row=entries[k];out.append([row[0],row[1],[list(t)+[sorted(ids)] for t,ids in sorted(row[2].items())],list(dict.fromkeys(row[3])),row[4]])
  manifest['books'][book]=write(book,{'format':'rk2012-xrefs-v1','book':book,'rows':out},1024*1024)
  manifest['sources'][book]=write('sources/'+book,sources[book],4*1024*1024)
  manifest['positions'][book]=sorted({r[0] for r in out})
 manifest['source_book_aliases']=aliases;manifest['psalm_storage_offsets']=shifts;manifest['coordinate_basis']='Native RK xref labels mapped to stored source rows; explicit Psalm inline markers and rich-package source_book identities, no cross-edition mapping.'
 manifest['target_tuple']=['USFM','native_chapter','native_verse','native_end_chapter','native_end_verse','storage_chapter','storage_verse','storage_end_chapter','storage_end_verse','source_row_ids']
 manifest['unlinked']=write('unlinked',unlinked,1024*1024)
 manifest['review']=write('review',reviews,1024*1024)
 findings=a.rows.parent/'technical-findings.jsonl'
 if findings.exists():manifest['technical_findings']=write('technical-findings',[json.loads(l) for l in findings.read_text().splitlines()],1024*1024)
 audit=a.rows.parent.parent/'reports/audit-summary.json'
 if audit.exists():(a.output/'source-audit.json').write_bytes(audit.read_bytes())
 manifest['unlinked_records']=len(unlinked);manifest['unique_navigable_ranges']=sum(len(r[2]) for r in entries.values());manifest['runtime_gzip_bytes']=sum(b['gzip_bytes'] for b in manifest['books'].values())
 manifest['native_reference_positions']=len(valid);manifest['text_verse_positions']=len(verses)
 (a.output/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps({k:manifest[k] for k in ['source_rows','text_verse_positions','unlinked_records','unique_navigable_ranges','runtime_gzip_bytes']}))
if __name__=='__main__':main()
