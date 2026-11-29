import csv
import hashlib
import io
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import catalogo_poblacion as contract

SOURCE = (ROOT / "app/data/seed/observations.csv").read_text(encoding="utf-8-sig")

def as_csv(rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()

class PublicPopulationTests(unittest.TestCase):
    def test_extraction_preserves_source_fields_and_provisional_status(self):
        original = list(csv.DictReader(io.StringIO(SOURCE)))
        expected = [r for r in original if r["indicator_id"] in contract.INDICATORS]
        self.assertEqual(contract.extract(SOURCE), expected)
        self.assertTrue(expected)

    def test_verified_and_fallback(self):
        local = contract.extract(SOURCE)
        blob = contract.encode(local)
        digest = hashlib.sha256(blob).hexdigest()
        self.assertEqual(contract.select(SOURCE, blob, digest), ("central_verified", local))
        self.assertEqual(contract.select(SOURCE), ("producer_fallback", local))
        self.assertEqual(contract.select(SOURCE, blob + b" ", digest), ("producer_fallback", local))
        changed = [dict(row) for row in local]
        changed[0]["value"] = "999"
        tampered = contract.encode(changed)
        self.assertEqual(contract.select(SOURCE, tampered, hashlib.sha256(tampered).hexdigest()), ("producer_fallback", local))

    def test_reject_duplicate_wrong_unit_and_unknown_columns(self):
        rows = contract.extract(SOURCE)
        with self.assertRaisesRegex(ValueError, "duplicada"):
            contract.extract(as_csv(rows + [rows[0]]))
        rows[0]["unit"] = "euros"
        with self.assertRaisesRegex(ValueError, "unidad"):
            contract.extract(as_csv(rows))
        with self.assertRaisesRegex(ValueError, "Columnas"):
            contract.extract(SOURCE.replace("year,category,", "year,private_field,category,", 1))

    def test_unrelated_observations_are_excluded(self):
        all_rows = list(csv.DictReader(io.StringIO(SOURCE)))
        other = next(r for r in all_rows if r["indicator_id"] not in contract.INDICATORS)
        chosen = contract.extract(SOURCE)
        self.assertEqual(contract.extract(as_csv(chosen + [other])), chosen)

if __name__ == "__main__":
    unittest.main()
