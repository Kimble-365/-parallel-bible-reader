"""Pinned production-route regression and configured-loader boundary fixtures."""
from pathlib import Path
from unittest.mock import patch
import os
import unittest

import release_version as rules
import test_release_version_edges as fixture_module

HERE = Path(__file__).parent

class RuntimeConfigurationTests(unittest.TestCase):
    def make_repo(self):
        fixture = fixture_module.ReleaseVersionEdgeTests()
        fixture.addCleanup = self.addCleanup
        return fixture.make_repo(), fixture

    def test_pinned_main_root_derives_133(self):
        root = (HERE / 'fixtures/release-version/main-c58-index.html').read_text(encoding='utf-8')
        self.assertEqual(rules.published_version(root), '1.33')

    def test_original_main_133_route_and_130_workflow_fail_before_assets(self):
        root, fixture = self.make_repo()
        fixture.put(root, 'index.html', (HERE / 'fixtures/release-version/main-c58-index.html').read_text())
        fixture.put(root, '.github/workflows/reader-preview.yml',
                    (HERE / 'fixtures/release-version/main-c58-reader-preview.yml').read_text())
        # There is deliberately no v1.33 tree: the original version override
        # must fail first, before any asset scan/network/browser operation.
        with self.assertRaisesRegex(ValueError, 'must not override READER_VERSION'):
            rules.preflight(root)

    def test_runtime_environment_cannot_override_the_route(self):
        root, _ = self.make_repo()
        with patch.dict(os.environ, {'READER_VERSION': '7.42'}):
            with self.assertRaisesRegex(ValueError, 'must not override'):
                rules.preflight(root)

    def test_html_data_root_supersedes_unused_javascript_fallback(self):
        root, fixture = self.make_repo()
        fixture.put(root, 'releases/v7.42/index.html', '<html data-data-path="../../shared-new-data/"></html>')
        fixture.put(root, 'releases/v7.42/reader.js',
                    "const DATA_PATH=document.documentElement.dataset.dataPath||'data/';")
        expected = 'shared-new-data/nested/GEN.js'
        fixture.put(root, expected, 'window.BibleBooks={};')
        self.assertIn(expected, rules.release_paths(root, '7.42'))

    def test_embedded_office_xml_is_not_a_browser_url(self):
        root, fixture = self.make_repo()
        fixture.put(root, 'releases/v7.42/office-template.js',
                    'const xml=`<Relationship Target="../slideLayouts/layout.xml"/>`;')
        self.assertIn('releases/v7.42/office-template.js', rules.release_paths(root, '7.42'))

    def test_template_loader_directory_prefix_includes_every_payload(self):
        root, fixture = self.make_repo()
        fixture.put(root, 'releases/v7.42/loader.js', 'const url=`../v0.7/new-payload/${book}.json.gz`;')
        expected = 'releases/v0.7/new-payload/nested/JHN.json.gz'
        fixture.put(root, expected, b'payload')
        self.assertIn(expected, rules.release_paths(root, '7.42'))

    def test_external_service_worker_asset_is_not_silently_skipped(self):
        root, fixture = self.make_repo()
        fixture.put(root, 'releases/v7.42/sw.js', "const ASSETS=['https://example.test/asset.js'];")
        with self.assertRaisesRegex(ValueError, 'repository-relative local URL'):
            rules.release_paths(root, '7.42')

    def test_absolute_service_worker_asset_is_not_silently_skipped(self):
        root, fixture = self.make_repo()
        fixture.put(root, 'releases/v7.42/sw.js', "const ASSETS=['/asset.js'];")
        with self.assertRaisesRegex(ValueError, 'repository-relative local URL'):
            rules.release_paths(root, '7.42')

    def test_dynamic_service_worker_list_is_rejected(self):
        root, fixture = self.make_repo()
        fixture.put(root, 'releases/v7.42/sw.js', "const ASSETS=['index.html',...computed];")
        with self.assertRaisesRegex(ValueError, 'static string array'):
            rules.release_paths(root, '7.42')

if __name__ == '__main__':
    unittest.main()
