"""Regression checks for moving executable code and stored scientific evidence."""
from pathlib import Path
import ast
import hashlib
import json
import unittest
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from project import TASKS


class ProjectLayoutTests(unittest.TestCase):
    def test_launcher_targets_exist(self):
        for name, (_, cwd, command) in TASKS.items():
            with self.subTest(task=name):
                target = (ROOT / cwd / (command[1].replace('.', '/') + '.py')
                          if command[0] == '-m' else ROOT / cwd / command[0])
                self.assertTrue(target.is_file(), target)

    def test_notebooks_find_project_from_both_locations(self):
        import os
        previous = Path.cwd()
        try:
            for cwd in (ROOT, ROOT / 'notebooks'):
                os.chdir(cwd)
                for p in (ROOT / 'notebooks').glob('*.ipynb'):
                    nb = json.loads(p.read_text())
                    boot = next(c for c in nb['cells'] if c.get('id') == 'project-paths')
                    ns = {}
                    exec(''.join(boot['source']), ns)
                    self.assertEqual(ns['PROJECT_ROOT'], ROOT)
        finally:
            os.chdir(previous)

    def test_saved_model_matches_training_provenance(self):
        cfg = json.loads((ROOT / 'results/pinn_single_condition/configuration.json').read_text())
        model = ROOT / 'src/mechanism_comparison/model.py'
        self.assertEqual(hashlib.sha256(model.read_bytes()).hexdigest(), cfg['source_sha256'])

    def test_python_sources_parse(self):
        for folder in ('src', 'studies', 'reconstruction', 'reports'):
            for p in (ROOT / folder).rglob('*.py'):
                with self.subTest(path=str(p.relative_to(ROOT))):
                    ast.parse(p.read_text(), filename=str(p))


if __name__ == '__main__':
    unittest.main()
