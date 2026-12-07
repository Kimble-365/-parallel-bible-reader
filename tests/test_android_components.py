import hashlib
import importlib.util
from pathlib import Path
import struct
import tempfile
import unittest
import zipfile
s=importlib.util.spec_from_file_location('components',Path(__file__).resolve().parents[1]/'tools/inspect_android_components.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Tests(unittest.TestCase):
    def package(self,entries):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);p=Path(t.name)/'test.apk'
        with zipfile.ZipFile(p,'w') as z:
            for k,v in entries:z.writestr(k,v)
        return p,hashlib.sha256(p.read_bytes()).hexdigest()
    def test_hash_rejected(self):
        p,_=self.package([('a',b'x')])
        with self.assertRaisesRegex(ValueError,'SHA-256'):m.inspect(p,'0'*64)
    def test_original_notices_and_versions(self):
        raw=b'Copyright example\r\nLicense\xff'
        p,h=self.package([('META-INF/test-LICENSE',raw),('META-INF/androidx.core_core.version',b'1.2.3')]);r=m.inspect(p,h)
        import base64
        self.assertEqual(base64.b64decode(r['notices'][0]['original_base64']),raw)
        self.assertEqual(r['version_markers'][0]['value'],'1.2.3');self.assertFalse(r['public_release_approved'])
    def test_paths_rejected(self):
        p,h=self.package([('../escape',b'x')])
        with self.assertRaises(ValueError):m.inspect(p,h)
    def test_dex_descriptors(self):
        data=bytearray(112);data[:8]=b'dex\n035\0';struct.pack_into('<II',data,56,1,112);data+=struct.pack('<I',116);data+=b'\x11Landroidx/core/A;\0'
        self.assertEqual(m.dex_packages(data)['descriptor_packages'],{'androidx.core':1})
        self.assertEqual(m.dex_packages(data)['defined_classes'],0)
    def test_defined_classes_exclude_references(self):
        data=bytearray(112);data[:8]=b'dex\n035\0'
        struct.pack_into('<II',data,56,2,112);struct.pack_into('<II',data,64,2,120)
        struct.pack_into('<II',data,96,1,128)
        data+=struct.pack('<II',160,176)+struct.pack('<II',0,1)
        data+=struct.pack('<I',0)+bytes(28)
        data+=b'\x0eLapp/Actual;\0';data+=bytes(176-len(data));data+=b'\x10Ljava/lang/Object;\0'
        result=m.dex_packages(data)
        self.assertEqual(result['defined_packages'],{'app':1})
        self.assertIn('java.lang',result['descriptor_packages'])
    def test_malformed_dex_fails(self):
        with self.assertRaises(ValueError):m.dex_packages(b'wrong')
if __name__=='__main__':unittest.main()
