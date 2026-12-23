import tempfile
import unittest
from pathlib import Path

from support import ROOT, fixture, validator, write_csv


class BundleTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.tables = fixture(self.root)

    def result(self, final=False):
        for filename, rows in self.tables.items():
            write_csv(self.root, filename, rows)
        return validator.validate(self.root, final)

    def test_consistent_bundle(self):
        self.assertEqual(self.result(final=True)[0], [])

    def test_planned_test_needs_no_fabricated_execution(self):
        self.tables["uat.csv"][0].update(status="not-run", actual_result="", tested_at="",
                                         tested_by="", evidence_ids="E-1")
        errors, warnings = self.result(final=True)
        self.assertEqual(errors, [])
        self.assertTrue(warnings)

    def test_pass_without_actual_result_fails(self):
        self.tables["uat.csv"][0]["actual_result"] = ""
        self.assertTrue(self.result()[0])

    def test_code_cannot_prove_test_execution(self):
        self.tables["uat.csv"][0]["evidence_ids"] = "E-1"
        self.assertTrue(self.result()[0])

    def test_acceptance_needs_separate_source(self):
        self.tables["uat.csv"][0].update(acceptance_status="accepted",
                                         acceptance_evidence_ids="E-2")
        self.assertTrue(self.result()[0])
        self.tables["uat.csv"][0]["acceptance_evidence_ids"] = "E-3"
        self.assertEqual(self.result()[0], [])

    def test_unknown_and_open_questions_keep_draft(self):
        self.tables["coverage.csv"].append(
            dict(section="BAB II / Aset", status="unknown", evidence_ids="", note="Bukti belum ada")
        )
        self.tables["questions.csv"].append(
            dict(id="Q-1", sections="BAB II", question="Adakah bukti aset?",
                 answer="", status="open", evidence_ids="")
        )
        self.assertEqual(self.result()[0], [])
        self.assertTrue(self.result(final=True)[0])

    def test_deferred_question_requires_actual_decision(self):
        self.tables["questions.csv"].append(
            dict(id="Q-1", sections="BAB II", question="Adakah bukti aset?",
                 answer="Ditunda oleh pengguna", status="deferred", evidence_ids="")
        )
        self.assertTrue(self.result()[0])

    def test_missing_render_prevents_final(self):
        self.tables["artifacts.csv"][0]["rendered_path"] = ""
        self.assertEqual(self.result()[0], [])
        self.assertTrue(self.result(final=True)[0])

    def test_declared_file_must_exist(self):
        self.tables["artifacts.csv"][0]["rendered_path"] = "diagrams/missing.svg"
        self.assertTrue(self.result()[0])

    def test_missing_evidence_is_rejected(self):
        self.tables["coverage.csv"][0]["evidence_ids"] = "E-404"
        self.assertTrue(self.result()[0])

    def test_broken_document_image_is_rejected(self):
        with (self.root / "document.md").open("a") as handle:
            handle.write("\n![Bukti](screenshots/missing.png)\n")
        self.assertTrue(self.result()[0])

    def test_artifact_must_stay_in_bundle(self):
        self.tables["artifacts.csv"][0]["source_path"] = "../outside.mmd"
        self.assertTrue(self.result()[0])

    def test_symlink_cannot_escape_bundle(self):
        with tempfile.TemporaryDirectory() as other:
            outside = Path(other) / "outside.mmd"
            outside.write_text("flowchart LR\n A-->B\n")
            (self.root / "diagrams/escape.mmd").symlink_to(outside)
            self.tables["artifacts.csv"][0]["source_path"] = "diagrams/escape.mmd"
            self.assertTrue(self.result()[0])

    def test_duplicate_id_is_rejected(self):
        self.tables["evidence.csv"].append(self.tables["evidence.csv"][0].copy())
        self.assertTrue(self.result()[0])

    def test_invalid_execution_date_is_rejected(self):
        self.tables["uat.csv"][0]["tested_at"] = "yesterday"
        self.assertTrue(self.result()[0])

    def test_chapter_skip_is_rejected(self):
        path = self.root / "document.md"
        path.write_text(path.read_text().replace("BAB XII.", "BAB XIII."))
        self.assertTrue(self.result()[0])

    def test_missing_required_csv_is_rejected(self):
        (self.root / "uat.csv").unlink()
        self.assertTrue(validator.validate(self.root)[0])

    def test_sample_bundle_is_an_honest_draft(self):
        sample = ROOT / "examples/sample-bundle"
        self.assertEqual(validator.validate(sample)[0], [])
        self.assertTrue(validator.validate(sample, final=True)[0])


if __name__ == "__main__":
    unittest.main()
