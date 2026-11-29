import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from prepare_native_notices_20 import stage,verify_assets,export_name


class LocalNotices(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.root=Path(self.temp.name)
        self.out=self.root/'apps/native-20/native-notices';self.cache=self.root/'cache/registry';self.cache.mkdir(parents=True)
        self.body=b'original source archive\x00\r\n';self.archive=self.cache/'sample-1.0+1.crate';self.archive.write_bytes(self.body)
        lock=self.root/'apps/native-20/src-tauri/Cargo.lock';lock.parent.mkdir(parents=True);lock.write_bytes(b'fixture lock')
        p=self.root/'editor-notes/research/native-notice-review-20.json';p.parent.mkdir(parents=True);p.write_text('{"cases":[],"sources":[]}')
        (self.root/'LICENSE').write_text('Project fixture licence')
        ui=self.root/'apps/native-20/notice-ui';ui.mkdir()
        for name in ('index.html','notices.js'):(ui/name).write_text('UI fixture')
        self.notice='© Fixture\r\n'.encode();self.hash=hashlib.sha256(self.notice).hexdigest()
        self.report={'lock_sha256':hashlib.sha256(lock.read_bytes()).hexdigest(),'all_archive_checksums_verified':True,'source_commit':'fixture',
            'packages':[{'name':'sample','version':'1.0+1','archive':self.archive.name,'archive_sha256':hashlib.sha256(self.body).hexdigest(),
            'declared_license':'MIT','source_archive_url':'https://example.invalid/source'}]}
    def build(self):return stage(self.root,self.out,self.report,{self.hash:self.notice},self.cache.parent)
    def test_exact_sources_notices_and_repeat_manifest(self):
        index=self.build();before=(self.out/'ASSET-MANIFEST.json').read_bytes();self.build()
        self.assertEqual(before,(self.out/'ASSET-MANIFEST.json').read_bytes())
        self.assertEqual((self.out/index['packages'][0]['path']).read_bytes(),self.body)
        self.assertIn(self.notice,(self.out/'ARCHIVED-NOTICES.txt').read_bytes())
    def test_modified_staged_source_rejected(self):
        self.build();(self.out/'crates'/self.archive.name).write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError,'bytes differ'):verify_assets(self.out,self.report['lock_sha256'])
    def test_altered_original_rejected(self):
        self.archive.write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError,'altered source'):self.build()
    def test_stale_lock_rejected(self):
        self.report['lock_sha256']='stale'
        with self.assertRaisesRegex(ValueError,'Stale'):self.build()
    def test_export_name_stays_within_native_whitelist(self):
        self.assertEqual(export_name('sample-1.0+1.crate'),'sample-1.0_1.crate')
        for value in ('','.secret','x'*121):
            with self.assertRaises(ValueError):export_name(value)
    def test_output_cannot_replace_authored_ui(self):
        with self.assertRaisesRegex(ValueError,'generated native'):stage(self.root,self.root/'apps/native-20/notice-ui',self.report,{},self.cache.parent)


if __name__=='__main__':unittest.main()
