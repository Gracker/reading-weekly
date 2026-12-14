"""Source metadata is pinned to the archived input revision, not the current release."""
import importlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools' / 'epub'))
build = importlib.import_module('build')


class SourceManifest(unittest.TestCase):
    def test_current_release_does_not_replace_source_revision(self):
        with tempfile.TemporaryDirectory() as name:
            month = Path(name)
            (month / 'manifest.json').write_text(json.dumps({'epub_sha256': 'current-revised-book'}))
            history = month / 'releases' / '2026-01-r2.json'
            history.parent.mkdir()
            history.write_text(json.dumps({'epub_sha256': build.PIN}))
            with patch.object(build, 'MONTH', month):
                self.assertEqual(build.source_manifest()['epub_sha256'], build.PIN)

    def test_original_checkout_without_history_still_loads(self):
        with tempfile.TemporaryDirectory() as name:
            month = Path(name)
            (month / 'manifest.json').write_text(json.dumps({'epub_sha256': build.PIN}))
            with patch.object(build, 'MONTH', month):
                self.assertEqual(build.source_manifest()['epub_sha256'], build.PIN)
