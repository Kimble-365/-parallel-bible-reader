from pathlib import Path
import tempfile
import unittest

from release_version import preflight, published_version, release_paths


ROOT_PAGE = """<!doctype html>
<link rel="canonical" href="https://example.test/releases/v1.33/">
<script>const target=new URL('releases/v1.33/', location.href);window.location.replace(target.href);</script>
<a id="latest-reader" href="releases/v1.33/">Open reader</a>
"""


class ReleaseVersionTests(unittest.TestCase):
    def test_derives_single_version_from_root_route(self):
        self.assertEqual(published_version(ROOT_PAGE), "1.33")

    def test_rejects_conflicting_root_route_versions(self):
        page = ROOT_PAGE.replace("v1.33/", "v1.32/", 1)
        with self.assertRaisesRegex(ValueError, "exactly one release version"):
            published_version(page)

    def make_repo(self, workflow: str = "  published-reader:\n    if: main\n") -> Path:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        (root / "index.html").write_text(ROOT_PAGE, encoding="utf-8")
        (root / ".github/workflows").mkdir(parents=True)
        (root / ".github/workflows/reader-preview.yml").write_text(workflow, encoding="utf-8")
        app = root / "releases/v1.33"
        (app / "regional-data/nested").mkdir(parents=True)
        (app / "VERSION").write_text("1.33\n", encoding="utf-8")
        (app / "sw.js").write_text(
            "const ASSETS=['index.html','regional-data'];", encoding="utf-8"
        )
        (app / "index.html").write_text("reader", encoding="utf-8")
        (app / "regional-data/nested/GEN.json.gz").write_bytes(b"fixture")
        for version, folders in {
            "v1.13": ("extra-data",),
            "v1.14": ("extra-data", "sources"),
            "v1.15": ("extra-data", "sources"),
            "v1.18": ("packed-data", "japanese-data", "sources"),
            "v1.19": ("ruby-data",),
            "v1.25": ("syriac-data", "syriac-index", "syriac-lexicon", "sources"),
            "v1.28": ("study-data", "sources/tsk"),
        }.items():
            for folder in folders:
                directory = root / "releases" / version / folder
                directory.mkdir(parents=True, exist_ok=True)
                (directory / "fixture.bin").write_bytes(b"old")
        for path in ("legacy/index.html", "releases/index.html",
                     "releases/v1.13/extra-data/JHN.js"):
            target = root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(b"fixture")
        return root

    def test_preflight_rejects_manual_workflow_override(self):
        workflow = (
            "  published-reader:\n    env:\n      READER_VERSION: '1.30'\n"
            "    if: main\n"
        )
        with self.assertRaisesRegex(ValueError, "must not override READER_VERSION"):
            preflight(self.make_repo(workflow))

    def test_preflight_accepts_route_as_only_version_source(self):
        self.assertEqual(preflight(self.make_repo()), "1.33")

    def test_current_release_tree_is_included_including_nested_new_data(self):
        root = self.make_repo()
        paths = release_paths(root, "1.33")
        self.assertIn("releases/v1.33/regional-data/nested/GEN.json.gz", paths)
        self.assertIn("releases/v1.19/ruby-data/fixture.bin", paths)
        self.assertIn("releases/v1.28/sources/tsk/fixture.bin", paths)

    def test_version_marker_must_match_root_route(self):
        root = self.make_repo()
        (root / "releases/v1.33/VERSION").write_text("1.32\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "must contain the selected"):
            preflight(root)


if __name__ == "__main__":
    unittest.main()
