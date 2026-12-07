"""Build the 1.32 reader from the 1.31 release and pinned eBible VPL archives."""

import argparse
from collections import defaultdict
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "releases/v1.31"
OUT = ROOT / "releases/v1.32"
CODE_MAP = dict(zip(
    "1JO 2JO 3JO EZE JAM JOE JOH MAR NAH PHI SOL".split(),
    "1JN 2JN 3JN EZK JAS JOL JHN MRK NAM PHP SNG".split(),
    strict=True,
))
VERSE = re.compile(r"([A-Z0-9]{3}) ([1-9][0-9]*):([1-9][0-9]*) ?(.*)")
CC = "CC BY-SA 4.0"
PD = "Public Domain"


def read_js(path):
    return json.loads(path.read_text(encoding="utf-8").split("=", 1)[1].strip().removesuffix(";"))


def encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def write_js(path, variable, value):
    path.write_bytes(variable.encode("ascii") + b"=" + encode(value) + b";\n")


def digest(raw):
    return sha256(raw).hexdigest()


def read_verses(raw):
    books = defaultdict(list)
    empty = []
    seen = set()
    for number, line in enumerate(raw.decode("utf-8-sig").split("\n"), 1):
        line = line.removesuffix("\r")
        if not line and number == raw.count(b"\n") + 1:
            continue
        match = VERSE.fullmatch(line)
        if not match:
            raise ValueError(f"Unrecognized VPL row at line {number}")
        source_code, chapter, verse, text = match.groups()
        code = CODE_MAP.get(source_code, source_code)
        key = (code, int(chapter), int(verse))
        if key in seen:
            raise ValueError(f"Duplicate coordinate {key}")
        seen.add(key)
        if not text.strip():
            empty.append(f"{source_code} {chapter}:{verse}")
        else:
            books[code].append([int(chapter), int(verse), text, None])
    return books, empty


def read_source(directory, spec):
    provider = spec["provider_id"]
    path = directory / f"{provider}.zip"
    actual = digest(path.read_bytes())
    if actual != spec["archive_sha256"]:
        raise ValueError(f"{path}: expected {spec['archive_sha256']}, got {actual}")
    with ZipFile(path) as archive:
        raw = archive.read(f"{provider}_vpl.txt")
    return read_verses(raw)


def update_loader():
    file = OUT / "offline-library.js"
    content = file.read_text(encoding="utf-8")
    replacements = {
        "kind==='references'?'study-data/'": "kind==='regional'?'regional-data/':kind==='references'?'study-data/'",
        "['bhh','lxxl','ntgl','related','nordic']": "['regional','bhh','lxxl','ntgl','related','nordic']",
        "kind==='bhh'?window.BHHTextPacks": "kind==='regional'?window.RegionalTextPacks:kind==='bhh'?window.BHHTextPacks",
        "editions.get(id)?.data_group==='references-1.28'":
            "editions.get(id)?.data_group==='regional-1.32'?'regional':editions.get(id)?.data_group==='references-1.28'",
    }
    for old, new in replacements.items():
        if old not in content:
            raise ValueError(f"Missing loader hook {old}")
        content = content.replace(old, new)
    file.write_text(content, encoding="utf-8")

    for name in ("index.html", "translations/index.html"):
        file = OUT / name
        content = file.read_text(encoding="utf-8")
        prefix = "../" if name.startswith("translations/") else ""
        hook = f'<script src="{prefix}offline-library.js'
        if hook not in content:
            raise ValueError(f"Missing offline script in {name}")
        content = content.replace(hook, f'<script src="{prefix}regional-manifest.js"></script>' + hook)
        file.write_text(content, encoding="utf-8")

    file = OUT / "sw.js"
    content = file.read_text(encoding="utf-8")
    content = content.replace("1.32-rkrefs-20261201", "1.32-regional-20261202")
    content = content.replace("const ASSETS=[", "const ASSETS=['regional-manifest.js',")
    file.write_text(content, encoding="utf-8")


