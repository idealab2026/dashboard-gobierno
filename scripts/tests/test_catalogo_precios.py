import copy
import hashlib
import json
from pathlib import Path
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
import catalogo_precios as c

SOURCE = Path(__file__).resolve().parents[2] / 'app/data/seed/observations.csv'

class PricesContract(unittest.TestCase):
    def setUp(self):
        self.source = SOURCE.read_text(encoding='utf-8-sig')
        self.rows = c.extract(self.source)
        self.raw = c.encode(self.rows)
        self.digest = hashlib.sha256(self.raw).hexdigest()

    def test_preserves_exact_fields_and_records(self):
        self.assertEqual(24, len(self.rows))
        self.assertEqual(set(c.INDICATORS), {r['indicator_id'] for r in self.rows})
        self.assertEqual(self.rows, json.loads(self.raw)['records'])
        self.assertEqual('central_verified', c.select(self.source, self.raw, self.digest)[0])

    def test_mismatch_or_corruption_falls_back(self):
        changed = copy.deepcopy(self.rows)
        changed[0]['value'] = '1.1'
        raw = c.encode(changed)
        self.assertEqual('producer_fallback', c.select(self.source, raw, hashlib.sha256(raw).hexdigest())[0])
        self.assertEqual('producer_fallback', c.select(self.source, self.raw, '0'*64)[0])

    def test_rejects_duplicate_and_mixed_base(self):
        with self.assertRaises(ValueError): c.validate(self.rows + [self.rows[0]])
        changed = copy.deepcopy(self.rows)
        changed[0]['notes'] = 'Base 2026.'
        with self.assertRaises(ValueError): c.validate(changed)

if __name__ == '__main__': unittest.main()
