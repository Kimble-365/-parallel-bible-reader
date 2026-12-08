"""Independent route/configuration/asset coverage regressions for the preflight.

Fixtures use a minimal future release so they cannot pass because the current
release happens to occur in an allowlist. No network or browser is required.
"""
from pathlib import Path
import tempfile
import unittest

from release_version import preflight, published_version, release_paths


VERSION = "7.42"
ROOT_PAGE = """<!doctype html><html><head>
<link rel="canonical" href="https://example.test/reader/releases/v7.42/">
<script>const target=new URL('releases/v7.42/',location.href);
target.search=location.search;target.hash=location.hash;
window.location.replace(target.href);</script>
</head><body><a id="latest-reader" href="releases/v7.42/">Open reader</a>
</body></html>
"""


def workflow(*, global_env="", job_env="", step_env=""):
    return (
        "name: Fixture checks\n"
        "on: push\n"
        "permissions:\n  contents: read\n"
        + global_env
        + "jobs:\n"
        "  reader:\n"
        "    env:\n      READER_VERSION: '1.27'\n"
        "    runs-on: ubuntu-latest\n"
        "    steps:\n      - run: echo historical feature check\n"
        "  published-reader:\n"
        "    if: github.ref == 'refs/heads/main'\n"
        "    runs-on: ubuntu-latest\n"
        + job_env
        + "    steps:\n"
        "      - name: Preflight\n"
        + step_env
        + "        run: python tests/public_release_115.py --preflight\n"
    )


