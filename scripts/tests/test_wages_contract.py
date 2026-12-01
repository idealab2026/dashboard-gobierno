import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'scripts'))
import catalogo_salarios_epa as contract

SOURCE=Path(__file__).resolve().parents[2]/'app/data/seed/observations.csv'

class WagesContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.raw=SOURCE.read_bytes()
    def test_exact_capture_and_temporal_boundary(self):
        doc=contract.verify(contract.encode_csv(self.raw))
        self.assertEqual(len(doc['records']),30)
        self.assertEqual(doc['primary_snapshot_published_on'],'2025-11-14')
        self.assertIsNone(doc['historical_availability'])
    def test_value_and_historical_metadata_changes_fail(self):
        for before,after in [(b'1684.3',b'1684.4'),(b'2025,annual,annual_average',b'2024,annual,annual_average')]:
            with self.subTest(before=before):
                self.assertIn(before,self.raw)
                with self.assertRaises(ValueError): contract.encode_csv(self.raw.replace(before,after,1))
    def test_duplicate_and_corrupt_snapshots_fail(self):
        raw=contract.encode_csv(self.raw)
        rows=contract.verify(raw)['records'][:]; rows[-1]=rows[0]
        with self.assertRaises(ValueError): contract.validate(rows)
        with self.assertRaises(ValueError): contract.verify(raw+b' ')

if __name__=='__main__': unittest.main()
