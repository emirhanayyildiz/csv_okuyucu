import tempfile
import unittest
from pathlib import Path
from importlib.util import module_from_spec, spec_from_file_location

spec = spec_from_file_location(
    "csv_reader",
    Path(__file__).resolve().parents[1] / "csv_okuyucu.py",
)
module = module_from_spec(spec)
spec.loader.exec_module(module)


class CsvReaderTests(unittest.TestCase):
    def test_reads_comma_delimited_file(self):
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "people.csv"
            file_path.write_text("id,name\n1,Ada\n2,Grace\n", encoding="utf-8")
            headers, rows = module.read_csv_file(file_path)
        self.assertEqual(headers, ["id", "name"])
        self.assertEqual(rows, [["1", "Ada"], ["2", "Grace"]])

    def test_reads_semicolon_delimited_file(self):
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "items.csv"
            file_path.write_text("id;item\n1;book\n", encoding="utf-8")
            headers, rows = module.read_csv_file(file_path)
        self.assertEqual(headers, ["id", "item"])
        self.assertEqual(rows, [["1", "book"]])

    def test_rejects_missing_file_and_invalid_row_limit(self):
        with self.assertRaises(FileNotFoundError):
            module.read_csv_file("missing-file.csv")
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "valid.csv"
            file_path.write_text("a\n1\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                module.read_csv_file(file_path, 0)


if __name__ == "__main__":
    unittest.main()
