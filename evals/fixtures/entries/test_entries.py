import unittest

from entries import import_codes, submit


class EntryTests(unittest.TestCase):
    def test_submit_trims_code(self):
        entries = []
        self.assertEqual(submit(entries, " A "), "saved")
        self.assertEqual(entries, ["A"])

    def test_import_continues_after_duplicate(self):
        entries = ["A"]
        self.assertEqual(import_codes(entries, ["A", "B"]), ["duplicate", "saved"])
        self.assertEqual(entries, ["A", "B"])