class ReleaseVersionEdgeTests(unittest.TestCase):
    def make_repo(self, yaml=None):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.put(root, "index.html", ROOT_PAGE)
        self.put(root, ".github/workflows/reader-preview.yml", yaml or workflow())
        self.put(root, "legacy/index.html", "archive")
        self.put(root, "releases/index.html", "release history")
        self.put(root, "releases/v7.42/VERSION", VERSION + "\n")
        self.put(root, "releases/v7.42/index.html", "current reader")
        self.put(root, "releases/v7.42/sw.js", "const ASSETS=['index.html'];\n")
        return root

    @staticmethod
    def put(root, relative, content):
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            path.write_bytes(content)
        else:
            path.write_text(content, encoding="utf-8")
        return path

    def test_future_minimal_snapshot_has_no_unrelated_historical_dependencies(self):
        self.assertEqual(preflight(self.make_repo()), VERSION)

    def test_relative_javascript_redirect_only_mismatch_is_rejected(self):
        page = ROOT_PAGE.replace("new URL('releases/v7.42/'", "new URL('releases/v7.41/'")
        with self.assertRaises(ValueError):
            published_version(page)

    def test_missing_canonical_is_rejected(self):
        page = ROOT_PAGE.replace(
            '<link rel="canonical" href="https://example.test/reader/releases/v7.42/">', ""
        )
        with self.assertRaises(ValueError):
            published_version(page)

    def test_missing_redirect_script_is_rejected(self):
        start = ROOT_PAGE.index("<script>")
        end = ROOT_PAGE.index("</script>") + len("</script>")
        with self.assertRaises(ValueError):
            published_version(ROOT_PAGE[:start] + ROOT_PAGE[end:])

    def test_target_url_without_replace_is_not_a_redirect(self):
        page = ROOT_PAGE.replace("window.location.replace(target.href);", "")
        with self.assertRaises(ValueError):
            published_version(page)

    def test_commented_launcher_is_not_an_actual_redirect(self):
        start = ROOT_PAGE.index("<script>") + len("<script>")
        end = ROOT_PAGE.index("</script>")
        launcher = ROOT_PAGE[start:end].replace("\n", " ")
        for body in ("// " + launcher + "\n", "/* " + launcher + " */"):
            with self.subTest(body=body[:20]):
                page = ROOT_PAGE[:start] + body + ROOT_PAGE[end:]
                with self.assertRaises(ValueError):
                    published_version(page)

    def test_launcher_text_inside_a_string_is_not_executed(self):
        start = ROOT_PAGE.index("<script>") + len("<script>")
        end = ROOT_PAGE.index("</script>")
        launcher = ROOT_PAGE[start:end].replace("\n", " ")
        # The URL in the example uses single quotes; the outer double-quoted
        # example string is valid JavaScript but performs no navigation.
        page = ROOT_PAGE[:start] + 'const example="' + launcher + '";' + ROOT_PAGE[end:]
        with self.assertRaises(ValueError):
            published_version(page)

    def test_redirect_target_properties_cannot_override_the_bound_route(self):
        for mutation in (
            "target.pathname='/reader/releases/v7.41/';",
            "target.href='https://example.test/reader/releases/v7.41/';",
        ):
            with self.subTest(mutation=mutation):
                page = ROOT_PAGE.replace("window.location.replace", mutation + "window.location.replace")
                with self.assertRaises(ValueError):
                    published_version(page)

    def test_missing_latest_reader_link_is_rejected(self):
        page = ROOT_PAGE.replace(
            '<a id="latest-reader" href="releases/v7.42/">Open reader</a>', ""
        )
        with self.assertRaises(ValueError):
            published_version(page)

    def test_unrelated_history_link_is_not_an_authoritative_route(self):
        page = ROOT_PAGE.replace("</body>", '<a href="releases/v0.3/">Old release</a></body>')
        self.assertEqual(published_version(page), VERSION)

    def test_other_job_can_keep_its_historical_feature_version(self):
        self.assertEqual(preflight(self.make_repo(workflow())), VERSION)

    def test_global_version_override_is_rejected(self):
        yaml = workflow(global_env="env:\n  READER_VERSION: '7.41'\n")
        with self.assertRaises(ValueError):
            preflight(self.make_repo(yaml))

    def test_global_inline_version_override_is_rejected(self):
        yaml = workflow(global_env="env: {READER_VERSION: '7.41'}\n")
        with self.assertRaises(ValueError):
            preflight(self.make_repo(yaml))

    def test_published_job_inline_version_override_is_rejected(self):
        yaml = workflow(job_env="    env: { READER_VERSION: '7.41' }\n")
        with self.assertRaises(ValueError):
            preflight(self.make_repo(yaml))

    def test_published_step_inline_version_override_is_rejected(self):
        yaml = workflow(step_env="        env: {READER_VERSION: '7.41'}\n")
        with self.assertRaises(ValueError):
            preflight(self.make_repo(yaml))

    def test_missing_legacy_page_fails_preflight(self):
        root = self.make_repo()
        (root / "legacy/index.html").unlink()
        with self.assertRaises((ValueError, FileNotFoundError)) as caught:
            preflight(root)
        self.assertIn("legacy/index.html", str(caught.exception))

    def test_missing_history_page_fails_preflight(self):
        root = self.make_repo()
        (root / "releases/index.html").unlink()
        with self.assertRaises((ValueError, FileNotFoundError)) as caught:
            preflight(root)
        self.assertIn("releases/index.html", str(caught.exception))

    def test_shared_runtime_payload_outside_current_tree_and_sw_is_included(self):
        root = self.make_repo()
        self.put(root, "releases/v7.42/offline-library.js",
                 "const url=new URL('../v1.22/ntgl-data/'+book+'.json.gz',location.href);\n")
        expected = "releases/v1.22/ntgl-data/nested/GEN.json.gz"
        self.put(root, expected, b"new shared corpus payload")
        self.assertIn(expected, release_paths(root, VERSION))

    def test_shared_javascript_dependencies_are_followed_transitively(self):
        root = self.make_repo()
        self.put(root, "releases/v7.42/sw.js",
                 "const ASSETS=['index.html','../v0.7/shared-loader.js'];\n")
        self.put(root, "releases/v0.7/shared-loader.js",
                 "const url=new URL('../v0.8/transitive-data/'+book+'.json.gz',location.href);\n")
        expected = "releases/v0.8/transitive-data/new-family/JHN.json.gz"
        self.put(root, expected, b"transitive corpus")
        paths = release_paths(root, VERSION)
        self.assertIn("releases/v0.7/shared-loader.js", paths)
        self.assertIn(expected, paths)

    def test_missing_runtime_payload_directory_fails_closed(self):
        root = self.make_repo()
        self.put(root, "releases/v7.42/offline-library.js",
                 "const url=new URL('../v6.11/not-created-data/'+book+'.json.gz',location.href);\n")
        with self.assertRaises((ValueError, FileNotFoundError)) as caught:
            release_paths(root, VERSION)
        self.assertIn("not-created-data", str(caught.exception))

    def test_existing_historical_family_cannot_lose_a_required_child(self):
        root = self.make_repo()
        self.put(root, "releases/v1.14/extra-data/GEN.js", b"historical text")
        # The historical v1.14 family exists, but its established sources
        # directory was lost. This must not be silently treated as optional.
        with self.assertRaises((ValueError, FileNotFoundError)) as caught:
            release_paths(root, VERSION)
        self.assertIn("v1.14/sources", str(caught.exception))

    def test_symlink_asset_cannot_escape_repository(self):
        root = self.make_repo()
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        external = Path(temp.name) / "external.js"
        external.write_text("outside repository", encoding="utf-8")
        link = root / "releases/v7.42/escaped.js"
        try:
            link.symlink_to(external)
        except (OSError, NotImplementedError) as error:
            self.skipTest("Symlink creation unavailable: " + str(error))
        with self.assertRaises(ValueError):
            release_paths(root, VERSION)

    def test_even_an_empty_symlink_directory_cannot_escape_repository(self):
        root = self.make_repo()
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        link = root / "releases/v7.42/escaped-directory"
        try:
            link.symlink_to(Path(temp.name), target_is_directory=True)
        except (OSError, NotImplementedError) as error:
            self.skipTest("Symlink creation unavailable: " + str(error))
        self.put(root, "releases/v7.42/sw.js", "const ASSETS=['index.html','escaped-directory'];\n")
        with self.assertRaises(ValueError):
            release_paths(root, VERSION)


if __name__ == "__main__":
    unittest.main()
