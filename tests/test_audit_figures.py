import importlib.util
import json
import os
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("audit_figures", ROOT / "tools/audit_figures.py")
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)

class AuditTests(unittest.TestCase):
    def setUp(self):
        self.report = json.loads((ROOT / "data/figure-caption-audit.json").read_text())
    def test_source_version(self):
        self.assertEqual(self.report["source_sha256"], mod.SHA256)
        self.assertEqual(self.report["source"], mod.SOURCE)
    def test_conditional_counts(self):
        for row in self.report["design_rows"]:
            self.assertEqual(row["conditional_total_nmjs"], [row["animal_count_as_reported"] * x for x in row["nested_nmjs_per_mouse"]])
    def test_paired_caption_sampling_units(self):
        self.assertEqual(self.report["doi"], "10.1113/JP285894")
        self.assertIn(("F2", "G,H", "3 mice/genotype at each time point; n=15-20 NMJs/mouse",
                       3, 15, 20), mod.DESIGNS)
        rows = self.report["design_rows"]
        gh, = [r for r in rows if (r["figure"], r["panels"]) == ("F2", "G,H")]
        self.assertEqual(gh["animal_count_as_reported"], 3)
        self.assertEqual(gh["nested_nmjs_per_mouse"], [15, 20])
        cf, = [r for r in self.report["central_panels"]
               if (r["figure"], r["panels"]) == ("F6", "C,F")]
        self.assertEqual(cf["animals_as_reported"], "2-4 mice/age")
        self.assertIsNone(cf["nested_n_per_mouse"])
        self.assertFalse(any(r["figure"] == "F6" for r in rows))
        self.assertIsNone(cf.get("anova_input"))
        self.assertIn("ANOVA not reconstructed", self.report["status"])

    def test_no_recomputed_p(self):
        self.assertTrue(all(x["status"] == "transcribed, not recomputed" for x in self.report["fatigue"]))
        self.assertIn("not reconstructed", self.report["status"])
    def test_reject_other_pdf_or_xml(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "wrong.xml"
            path.write_text("<article></article>")
            with self.assertRaisesRegex(ValueError, "Unexpected source digest"):
                mod.audit(path)
    @unittest.skipUnless(os.environ.get("SERT_XML"), "Set SERT_XML to exact source file for integration comparison")
    def test_original_input(self):
        self.assertEqual(mod.audit(os.environ["SERT_XML"]), self.report)

if __name__ == "__main__":
    unittest.main()
