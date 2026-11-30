import gzip
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from pilot import ACCOUNT, CASE, EXPECTED, connect, decide, format_outputs, ingest


class Workflow(unittest.TestCase):
    def test_synthetic_round_trip(self):
        with connect(':memory:') as db, TemporaryDirectory() as work:
            for _ in range(2):
                ingest(db, ACCOUNT, 'fixture-1', EXPECTED)
            self.assertEqual(db.execute('SELECT count(*) FROM cases').fetchone(), (1,))
            with self.assertRaises(ValueError):
                ingest(db, 'other@example.invalid', 'fixture-2', EXPECTED)
            out = Path(work)
            format_outputs(db, out)
            for path in out.glob('*.gz'):
                self.assertEqual(gzip.decompress(path.read_bytes()), path.with_suffix('').read_bytes())
            self.assertEqual(json.loads((out/'RKRPILOT.omf.json').read_text())['verses'][0]['ref'], 'Joh 3:16')
            data = json.loads((out/'JHN.rk-revision-demo.json').read_text())
            self.assertEqual(data['case'], CASE)
            self.assertEqual(data['books']['JHN']['rk-revision-demo'][0][:2], [3,16])
            decide(db,CASE,1,'m-edited')
            with self.assertRaises(ValueError):
                decide(db,CASE,1,'m-approved')
            decide(db,CASE,2,'m-approved')
            self.assertEqual(db.execute('SELECT state,version FROM cases').fetchone(), ('m-approved',2))

    def test_ambiguous_and_editorial(self):
        with connect(':memory:') as db:
            with self.assertRaises(ValueError):
                ingest(db, ACCOUNT, 'fixture-1', 'Miten tätä pitäisi tulkita?')
            ingest(db, ACCOUNT, 'fixture-2', 'Miten Joh. 3:16 pitäisi kääntää?')
            self.assertEqual(db.execute('SELECT queue,state FROM cases').fetchone(), ('editor-review','pending'))
            decide(db,CASE,1,'m-denied')
            self.assertEqual(db.execute('SELECT state FROM cases').fetchone(), ('m-denied',))


if __name__ == '__main__':
    unittest.main()
