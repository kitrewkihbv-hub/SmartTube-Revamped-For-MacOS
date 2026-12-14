#!/usr/bin/env python3
"""Isolated scanner regression tests; all credential-like values are synthetic."""
import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class SecretScannerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = pathlib.Path(self.temp.name)
        (self.repo / 'scripts').mkdir()
        for name in ('check-no-secrets.sh', 'check-no-secrets.py'):
            shutil.copy(ROOT / 'scripts' / name, self.repo / 'scripts' / name)
        self.git('init', '-q')
        self.git('config', 'user.name', 'Scanner Test')
        self.git('config', 'user.email', 'scanner-test@example.invalid')
        self.git('add', '.')
        self.git('commit', '-qm', 'test scaffold')

    def git(self, *args):
        return subprocess.run(['git', *args], cwd=self.repo, check=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    def scan(self, history=False):
        return subprocess.run(['bash', 'scripts/check-no-secrets.sh'] +
                              (['--history'] if history else []), cwd=self.repo,
                              capture_output=True, text=True)

    def track(self, name, text):
        target = self.repo / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)
        self.git('add', name)

    def test_clean_tree_and_history(self):
        self.assertEqual(self.scan().returncode, 0)
        self.assertEqual(self.scan(history=True).returncode, 0)

    def test_synthetic_token_is_rejected_and_redacted(self):
        value = 'ghp_' + 'x' * 36
        self.track('session.txt', value)
        result = self.scan()
        self.assertEqual(result.returncode, 1)
        self.assertIn('GitHub token', result.stdout)
        self.assertNotIn(value, result.stdout + result.stderr)

    def test_private_config_blocked_but_template_allowed(self):
        self.track('Config/Secrets.xcconfig.example', 'TEAM = YOUR_TEAM_ID')
        self.assertEqual(self.scan().returncode, 0)
        self.track('Config/Secrets.xcconfig', 'TEAM = PLACEHOLDER')
        self.assertEqual(self.scan().returncode, 1)

    def test_deleted_config_is_still_detected_in_history(self):
        name = 'App/GoogleService-Info.plist'
        self.track(name, 'synthetic historical configuration')
        self.git('commit', '-qm', 'add synthetic config')
        self.git('rm', name)
        self.git('commit', '-qm', 'delete synthetic config')
        self.assertEqual(self.scan().returncode, 0)
        result = self.scan(history=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn('history: ' + name, result.stdout)


if __name__ == '__main__':
    unittest.main()
