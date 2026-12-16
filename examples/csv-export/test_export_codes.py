import csv
import io
import unittest

from export_codes import export_codes


class ExportTests(unittest.TestCase):
    def test_round_trip(self):
        codes = ["A17", "B,2", 'C"3', "Łódź", "X\rY", "X\nY", "", "A17"]
        rows = csv.reader(io.StringIO(export_codes(codes), newline=""))
        self.assertEqual(list(rows), [[code] for code in codes])

    def test_empty_registry(self):
        self.assertEqual(export_codes([]), "")

    def test_no_header_and_no_mutation(self):
        codes = ["Z9", "A1"]
        self.assertEqual(export_codes(codes), "Z9\r\nA1\r\n")
        self.assertEqual(codes, ["Z9", "A1"])


if __name__ == "__main__":
    unittest.main()
