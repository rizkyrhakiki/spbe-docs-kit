import unittest

from support import load


app = load("examples/sample-project/app.py", "sample_report_app")


class SampleProjectTests(unittest.TestCase):
    def setUp(self):
        self.db = app.demo_connection()
        self.addCleanup(self.db.close)
        self.service = app.ReportService(self.db)
        self.owner = app.Actor(1, "operator")
        self.other = app.Actor(2, "operator")

    def test_empty_title_is_rejected_without_insert(self):
        with self.assertRaises(ValueError):
            self.service.create(self.owner, "  ")
        self.assertEqual(self.db.execute("SELECT count(*) FROM reports").fetchone()[0], 0)

    def test_other_operator_cannot_read_report(self):
        report_id = self.service.create(self.owner, "Laporan latihan")
        with self.assertRaises(PermissionError):
            self.service.get(self.other, report_id)
        self.assertEqual(self.service.get(self.owner, report_id)["status"], "draft")

    def test_submit_rejects_repeated_transition(self):
        report_id = self.service.create(self.owner, "Laporan latihan")
        self.service.submit(self.owner, report_id)
        self.assertEqual(self.service.get(self.owner, report_id)["status"], "submitted")
        with self.assertRaises(ValueError):
            self.service.submit(self.owner, report_id)


if __name__ == "__main__":
    unittest.main()
