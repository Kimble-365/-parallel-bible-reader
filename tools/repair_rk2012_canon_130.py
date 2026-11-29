"""Correct the three mislabeled RK2012 books in an existing 1.30 tree.

Uses only already checked-in release content. Does not ingest or edit wording;
it refuses to run on any other unexpected source mappings.
"""
import gzip
import hashlib
import json
from pathlib import Path

from rk2012_canon import AFFECTED, SOURCE_TO_READER, verify_manifest

ROOT = Path(__file__).resolve().parents[1]
ID = 'fin-rk2012'
LEGACY = {'ISA': 'Lam', 'JER': 'Isa', 'LAM': 'Jer'}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def json_bytes(value, old):
    return (json.dumps(value, ensure_ascii=False, separators=(',', ':')).encode()
            + (b'\n' if old.endswith(b'\n') else b''))


def repair(root):
    base = root / 'texts/rk2012-v001'
    release = root / 'releases/v1.30'
    changes = {}

    def load(path):
        return json.loads(path.read_bytes())

    def write_json(path, value):
        changes[path] = json_bytes(value, path.read_bytes())

    def write_js(path, value):
        old = path.read_bytes()
        prefix = old.split(b'=', 1)[0] + b'='
        assert old.endswith(b';\n')
        changes[path] = prefix + json_bytes(value, b'') + b';\n'

    def load_js(path):
        return json.loads(path.read_bytes().split(b'=', 1)[1].strip().rstrip(b';'))

    rich = base / 'rich'
    index_path = rich / 'index.json'
    manifest = load(index_path)
    source_packs = {b['source_book']: b for b in manifest['books']}
    assert len(source_packs) == len(manifest['books']) == 66
    assert set(source_packs) == set(SOURCE_TO_READER)
    old_to_new = {}
    for b in source_packs.values():
        old = b['code']
        src = b['source_book']
        new = SOURCE_TO_READER[src]
        assert old == new or LEGACY.get(old) == src
        assert b['file'] == f'books/{old}.json.gz'
        if old != new:
            old_to_new[old] = new
    assert old_to_new == {k: SOURCE_TO_READER[v] for k, v in LEGACY.items()}

    standalone_path = base / 'bible.json'
    standalone = load(standalone_path)
    old_rows = standalone['verses']
    old_public_rows = {}
    for row in old_rows:
        old_public_rows.setdefault(row['book'], []).append([row['chapter'], row['verse'], row['text'], None, None])
    for source_book, b in source_packs.items():
        old = b['code']
        if old not in old_to_new:
            continue
        old_path = rich / b['file']
        raw = old_path.read_bytes()
        payload = gzip.decompress(raw)
        assert digest(raw) == b['sha256'] and digest(payload) == b['uncompressed_sha256']
        obj = json.loads(payload)
        assert obj['book'] == old and obj['source_book'] == source_book
        assert all(r['ref'].startswith(source_book + ' ') for r in obj['verses'])
        new = old_to_new[old]
        assert len(obj['verses']) == AFFECTED[new][1]
        obj['book'] = new
        encoded = json_bytes(obj, payload)
        packed = gzip.compress(encoded, compresslevel=9, mtime=0)
        b.update(code=new, file=f'books/{new}.json.gz', compressed_bytes=len(packed),
                 sha256=digest(packed), uncompressed_sha256=digest(encoded))
        changes[rich / b['file']] = packed
    manifest['books'] = [source_packs[src] for src in SOURCE_TO_READER]
    verify_manifest(manifest)
    write_json(index_path, manifest)
    changes[index_path.with_suffix('.json.gz')] = gzip.compress(changes[index_path], compresslevel=9, mtime=0)

    # Canonical reordering only; all verse strings and chapter/verse values untouched.
    rank = {b: i for i, b in enumerate(SOURCE_TO_READER.values())}
    standalone['verses'] = sorted(
        (dict(row, book=old_to_new.get(row['book'], row['book'])) for row in old_rows),
        key=lambda r: rank[r['book']],
    )
    write_json(standalone_path, standalone)
    changes[standalone_path.with_suffix('.json.gz')] = gzip.compress(
        changes[standalone_path], compresslevel=9, mtime=0)
    changes[base / 'RK2012.import.txt'] = ''.join(
        f"{r['book']} {r['chapter']}:{r['verse']} {r['text']}\n" for r in standalone['verses']
    ).encode()

    sum_path = base / 'SHA256SUMS.json'
    sums = load(sum_path)
    for path, payload in changes.items():
        name = path.relative_to(base).as_posix()
        assert name in sums
        sums[name] = digest(payload)
    write_json(sum_path, sums)

    pack_manifest = release / 'reference-manifest.js'
    public = load_js(pack_manifest)
    for old, new in old_to_new.items():
        path = release / f'study-data/{new}.json'
        target = load(path)
        assert target['book'] == new and target['editions'][ID] == old_public_rows[new]
        target['editions'][ID] = old_public_rows[old]
        write_json(path, target)
        public[new] = dict(bytes=len(changes[path]), sha256=digest(changes[path]))
    write_js(pack_manifest, public)

    catalog_path = release / 'catalog.js'
    catalog = load_js(catalog_path)
    edition = next(e for e in catalog['editions'] if e['id'] == ID)
    edition['book_codes'] = list(SOURCE_TO_READER.values())
    edition['positions'] = [list(x) for x in dict.fromkeys(
        (r['book'], r['chapter']) for r in standalone['verses']
    )]
    write_js(catalog_path, catalog)

    for path, payload in changes.items():
        path.write_bytes(payload)
    print('Relabeled the three existing RK2012 books; no verse-text edits.')


if __name__ == '__main__':
    repair(ROOT)
