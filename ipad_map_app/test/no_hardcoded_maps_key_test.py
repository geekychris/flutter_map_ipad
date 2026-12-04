"""FLUTMAP-1: the Google Maps API key must not be hardcoded in the iOS runner.

Stdlib only (flutter/dart are not needed). Run from the repo root:
  python3 -m unittest ipad_map_app/test/no_hardcoded_maps_key_test.py
"""
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
APP_DELEGATE = ROOT / "ipad_map_app/ios/Runner/AppDelegate.swift"
KEY_RE = re.compile(r"AIza[0-9A-Za-z_\-]{35}")


class MapsKeyNotHardcoded(unittest.TestCase):
    def test_no_google_api_key_literal_in_tracked_files(self):
        files = subprocess.check_output(
            ["git", "ls-files"], cwd=ROOT, text=True).splitlines()
        hits = []
        for f in files:
            try:
                text = (ROOT / f).read_text(errors="ignore")
            except (IsADirectoryError, FileNotFoundError):
                continue
            if KEY_RE.search(text):
                hits.append(f)  # report path only, never the value
        self.assertEqual(hits, [], "Google API key literal found in: %s" % hits)

    def test_app_delegate_reads_key_from_build_setting(self):
        src = APP_DELEGATE.read_text()
        self.assertRegex(src, r"infoDictionary|object\(forInfoDictionaryKey")
        self.assertNotRegex(src, r'provideAPIKey\(\s*"[^"]+"\s*\)')


if __name__ == "__main__":
    unittest.main()
