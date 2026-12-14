"""Offline regression checks for the Spec 16 candidate. No pesticide advice is generated."""
import json
import re
import unittest
import shutil
import subprocess
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANDIDATE = ROOT / "specs/candidates/varroa-treatment/SKILL.md"
REVIEW = ROOT / "specs/16-review.md"


class TreatmentTests(unittest.TestCase):
    def test_comparison(self):
        text = CANDIDATE.read_text()
        for phrase in ("79671-1", "87243-1", "daily maximum", "60°F", "105°F",
                       "above 77°F", "restricted-entry interval of 48 hours", "14 days", "42 days", "56 days",
                       "resistance", "honey flow", "needs confirmation", "actual removal"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_calendar_examples(self):
        text = CANDIDATE.read_text()
        start = date(2026, 9, 1)
        for offset in (14, 42, 42 + 14, 56 + 14):
            day = start + timedelta(days=offset)
            self.assertIn(f"{day:%B} {day.day}", text)

    def test_traceability(self):
        spec = (ROOT / "specs/16-varroa-treatment.md").read_text()
        review = REVIEW.read_text()
        ids = re.findall(r"^\| (TRT-E?\d+) \|", spec, re.M)
        self.assertEqual(len(ids), 12)
        self.assertCountEqual(ids, re.findall(r"^\| (TRT-E?\d+) \|", review, re.M))
        guide = CANDIDATE.read_text()
        body, sources = guide.split("## Sources")
        keys = set(re.findall(r"\[([A-Z0-9]+)\]", body))
        self.assertEqual(keys, set(re.findall(r'^\[([A-Z0-9]+)\]: https://\S+ ".+\d{4}.+"$', sources, re.M)))
        self.assertTrue({"EPA", "NC", "HB", "AG4", "AG5", "AP4", "AP5"} <= keys)

    def test_resistance_context(self):
        text = CANDIDATE.read_text()
        for qualifier in ("NC State advises against Apivar", "varies among apiaries",
                          "CheckMite+ (coumaphos)", "Apistan (tau-fluvalinate)",
                          "susceptible mites may respond"):
            self.assertIn(qualifier, text)

    def test_premature_promotion_fails_even_with_matching_manifest_version(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for directory in ("plugins", ".agents/plugins", ".claude-plugin", "LICENSES"):
                shutil.copytree(ROOT / directory, root / directory)
            shutil.copy(ROOT / "validate.py", root)
            product = root / "plugins/beekeeping"
            version = json.loads((product / "plugin.json").read_text())["version"]
            copy = product / "skills/varroa-treatment/SKILL.md"
            copy.parent.mkdir()
            copy.write_text(CANDIDATE.read_text().replace('version: "1.1.0"', f'version: "{version}"'))
            result = subprocess.run([sys.executable, str(root / "validate.py")],
                                    capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("TRT-7", result.stderr)

    def test_pending_review_stays_outside_plugin(self):
        self.assertIn("Pending", REVIEW.read_text())
        self.assertFalse((ROOT / "plugins/beekeeping/skills/varroa-treatment").exists())
