"""Publication-safe configuration; runtime paths stay outside public source."""
import importlib
import os
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools' / 'epub' / 'february'))
binding = importlib.import_module('binding')


class Configuration(unittest.TestCase):
    def test_public_sources_do_not_embed_the_current_home(self):
        for name in ['README.md','binding.py','handoff.py','run.py','privacy.py']:
            with self.subTest(file=name):
                self.assertNotIn(str(Path.home()), (binding.HERE / name).read_text())

    def test_handoff_destination_is_explicit_or_workspace_local(self):
        expected = Path(os.environ.get('FEB_DELIVERY', str(binding.QA / 'february-delivery'))).resolve()
        self.assertEqual(binding.DEST, expected)

    def test_private_decisions_are_external_inputs(self):
        self.assertNotEqual(binding.PRIVACY_DECISIONS.parent, binding.HERE)
        self.assertTrue(binding.PRIVACY_DECISIONS.is_file())
        self.assertFalse((binding.HERE / 'privacy-decisions.json').exists())

    def test_core_is_pinned_to_approved_repository_files(self):
        self.assertEqual(len(binding.core_check()), 15)