def build(source_dir):
    plan = ROOT / "docs/research/regional-bible-sources.json"
    specs = json.loads(plan.read_text(encoding="utf-8"))
    catalog = read_js(BASE / "catalog.js")
    directory = read_js(BASE / "translations/metadata.js")
    search = read_js(BASE / "search-manifest.js")
    existing = {edition["id"] for edition in catalog["editions"]}
    packs = defaultdict(dict)
    notices = []
    reports = []

    for spec in specs:
        edition_id = spec["id"]
        if edition_id in existing:
            raise ValueError(f"Duplicate edition ID {edition_id}")
        existing.add(edition_id)
        books, empty = read_source(source_dir, spec)
        codes = [code for code, _ in catalog["books"] if code in books]
        verse_count = sum(map(len, books.values()))
        if set(codes) != set(books) or [len(codes), verse_count, len(empty)] != spec["counts"]:
            raise ValueError(f"{edition_id}: unexpected source coverage")

        provider = spec["provider_id"]
        source = f"https://ebible.org/{provider}/copyright.htm"
        title = spec["title"]
        label = f"{spec['language']} — {title}"
        license_name = spec["license"]
        license_url = ("https://creativecommons.org/licenses/by-sa/4.0/" if license_name == CC
                       else "https://creativecommons.org/publicdomain/mark/1.0/")
        attribution = f"{title}. {spec['credit']}. {license_name}. eBible.org VPL."
        if spec.get("biblica"):
            attribution += (" “Biblica” is a trademark registered in the United States Patent and "
                            "Trademark Office by Biblica, Inc. Used with permission.")
        scope = f"{spec['scope']} · {len(codes)} books" if len(codes) != 1 else spec["scope"]
        method = ("Plain-verse display from the eBible.org VPL export. Verse text is retained as "
                  "exported. Book identifiers are mapped to reader codes. VPL coverage excludes "
                  "paratext such as notes and headings. Blank source rows are omitted.")
        catalog["editions"].append({
            "id": edition_id, "label": label, "title": title, "available": True,
            "language": spec["tag"], "latin_language": spec["tag"], "script": spec["script"],
            "direction": "ltr", "has_transliteration": False, "scope": scope,
            "books": len(codes), "verses": verse_count, "book_codes": codes,
            "positions": [[code, chapter] for code in codes
                          for chapter in dict.fromkeys(row[0] for row in books[code])],
            "preserve_source_refs": True,
            "versification_label": "eBible.org VPL references; alignment across editions is unverified",
            "source": source, "license": license_name, "license_url": license_url,
            "attribution": attribution,
            "required_attribution": attribution + " " + source + " " + license_url,
            "method": method, "data_group": "regional-1.32", "resource_kind": "bible",
        })
        directory.append({
            "id": edition_id, "language": spec["language"], "iso6393": spec["iso6393"],
            "aliases": spec["aliases"], "family": spec["family"], "branch": spec["branch"],
            "continents": [spec["continent"]], "countries": spec["countries"], "states": [],
            "script": spec["script"], "variety": label, "ubs_id": None,
            "classification_source": "ISO language identity and project browsing groups",
        })
        for code in codes:
            packs[code][edition_id] = books[code]
        search["editions"][edition_id] = {code: digest(encode(books[code])) for code in codes}
        reports.append({
            **spec, "source": source, "license_url": license_url,
            "archive": f"https://ebible.org/Scriptures/{provider}_vpl.zip",
            "book_codes": codes, "verses": verse_count, "omitted_blank_vpl_rows": empty,
        })
        notices.append(f"## {label}\n\n{attribution}\n\n{method}\n\n"
                       f"[Source and copyright]({source}) · [License]({license_url})\n")

    shutil.copytree(BASE, OUT)
    for name in ("VERSION", "index.html", "boot.js", "reader.js", "sw.js", "study-menu.js",
                 "manifest.webmanifest", "translations/index.html"):
        file = OUT / name
        file.write_text(file.read_text(encoding="utf-8").replace("1.31", "1.32"), encoding="utf-8")
    update_loader()
    catalog["release_version"] = "1.32"
    write_js(OUT / "catalog.js", "window.BibleCatalog", catalog)
    write_js(OUT / "translations/metadata.js", "window.TranslationDirectory", directory)
    write_js(OUT / "search-manifest.js", "window.ReaderSearchManifest", search)

    pack_dir = OUT / "regional-data"
    pack_dir.mkdir()
    manifest = {}
    for code, editions in sorted(packs.items()):
        raw = encode({"book": code, "editions": editions})
        (pack_dir / f"{code}.json.gz").write_bytes(gzip.compress(raw, mtime=0))
        manifest[code] = {"bytes": len(raw), "sha256": digest(raw)}
    write_js(OUT / "regional-manifest.js", "window.RegionalTextPacks", manifest)
    (OUT / "sources/regional-1.32.json").write_text(
        json.dumps(reports, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with (OUT / "LICENSES.md").open("a", encoding="utf-8") as file:
        file.write("\n# Africa and Southeast Asia · 1.32\n\n" + "\n".join(notices))
    shutil.copyfile(ROOT / "docs/research/regional-bible-plan.md", OUT / "README.md")
    print(f"Built {len(specs)} editions, {len(packs)} packs and "
          f"{sum(report['verses'] for report in reports):,} verses")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_dir", type=Path, help="directory with the pinned VPL ZIPs")
    build(parser.parse_args().source_dir)
