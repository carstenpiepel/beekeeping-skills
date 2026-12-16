"""Offline regression checks for the Spec 16 guide. No pesticide advice is generated."""
import re
import unittest
import shutil
import subprocess
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "plugins/beekeeping/skills/varroa-treatment/SKILL.md"
PRODUCTS = GUIDE.with_name("products.md")
REVIEW = ROOT / "specs/16-review.md"


class TreatmentTests(unittest.TestCase):
    def test_revised_label_links(self):
        for guide in (GUIDE, PRODUCTS):
            self.assertIn("075710-00003-20231201.pdf#page=9", guide.read_text())
        products = PRODUCTS.read_text()
        self.assertIn("Fatal if swallowed or inhaled", products)
        for page in range(3, 7):
            self.assertIn(f"073291-00002-20260707.pdf#page={page}", products)

    def test_comparison(self):
        text = GUIDE.read_text() + PRODUCTS.read_text()
        for phrase in ("79671-1", "87243-1", "daily maximum", "60°F", "105°F",
                       "above 77°F", "48-hour restricted-entry interval for treated areas", "14 days", "42 days", "56 days",
                       "resistance", "honey flow", "needs confirmation", "actual removal"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_apiguard_temperature_change(self):
        text = PRODUCTS.read_text()
        guidance = text.split("## Apiguard,")[1].split("## Apivar,")[0]
        example = text.split("## Examples")[1].split("## Credit")[0]
        for section in (guidance, example):
            for term in ("77°F", "ventilation", "manufacturer", "mid-treatment", "[V]"):
                self.assertIn(term, section)

    def test_safety_scope(self):
        guide = GUIDE.read_text()
        products = PRODUCTS.read_text()
        review = REVIEW.read_text()
        self.assertIn("asked or relevant to feasibility", guide)
        self.assertIn("complete label", guide)
        self.assertIn("restricted-entry interval", products)
        for key in ("G10", "A8", "F21"):
            row = next(line for line in review.splitlines() if line.startswith(f"| {key} |"))
            self.assertIn("gloves", row)
            self.assertIn("Approved", row)
        for detail in ("protective coveralls", "Chemical-resistant gloves", "Protective eyewear"):
            self.assertNotIn(detail, products)

    def test_apivar_formulations_have_distinct_timing(self):
        rows = [row.split("|") for row in REVIEW.read_text().splitlines()
                if re.match(r"^\| B[0-9]+ \|", row)]
        self.assertEqual({r[1].strip() for r in rows if "· Approved" in r[4]},
                         {f"B{i}" for i in range(1, 11)})
        section = PRODUCTS.read_text().split("## Apivar, EPA 87243-1")[1].split("## Formic Pro,")[0]
        original, updated = section.split("## Apivar 2.0, EPA 87243-5")
        self.assertIn("56 days", original)
        self.assertIn("Wait at least 14 days", original)
        self.assertNotIn("70 days", original)
        for term in ("3.00%", "one month", "Separate connected strips", "42 days",
                     "With brood present, leave them for 70 days", "before honey flow",
                     "immediately after strip removal", "concurrently", "absconding",
                     "ventilation", "amitraz resistance", "[AVU]"):
            self.assertIn(term, updated)
        self.assertNotIn("56 days", updated)
        self.assertNotIn("14 days", updated)

    def test_norroa_decision_and_placement(self):
        rows = [row.split("|") for row in REVIEW.read_text().splitlines()
                if re.match(r"^\| N[0-9]+ \|", row)]
        self.assertEqual({r[1].strip() for r in rows if "· Approved" in r[4]},
                         {f"N{i}" for i in range(1, 11)})
        section = PRODUCTS.read_text().split("## Norroa")[1].split("## Examples")[0]
        for term in ("94614-4", "brood food", "wait for open brood", "heavy nectar flow",
                     "10 or more frames of bees", "HBHC advises", "honey supers",
                     "one to three weeks", "four pouches per brood box", "Formic Pro separate"):
            self.assertIn(term, section)
        placement, tip = section.split("**Double-deep tip.**")
        self.assertIn("½ inch", placement)
        self.assertIn("[NR7]", placement)
        for term in ("Mann Lake", "feeder shim", "retailer guidance", "[NRM]"):
            self.assertIn(term, tip)

    def test_hopguard_course_and_ventilation(self):
        rows = [row.split("|") for row in REVIEW.read_text().splitlines()
                if re.match(r"^\| H[0-9]+ \|", row)]
        self.assertEqual({r[1].strip() for r in rows if "· Approved" in r[4]},
                         {f"H{i}" for i in range(1, 11)})
        section = PRODUCTS.read_text().split("## HopGuard 3")[1].split("## Norroa")[0]
        for term in ("61671-5", "83623-2", "above 55°F and below 100°F",
                     "fully open the entrance", "screened bottom board", "rim or spacer",
                     "two strips per brood chamber", "14 days", "day 30", "two weeks apart",
                     "one treatment course", "both applications", "four per year",
                     "different mode of action between applications"):
            self.assertIn(term, section)

    def test_formic_pro_scope(self):
        rows = [line for line in REVIEW.read_text().splitlines() if line.startswith("| F")]
        approved = {row.split("|")[1].strip() for row in rows if "· Approved" in row}
        self.assertTrue({f"F{i}" for i in range(1, 23)} <= approved)
        body = PRODUCTS.read_text().split("## Formic Pro, EPA 75710-3")[1].split("## HopGuard 3")[0]
        for term in ("10,000 bees", "50–85°F", "92°F", "day 10", "14-day", "20-day",
                     "honey supers", "mated replacement", "one full month", "in-hive feeding"):
            self.assertIn(term, body)
        self.assertNotIn("gloves", body)

    def test_formic_pro_preparation_precedes_both_regimens(self):
        formic = PRODUCTS.read_text().split("## Formic Pro, EPA 75710-3")[1].split("## HopGuard 3")[0]
        common = formic.split("For the 14-day treatment")[0].split("For the 20-day treatment")[0]
        for text in (GUIDE.read_text(), common):
            for term in ("eco-paper wrap", "wick", "no additional spacer"):
                self.assertIn(term, text.lower())
        for term in ("brood frames undisturbed", "outer sachet", "separate them",
                     "frame top bars", "lower brood chamber"):
            self.assertIn(term, common)

    def test_formic_pro_timing_limits_in_bundled_guide(self):
        lines = PRODUCTS.read_text().splitlines()
        harvest = next(line for line in lines if line.startswith("NOD harvest guidance."))
        repeat = next(line for line in lines if line.startswith("Allow at least one month"))
        for term in ("second strip was delayed", "confirm actual completion", "original day 20"):
            self.assertIn(term, harvest)
        for term in ("start or end", "Do not give an exact restart date", "[FO]"):
            self.assertIn(term, repeat)

    def test_formic_pro_return_visit(self):
        example = next(line for line in PRODUCTS.read_text().splitlines()
                       if line.startswith("- **Formic Pro, June 1, NC.**"))
        visit = date(2026, 6, 1) + timedelta(days=10)
        for term in (f"{visit:%B} {visit.day}", "favor the 14-day", "capped brood",
                     "honey supers", "20-day", "weather", "[FP]", "[FO]"):
            self.assertIn(term, example)
        self.assertRegex(REVIEW.read_text(), r"(?m)^\| F23 \| .* · Approved \|$")

    def test_api_bioxal_approved_and_varroxsan_withheld(self):
        rows = [row for row in REVIEW.read_text().splitlines() if row.startswith("| O")]
        self.assertEqual({row.split("|")[1].strip() for row in rows},
                         {f"O{i}" for i in range(1, 28)})
        for row in rows:
            decision = row.split("|")[-2].strip()
            self.assertIn("· Approved", decision)
        for guide in (GUIDE, PRODUCTS):
            for term in ("VarroxSan", "94413-3"):
                self.assertNotIn(term, guide.read_text())
        for label in ("073291-00002-20260707", "073291-00003-20260515"):
            self.assertIn(label, PRODUCTS.read_text())

    def test_api_bioxal_formulations(self):
        section = PRODUCTS.read_text().split("## Api-Bioxal decision")[1].split("## Apiguard,")[0]
        common, methods = section.split("### Powder, EPA 73291-2")
        powder, rtu = methods.split("### RTU, EPA 73291-3")
        for term in ("capped brood", "monitoring", "rotation", "local Extension", "honey supers"):
            self.assertIn(term, common)
        for term in ("50 mL per colony", "4.0 g per brood chamber", "72 hours",
                     "at least two hours", "acid gas", "3 mL per 1,000 bees"):
            self.assertIn(term, powder)
        for term in ("5 mL per occupied", "premixed", "does not list a respirator"):
            self.assertIn(term, rtu)
        self.assertNotIn("4.0 g", rtu)
        self.assertNotIn("7 to 10 days", section)

    def test_package_installation_today(self):
        examples = PRODUCTS.read_text().split("## Examples")[1].split("## Sources")[0]
        example = next(line for line in examples.splitlines()
                       if line.startswith("- **Installing a broodless package today.**"))
        for term in ("supplier", "monitoring", "Rule out", "72 hours", "after installation",
                     "before brood is capped", "[OP5]", "[OP6]"):
            self.assertIn(term, example)
        self.assertRegex(REVIEW.read_text(), r"(?m)^\| O27 \| .* · Approved \|$")

    def test_calendar_examples(self):
        text = PRODUCTS.read_text()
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
        for guide in (GUIDE, PRODUCTS):
            with self.subTest(guide=guide):
                self.check_sources(guide.read_text())

    def check_sources(self, guide):
        body, sources = guide.split("## Sources")
        keys = set(re.findall(r"\[([A-Z0-9]+)\]", body))
        self.assertEqual(keys, set(re.findall(r'^\[([A-Z0-9]+)\]: https://\S+ ".+\d{4}.+"$', sources, re.M)))
        self.assertTrue({"NC", "AG4", "AP4", "AP5"} <= keys)

    def test_full_guide(self):
        entry = GUIDE.read_text()
        self.assertIn("(products.md)", entry)
        self.assertIn("withhold product advice", entry)
        self.assertIn("(SKILL.md)", PRODUCTS.read_text())
        self.assertLess(len(entry.encode()), 8000)

    def test_resistance_context(self):
        text = GUIDE.read_text()
        for qualifier in ("NC State Extension currently recommends against using Apivar", "can still vary among apiaries",
                          "every mite sampled from five commercial operations",
                          "CheckMite+ (coumaphos)", "residues can accumulate in beeswax",
                          "this skill recommends against its use",
                          "tau-fluvalinate (Apistan) is widespread",
                          "susceptible mite populations may still respond well",
                          "does not recommend Apistan as a routine treatment option"):
            self.assertIn(qualifier, text)

    def test_package_requires_complete_release_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for directory in ("plugins", ".agents/plugins", ".claude-plugin", "LICENSES"):
                shutil.copytree(ROOT / directory, root / directory)
            shutil.copy(ROOT / "validate.py", root)
            product = root / "plugins/beekeeping"
            folder = product / "skills/varroa-treatment"
            reference = folder / "products.md"

            def validate():
                return subprocess.run([sys.executable, str(root / "validate.py")],
                                      capture_output=True, text=True)

            result = validate()
            self.assertEqual(result.returncode, 0, result.stderr)
            reference.unlink()
            self.assertIn("products.md", validate().stderr)
            reference.write_text("**Review copy.**\n" + PRODUCTS.read_text())
            self.assertIn("draft treatment guide", validate().stderr)

    def test_unconfirmed_editions_require_package_check(self):
        for title in ("Norroa", "Apivar 2.0, EPA 87243-5"):
            section = PRODUCTS.read_text().split("## " + title + "\n", 1)[1].split("\n## ", 1)[0]
            self.assertIn("EPA label history was unavailable", section)
            self.assertIn("Withhold this option", section)

    def test_initial_approvals(self):
        review = REVIEW.read_text()
        initial, expansion = review.split("## Formic Pro review")
        self.assertIn("| F1 |", expansion)
        rows = re.findall(r"^\| ((?:US|[GARMX])\d+) \| .*? \| Carsten · 2026-12-14 · Approved(?: as revised)? \|$", initial, re.M)
        expected = ["US1", "M1"] + [f"{key}{n}" for key, count in
                    (("G", 11), ("A", 9), ("R", 3), ("X", 3)) for n in range(1, count + 1)]
        self.assertCountEqual(rows, expected)
        keys = re.findall(r"^\[([A-Z0-9]+)\]:", review, re.M)
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual(set(keys), set(re.findall(r"\]\[([A-Z0-9]+)\]", review)))
        self.assertIn("approved both revised label interpretations", review)
