"""Verify each RK2012 representation and every compressed rich-text part."""
import gzip
import hashlib
import json
from pathlib import Path
from rk2012_canon import verify_manifest, AFFECTED


def read(path):
    if path.suffix == '.gz':
        with gzip.open(path, 'rt', encoding='utf-8') as stream:
            return json.load(stream)
    return json.loads(path.read_text(encoding='utf-8'))


def main(root):
    oneway = (root / 'public/modules').is_dir()
    base = root / ('public/modules/FINRK.rich' if oneway else 'texts/rk2012-v001')
    rich_base = base if oneway else base / 'rich'
    manifest = read(rich_base / 'index.json')
    assert manifest['format'] == 'oneway-rich-text-package/1'
    assert manifest['offset_unit'] == 'unicode-code-point'
    assert len(manifest['books']) == 66
    verify_manifest(manifest)
    assert read(rich_base / 'index.json.gz') == manifest
    assert manifest['rights']['publication_authorization']['status'].startswith('User-attested')
    hashes = read(base / 'SHA256SUMS.json')
    for name, expected in hashes.items():
        file = base / name
        assert hashlib.sha256(file.read_bytes()).hexdigest() == expected, name
    rows = []; headings = []; rendered = []; spans = {'verified': 0, 'source-matched': 0}
    for book in manifest['books']:
        path = rich_base / book['file']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == book['sha256']
        raw = gzip.decompress(path.read_bytes())
        assert hashlib.sha256(raw).hexdigest() == book['uncompressed_sha256']
        data = json.loads(raw)
        assert len(data['verses']) == book['verses']
        assert data['book'] == book['code']
        assert data['source_book'] == book['source_book']
        if book['code'] in AFFECTED:
            chapters, count = AFFECTED[book['code']]
            assert len(data['verses']) == count
            assert {int(r['ref'].split()[1].split(':')[0]) for r in data['verses']} == set(range(1, chapters + 1))
            assert data['verses'][0]['ref'] == book['source_book'] + ' 1:1'
        for row in data['verses']:
            assert row['ref'].split()[0] == book['source_book']
            text = row['text']; last = 0
            for span in sorted(row['spans'], key=lambda s: s['start']):
                assert last <= span['start'] < span['end'] <= len(text)
                assert text[span['start']:span['end']] == span['quote']
                assert span['style'] == 'smallcaps'
                spans[span['status']] += 1
                last = span['end']
            for span in sorted(row['spans'], key=lambda s: s['start'], reverse=True):
                text = text[:span['start']] + span['quote'].upper() + text[span['end']:]
            chapter, verse = map(int, row['ref'].split()[1].split(':'))
            rendered.append({'ref': row['ref'], 'book': book['code'], 'chapter': chapter,
                             'verse': verse, 'text': text})
        rows.extend(data['verses']); headings.extend(data['headings'])
    assert len(rows) == 31102 and len({r['ref'] for r in rows}) == len(rows)
    assert spans == {'verified': 10, 'source-matched': 6375}
    assert len(headings) == 15
    lookup = {r['ref']: r for r in rows}
    for h in headings:
        a = h['anchor']; text = lookup[a['ref']]['text']
        assert text[a['offset']:].startswith(a['following_quote'])
    paradise = next(h for h in headings if h['id'] == 'gen-paradise')
    assert paradise['anchor']['offset'] > 0
    display = {r['ref']: r['text'] for r in rendered}
    assert 'HERRA sanoi minun Herralleni' in display['Psa 110:1']
    assert 'Herra JUMALA' in display['Jdg 6:22']
    assert 'HERRA JUMALA' not in display['Jdg 6:22']
    assert 'MINÄ OLEN SE, JOKA OLEN' in display['Exo 3:14']
    assert display['Gen 2:4'] == ('Nämä olivat taivaan ja maan luomisen vaiheet. '
                                 'Siihen aikaan, kun HERRA Jumala teki maan ja taivaat,')
    if oneway:
        module = read(root / 'public/modules/FINRK.omf.json.gz')
        assert module['id'] == 'FINRK' and module['format'] == 'omf/1'
        assert module['verses'] == [{'ref': r['ref'], 'text': r['text']} for r in rendered]
        index = read(root / 'public/modules/index.json.gz')
        assert next(m for m in index['modules'] if m['id'] == 'FINRK')['verses'] == 31102
        assert '"FINRK"' in (root / 'src/lib/outlines.ts').read_text(encoding='utf-8')
        outlines = read(root / 'public/outlines/FINRK.json')
        assert len(outlines) == 13 and all(ref in lookup for ref in outlines)
        assert read(root / 'public/outlines/FINRK.json.gz') == outlines
    else:
        expected = [{k: r[k] for k in ['book', 'chapter', 'verse', 'text']} for r in rendered]
        assert read(base / 'bible.json')['verses'] == expected
        assert read(base / 'bible.json.gz')['verses'] == expected
        lines = (base / 'RK2012.import.txt').read_text(encoding='utf-8').splitlines()
        assert lines == [f"{r['book']} {r['chapter']}:{r['verse']} {r['text']}" for r in rendered]
        assert sorted(read(base / 'headings.json')['headings'], key=lambda h: h['id']) == sorted(headings, key=lambda h: h['id'])
    result = {'status': 'passed', 'reader': 'OneWay' if oneway else 'Parallel Bible Reader',
              'books': 66, 'verses': len(rows), 'spans': spans, 'headings': len(headings),
              'checks': ['All file hashes', 'All gzip round trips', 'All span quotes and bounds',
                         'All heading anchors', 'Exact equality of all rendered verses',
                         'Gen 2:4 continuation and mid-verse heading', 'Herra/JUMALA distinction',
                         'Psalm 110:1 HERRA/Herralleni distinction'],
              'gui_tested': False, 'complete_pdf_collation': False}
    (base / 'verification.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main(Path(__file__).resolve().parents[1])
