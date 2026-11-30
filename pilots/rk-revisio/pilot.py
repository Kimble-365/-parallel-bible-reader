"""RK-revisio, vaihe 1: rajattu synteettinen läpimeno."""
import argparse
from datetime import datetime
import gzip
import json
from pathlib import Path
import re
import sqlite3
from zipfile import ZipFile, ZIP_DEFLATED
from zoneinfo import ZoneInfo

TIMEZONE = ZoneInfo('Europe/Helsinki')
ACCOUNT = 'rk-pilot@example.invalid'
EXPECTED = 'Mistä löytyy kohta ”Jumala on rakastanut maailmaa”?'
TEXT = 'RK-DEMO-001 · Synteettinen kysymys Jumalan rakkaudesta maailmaan. Viite Joh. 3:16.'
CASE = 'RK-DEMO-001'
CASE_ID = re.compile(r'RK-DEMO-[0-9]{3}')

def decide(db, case, version, action):
    if not CASE_ID.fullmatch(case) or action not in {'m-approved','m-edited','m-denied'}:
        raise ValueError('Yksilöi tapaus ja toimituspäätös')
    next_version = version + (action == 'm-edited')
    with db:
        updated = db.execute(
            "UPDATE cases SET state=?, version=? WHERE id=? AND version=? AND state IN ('pending','m-edited')",
            (action,next_version,case,version)).rowcount
        if updated != 1:
            raise ValueError('Vanhentunut, puuttuva tai jo ratkaistu luonnos')

MONTH = '2026-11'

def ingest(db, account, message, body):
    if account != ACCOUNT:
        raise ValueError('Väärä pilottilaatikko')
    if body != EXPECTED and not re.search(r'(?i)\b(?:Joh\.?|JHN)\s+3:16\b', body):
        raise ValueError('Viite vaatii toimituksen tarkistuksen')
    if not re.search(r'(?i)\b(mistä|löytyy|miten|miksi|pitäisikö)\b', body):
        raise ValueError('Pilotin rajattu suomen kielen tunnistus ei täsmännyt')
    queue = 'fact-review' if body == EXPECTED else 'editor-review'
    existing = db.execute('SELECT id FROM cases WHERE message=?',(message,)).fetchone()
    if existing:
        return
    index = db.execute('SELECT count(*)+1 FROM cases').fetchone()[0]
    case = f'RK-DEMO-{index:03d}'
    with db:
        db.execute("""INSERT INTO cases VALUES (?, ?, ?, ?, ?, 1, 'pending')
                      ON CONFLICT(message) DO NOTHING""",
                   (message, case, 'JHN.3.16', '2026-11-29T22:30:00+00:00', queue))

def connect(path):
    db = sqlite3.connect(path)
    db.execute("""CREATE TABLE IF NOT EXISTS cases
        (message TEXT PRIMARY KEY, id TEXT UNIQUE, ref TEXT, received TEXT, queue TEXT,
         version INTEGER, state TEXT)""")
    return db

def format_outputs(db, out):
    [(case,)] = db.execute('SELECT id FROM cases WHERE id=? AND ref=?', (CASE,'JHN.3.16'))
    one = {'format':'omf/1','id':'RKRPILOT','title':'RK-revisio · synteettinen pilotti',
           'language':'fi','canon':'nt27','content':'Custom','hasStrongs':False,
           'verses':[{'ref':'Joh 3:16','text':TEXT}]}
    pbr = {'format':'rk-revision-demo/1','case':case,'synthetic':True,
           'books':{'JHN':{'rk-revision-demo':[[3,16,TEXT,TEXT]]}}}
    for name,value in [('RKRPILOT.omf.json',one),('JHN.rk-revision-demo.json',pbr)]:
        contents = (json.dumps(value,ensure_ascii=False,indent=2)+'\n').encode()
        (out/name).write_bytes(contents)
        (out/(name+'.gz')).write_bytes(gzip.compress(contents,mtime=0))
    (out/'RKRPILOT.html').write_text(
        '<!doctype html><meta charset="utf-8"><h1>RK-revisio · synteettinen pilotti</h1>'
        f'<p>John 3:16 · {TEXT}</p>', encoding='utf-8')

def report(db, out):
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    pdfmetrics.registerFont(TTFont('RKBody','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
    pdfmetrics.registerFont(TTFont('RKHead','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
    styles = getSampleStyleSheet()
    styles['BodyText'].fontName = 'RKBody'
    styles['Heading2'].fontName = styles['Title'].fontName = 'RKHead' 
    rows = [r for r in db.execute('SELECT id, ref, received, queue, state FROM cases')
            if datetime.fromisoformat(r[2]).astimezone(TIMEZONE).strftime('%Y-%m') == MONTH]
    items = [Paragraph('RK-revisiokooste',styles['Title']),
             Paragraph('Marraskuu 2026 | Synteettinen pilotti',styles['Heading2']),
             Paragraph(f'{len(rows)} uusi kysymys. {sum(r[4]=="pending" for r in rows)} odottaa tarkastusta.',
                       styles['BodyText']),Spacer(1,18)]
    for case, _, _, _, _ in rows:
        items.extend([Paragraph(f'Joh. 3:16 | {case}',styles['Heading2']),
                      Paragraph(TEXT, styles['BodyText']),
                      Paragraph('Luonnos v1: Kohta löytyy Johanneksen evankeliumista 3:16. '
                                'Tila: odottaa tarkastusta. Molemmat paikalliset vientimuodot tuotettu.',
                                styles['BodyText'])])
    SimpleDocTemplate(str(out/'RK-vaihe1-kooste.pdf')).build(items)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('output',type=Path)
    out = parser.parse_args().output
    out.mkdir(parents=True,exist_ok=True)
    file = out/'rk-synteettinen.sqlite3'
    with connect(file) as db:
        ingest(db,ACCOUNT,'synthetic-message-1',EXPECTED)
        ingest(db,ACCOUNT,'synthetic-message-1',EXPECTED)
        format_outputs(db,out)
        report(db,out)
        with sqlite3.connect(':memory:') as backup:
            db.backup(backup)
            snapshot = backup.serialize()
        with ZipFile(out/'rk-synteettinen-varmuuskopio.zip','w',ZIP_DEFLATED) as z:
            z.writestr(file.name,snapshot)
if __name__ == '__main__':
    main()
