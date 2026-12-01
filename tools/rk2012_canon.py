"""Independent canonical correspondence for the checked-in OneWay FINRK source."""
SOURCE_BOOKS = (
    'Gen Exo Lev Num Deu Jos Jdg Rut 1Sa 2Sa 1Ki 2Ki 1Ch 2Ch Ezr Neh Est Job Psa Pro Ecc Sol '
    'Isa Jer Lam Eze Dan Hos Joe Amo Oba Jon Mic Nah Hab Zep Hag Zec Mal '
    'Mat Mar Luk Joh Act Rom 1Co 2Co Gal Eph Phi Col 1Th 2Th 1Ti 2Ti Tit Phm Heb Jam 1Pe 2Pe 1Jo 2Jo 3Jo Jud Rev'
).split()
READER_BOOKS = (
    'GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG '
    'ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL '
    'MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV'
).split()
SOURCE_TO_READER = dict(zip(SOURCE_BOOKS, READER_BOOKS, strict=True))
AFFECTED = {'ISA': (66, 1291), 'JER': (52, 1364), 'LAM': (5, 154)}


def verify_manifest(manifest):
    actual = [(b['source_book'], b['code']) for b in manifest['books']]
    assert actual == list(SOURCE_TO_READER.items()), 'RK2012 source books do not match the 66 canonical Reader identifiers'
    for b in manifest['books']:
        assert b['file'] == f"books/{b['code']}.json.gz"
