"""Add optional written Latin forms to the 1.32 Coptic and Thai module data."""

import gzip
import json
from pathlib import Path
import unicodedata

from build_regional_132 import digest, encode, read_js, write_js
from import_original_languages import cl, handle, icu_version, latin

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "releases/v1.32"
OUT = ROOT / "releases/v1.33"

# Letter-by-letter reader convention. Preserve combining marks, punctuation and case.
COPTIC_LETTERS = dict(zip(
    "ⲀⲂⲄⲆⲈⲌⲎⲐⲒⲔⲖⲘⲚⲜⲞⲠⲢⲤⲦⲨⲪⲬⲮⲰϢϤϦϨϪϬϮ",
    "a b g d e z ē th i k l m n ks o p r s t u ph kh ps ō š f ḫ h j č ti".split(),
    strict=True,
))
COPTIC_TABLE = str.maketrans({
    **{letter: value.upper() for letter, value in COPTIC_LETTERS.items()},
    **{letter.lower(): value for letter, value in COPTIC_LETTERS.items()},
})


def coptic_latin(text):
    return text.translate(COPTIC_TABLE)


def has_source_letters(text, script):
    return any(char.isalpha() and unicodedata.name(char, "").startswith(script)
               for char in text)


def main():
    if icu_version != "76":
        raise RuntimeError(f"Thai data is pinned to ICU 76. Found ICU {icu_version}.")
    catalog = read_js(OUT / "catalog.js")
    manifest = read_js(BASE / "regional-manifest.js")
    search = read_js(BASE / "search-manifest.js")
    thai = handle("Thai-Latin")
    schemes = {
        "cop-bohairic-nt": ("COPTIC", coptic_latin, "cop-Latn",
                            "Coptic letter mapping (PRB 1)",
                            "Coptic-to-Latin letter mapping with case and combining marks retained."),
        "tha-freedom": ("THAI", lambda text: latin(thai, text), "th-Latn",
                        "ICU 76 Thai–Latin",
                        "ICU 76 Thai–Latin written-script conversion."),
    }
    counts = dict.fromkeys(schemes, 0)
    try:
        for code, expected in manifest.items():
            name = f"regional-data/{code}.json.gz"
            source = gzip.decompress((BASE / name).read_bytes())
            if digest(source) != expected["sha256"]:
                raise ValueError(f"{code}: base pack differs from its manifest")
            pack = json.loads(source)
            changed = False
            for edition, (script, convert, *_metadata) in schemes.items():
                rows = pack["editions"].get(edition)
                if rows is None:
                    continue
                for row in rows:
                    converted = convert(row[2])
                    if not converted.strip() or has_source_letters(converted, script):
                        raise ValueError(f"{edition} {code} {row[0]}:{row[1]}: incomplete Latin form")
                    row[3] = converted
                counts[edition] += len(rows)
                search["editions"][edition][code] = digest(encode(rows))
                changed = True
            if changed:
                raw = encode(pack)
                (OUT / name).write_bytes(gzip.compress(raw, mtime=0))
                manifest[code] = {"bytes": len(raw), "sha256": digest(raw)}
    finally:
        cl(thai)

    for edition in catalog["editions"]:
        if edition["id"] not in schemes:
            continue
        _, _, tag, label, description = schemes[edition["id"]]
        if counts[edition["id"]] != edition["verses"]:
            raise ValueError(f"{edition['id']}: incomplete Latin coverage")
        note = description + " Mechanical orthography; pronunciation has not been reviewed."
        edition.update(
            latin_language=tag, has_transliteration=True, latin_label=label,
            transliteration_status="mechanical", transliteration_note=note,
        )
        edition["method"] = edition["method"].split(" Optional Latin:", 1)[0] + " Optional Latin: " + note
    write_js(OUT / "catalog.js", "window.BibleCatalog", catalog)
    write_js(OUT / "regional-manifest.js", "window.RegionalTextPacks", manifest)
    write_js(OUT / "search-manifest.js", "window.ReaderSearchManifest", search)
    print("Latin forms:", counts)


if __name__ == "__main__":
    main()
