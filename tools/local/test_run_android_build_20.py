"""Exercise real shell status/output/timeout handling with a fake npm executable."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / 'tools/local/run_android_build_20.sh'


class Diagnostics(unittest.TestCase):
    def run_build(self, body, seconds='5'):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name)
        npm = base / 'npm'
        npm.write_text('#!/usr/bin/env bash\n' + body + '\n')
        npm.chmod(0o755)
        out = base / 'diagnostics'
        env = dict(os.environ, PATH=str(base) + os.pathsep + os.environ['PATH'],
                   READER_ANDROID_DIAGNOSTICS_DIR=str(out),
                   ANDROID_BUILD_TIMEOUT_SECONDS=seconds)
        result = subprocess.run(['bash', str(SCRIPT)], cwd=ROOT, env=env,
                                capture_output=True, text=True, timeout=12)
        return result, out

    def test_success_keeps_original_output_and_source_identity(self):
        result, out = self.run_build('printf "compiler output\\n"; exit 0')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('compiler output', (out / 'build.log').read_text())
        self.assertEqual(json.loads((out / 'result.json').read_text())['build_exit_code'], 0)
        expected = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True)
        self.assertEqual((out / 'source-commit.txt').read_text(), expected)
        self.assertIn('MemTotal:', (out / 'resources.log').read_text())

    def test_compiler_failure_survives_tee(self):
        result, out = self.run_build('echo "compiler failure" >&2; exit 23')
        self.assertEqual(result.returncode, 23)
        self.assertEqual(json.loads((out / 'result.json').read_text())['build_exit_code'], 23)
        self.assertIn('compiler failure', (out / 'build.log').read_text())

    def test_timeout_preserves_partial_log_and_nonzero_status(self):
        result, out = self.run_build('echo "started compiler"; sleep 20', seconds='1')
        self.assertEqual(result.returncode, 124)
        self.assertIn('started compiler', (out / 'build.log').read_text())
        self.assertEqual(json.loads((out / 'result.json').read_text())['build_exit_code'], 124)

    def test_invalid_limit_fails_before_build(self):
        result, out = self.run_build('echo "should not run"', seconds='0')
        self.assertEqual(result.returncode, 2)
        self.assertFalse(out.exists())


if __name__ == '__main__':
    unittest.main()
