"""Install the authorized RK2012 text in the public reader, keeping 1.29 intact."""
import copy
import hashlib
import json
import shutil
from pathlib import Path

from rk2012_canon import AFFECTED, SOURCE_TO_READER, verify_manifest

ROOT = Path(__file__).resolve().parents[1]
OLD = ROOT / 'releases/v1.29'
NEW = ROOT / 'releases/v1.30'
ID = 'fin-rk2012'


def data(path):
    return json.loads(path.read_text(encoding='utf-8'))


def js(path):
    return json.loads(path.read_text(encoding='utf-8').split('=', 1)[1].strip().rstrip(';'))


def dump(path, value, prefix=''):
    path.write_text(prefix + json.dumps(value, ensure_ascii=False, separators=(',', ':')) +
                    (';\n' if prefix else '\n'), encoding='utf-8', newline='\n')


def main():
    assert not NEW.exists(), 'Release directory already exists; do not overwrite a reviewed release.'
    package = ROOT / 'texts/rk2012-v001'
    verify_manifest(data(package / 'rich/index.json'))
    source = data(package / 'bible.json')['verses']
    for code, (chapters, count) in AFFECTED.items():
        assert sum(r['book'] == code for r in source) == count
        assert {r['chapter'] for r in source if r['book'] == code} == set(range(1, chapters + 1))
    shutil.copytree(OLD, NEW)
    for name in ['index.html', 'boot.js', 'reader.js', 'sw.js', 'study-menu.js',
                 'manifest.webmanifest', 'VERSION']:
        path = NEW / name
        if path.exists():
            path.write_text(path.read_text(encoding='utf-8').replace('1.29', '1.30'),
                            encoding='utf-8', newline='\n')
    grouped = {}
    positions = []
    for row in source:
        code = row['book']
        grouped.setdefault(code, []).append([row['chapter'], row['verse'], row['text'], None, None])
        position = [code, row['chapter']]
        if position not in positions:
            positions.append(position)
    assert list(grouped) == list(SOURCE_TO_READER.values()) and len(source) == 31102
    reader = NEW / 'reader.js'
    reader.write_text(reader.read_text(encoding='utf-8').replace(
        "const POPULAR=['fin-kr1938',", "const POPULAR=['fin-rk2012','fin-kr1938',"),
        encoding='utf-8', newline='\n')
    manifest = {}
    for code, rows in grouped.items():
        file = NEW / f'study-data/{code}.json'
        pack = data(file)
        assert ID not in pack['editions']
        pack['editions'][ID] = rows
        dump(file, pack)
        payload = file.read_bytes()
        manifest[code] = {'bytes': len(payload), 'sha256': hashlib.sha256(payload).hexdigest()}
    dump(NEW / 'reference-manifest.js', manifest, 'window.ReaderReferencePacks=')
    catalog = js(NEW / 'catalog.js')
    template = copy.deepcopy(next(e for e in catalog['editions'] if e['id'] == 'fin-study-v005'))
    template.update({
        'id': ID, 'label': 'Raamattu Kansalle 2012 (RK2012)',
        'title': 'Raamattu Kansalle 2012', 'scope': '66 books · 31,102 source verses',
        'books': 66, 'verses': 31102, 'positions': positions, 'book_codes': list(grouped),
        'attribution': '© Raamattu Kansalle ry. Publication authorized by rights-holder representative, 2026-11-29.',
        'required_attribution': '© Raamattu Kansalle ry',
        'license': 'All rights reserved; authorized publication in this reader',
        'license_url': '../../texts/rk2012-v001/README.md',
        'source': 'https://raamattukansalle.fi/rk-raamattu/',
        'method': 'OneWay FINRK source text; Gen 2:4 continuation restored. Small caps from visual checks and machine PDF matching. Full PDF collation remains incomplete.',
        'versification_label': 'RK2012 source references; cross-edition alignment not verified',
        'has_transliteration': False,
    })
    assert not any(e['id'] == ID for e in catalog['editions'])
    catalog['editions'].append(template)
    catalog['release_version'] = '1.30'
    dump(NEW / 'catalog.js', catalog, 'window.BibleCatalog=')
    path = NEW / 'translations/metadata.js'
    directory = js(path)
    entry = copy.deepcopy(next(e for e in directory if e['id'] == 'fin-kr1938'))
    entry.update(id=ID, variety=template['label'], aliases=['RK2012', 'RK', 'Raamattu Kansalle', 'suomi'])
    directory.append(entry)
    dump(path, directory, 'window.TranslationDirectory=')
    note = '''# Parallel Bible Reader 1.30

Raamattu Kansalle 2012 is now selectable in the public text slots and Finnish language directory. All 66 source books and 31,102 source verses are included. Normal comparison, search and selected-text offline saving use the existing reader flow. Publication permission was explicitly confirmed by the rights-holder representative.

Gen 2:4 includes the restored continuation. Typography combines 10 visually checked small-cap spans with 6,375 machine source matches; complete PDF collation is pending. The separate rich-text package retains 15 checked headings, inline anchors and source evidence. Headings are not inserted into ordinary verse text. [Source, rights and review limits](../../texts/rk2012-v001/).

Version 1.29, existing editions, notes and saved user data are retained.
'''
    (NEW / 'README.md').write_text(note, encoding='utf-8', newline='\n')
    with (NEW / 'LICENSES.md').open('a', encoding='utf-8', newline='\n') as stream:
        stream.write('\n\n## Raamattu Kansalle 2012\n\n© Raamattu Kansalle ry. Full-text publication in this reader authorized by the rights-holder representative on 2026-11-29. All rights reserved; no general reuse license is implied. Source references and partial typography review status are retained. See ../../texts/rk2012-v001/metadata.json.\n')
    # Keep a distinct release/cache namespace; pre-existing browser stores are not reset.
    path = ROOT / 'index.html'
    path.write_text(path.read_text(encoding='utf-8').replace('1.29', '1.30'), encoding='utf-8', newline='\n')
    path = ROOT / 'releases/index.html'
    content = path.read_text(encoding='utf-8')
    content = content.replace('</ul>', '<li><a href="v1.30/">1.30 — Raamattu Kansalle 2012 available publicly</a></li></ul>')
    path.write_text(content, encoding='utf-8', newline='\n')
    path = ROOT / 'README.md'
    content = path.read_text(encoding='utf-8')
    content = content.replace('Import using Settings → Import a text.',
        '[Open RK2012 in the public reader](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.30/?edition=fin-rk2012&compare1=&compare2=&compare3=#GEN.2.4). JSON/TXT downloads remain available for import.')
    content = content.replace('## Latest development reader', '## Latest development reader\n\nVersion **1.30** adds **Raamattu Kansalle 2012** to the public text selectors: 66 books and 31,102 source verses. Publication is authorized by the rights-holder representative. [Open RK2012](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.30/?edition=fin-rk2012&compare1=&compare2=&compare3=#GEN.2.4). Typography review remains partial; see [release details](releases/v1.30/).')
    path.write_text(content, encoding='utf-8', newline='\n')
    path = ROOT / '.gitattributes'
    with path.open('a', encoding='utf-8', newline='\n') as stream:
        stream.write('\nreleases/v1.30/**/*.json text eol=lf\nreleases/v1.30/*.js text eol=lf\n')
    print(f'Prepared 1.30: {len(catalog["editions"])} public editions, {len(source)} RK2012 verses in {len(grouped)} books')


if __name__ == '__main__':
    main()
