"""CSV export for the in-memory registry. Run with Python 3.11+."""

import csv
import io
import sys


def export_codes(entries):
    output = io.StringIO(newline="")
    csv.writer(output).writerows((code,) for code in entries)
    return output.getvalue()


if __name__ == "__main__":
    codes = ["A17", "B,2", 'C"3']
    sys.stdout.buffer.write(export_codes(codes).encode("utf-8"))
