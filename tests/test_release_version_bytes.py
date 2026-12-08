"""Exercise the complete byte verifier with deterministic offline HTTP responses."""
from contextlib import redirect_stdout
import io
from itertools import count
from pathlib import Path
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

import public_release_115 as verifier
from release_version import release_paths
import test_release_version_edges as fixture_module

VERSION = fixture_module.VERSION


class PublishedByteTests(unittest.TestCase):
    def make_repo(self):
        fixture = fixture_module.ReleaseVersionEdgeTests()
        fixture.addCleanup = self.addCleanup
        root = fixture.make_repo()
        fixture.put(root, f'releases/v{VERSION}/regional-data/new/GEN.json.gz', b'new payload')
        fixture.put(root, f'releases/v{VERSION}/offline-library.js',
                    "const url='../v0.7/shared-corpus/'+book+'.json.gz';")
        fixture.put(root, 'releases/v0.7/shared-corpus/nested/JHN.json.gz', b'shared payload')
        return root

    def run_verifier(self, root, fetch):
        clock = count(0, 1000)
        output = io.StringIO()
        with patch.object(verifier, 'ROOT', root), patch.object(verifier, 'fetch', fetch), \
             patch.object(verifier.time, 'monotonic', lambda: next(clock)), \
             patch.object(verifier.time, 'sleep'), redirect_stdout(output):
            verifier.verify_deployed_release()
        return output.getvalue()

    def test_exact_bytes_cover_new_and_shared_payloads(self):
        root = self.make_repo()
        requested = []
        def fetch(path):
            requested.append(path)
            return (root / path).read_bytes()
        result = self.run_verifier(root, fetch)
        self.assertIn('PASS:', result)
        self.assertEqual(set(requested), release_paths(root, VERSION))
        self.assertIn('releases/v7.42/regional-data/new/GEN.json.gz', requested)
        self.assertIn('releases/v0.7/shared-corpus/nested/JHN.json.gz', requested)

    def test_corrupt_new_payload_remains_a_hash_failure(self):
        root = self.make_repo()
        damaged = 'releases/v7.42/regional-data/new/GEN.json.gz'
        def fetch(path):
            return b'corrupt' if path == damaged else (root / path).read_bytes()
        with self.assertRaisesRegex(AssertionError, 'Published bytes.*' + damaged):
            self.run_verifier(root, fetch)

    def test_http_failure_does_not_count_as_verified(self):
        root = self.make_repo()
        damaged = 'releases/v0.7/shared-corpus/nested/JHN.json.gz'
        def fetch(path):
            if path == damaged:
                raise HTTPError('https://example.test/' + path, 403, 'Forbidden', None, None)
            return (root / path).read_bytes()
        with self.assertRaises(HTTPError) as caught:
            self.run_verifier(root, fetch)
        self.assertEqual(caught.exception.code, 403)

    def test_wrong_published_root_cannot_reach_payload_verification(self):
        root = self.make_repo()
        requested = []
        def fetch(path):
            requested.append(path)
            return b'wrong root'
        with self.assertRaisesRegex(RuntimeError, 'root did not reach'):
            self.run_verifier(root, fetch)
        self.assertEqual(set(requested), {'index.html'})

    def test_fetch_requires_http_200(self):
        class Response:
            status = 403
            def __enter__(self): return self
            def __exit__(self, *args): pass
            def read(self): return b'must not be accepted'
        with patch.object(verifier.urllib.request, 'urlopen', return_value=Response()):
            with self.assertRaisesRegex(AssertionError, 'HTTP 403'):
                verifier.fetch('index.html')

if __name__ == '__main__':
    unittest.main()
