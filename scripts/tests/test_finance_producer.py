import copy
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import export_finance_producer as p

class FinanceProjectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tables, cls.digests = p.load()

    def test_preserves_every_field_and_qualification(self):
        result = p.project(self.tables, self.digests)
        self.assertEqual(result['counts'], {'hechos': 99, 'fuentes': 7, 'figuras': 24})
        for kind in ('hechos', 'fuentes', 'figuras'):
            self.assertEqual(result[kind], self.tables[kind])
        adjustment = [r for r in result['hechos'] if r['es_ajuste_vintage'] == 'sí']
        self.assertEqual(len(adjustment), 1)
        self.assertEqual(adjustment[0]['estado_dato'], 'ajuste_tecnico')
        self.assertTrue(all(r['es_exhaustivo'] == 'no' and r['es_sumable_en_sankey'] == 'no'
                            for r in result['figuras']))

    def test_rejects_duplicate_and_missing_reference(self):
        tables = copy.deepcopy(self.tables)
        tables['hechos'].append(copy.deepcopy(tables['hechos'][0]))
        with self.assertRaises(ValueError): p.project(tables, self.digests)
        tables = copy.deepcopy(self.tables)
        tables['hechos'][0]['source_id'] = 'missing'
        with self.assertRaises(ValueError): p.project(tables, self.digests)

    def test_rejects_cycle_and_changed_caveat(self):
        tables = copy.deepcopy(self.tables)
        tables['hechos'][0]['parent_codigo'] = tables['hechos'][0]['codigo']
        with self.assertRaises(ValueError): p.project(tables, self.digests)
        tables = copy.deepcopy(self.tables)
        tables['figuras'][0]['es_sumable_en_sankey'] = 'sí'
        with self.assertRaises(ValueError): p.project(tables, self.digests)

    def test_rejects_untrusted_source_or_nonfinite_value(self):
        tables = copy.deepcopy(self.tables)
        tables['fuentes'][0]['url'] = 'https://example.org/'
        with self.assertRaises(ValueError): p.project(tables, self.digests)
        tables = copy.deepcopy(self.tables)
        tables['hechos'][0]['valor'] = 'NaN'
        with self.assertRaises(ValueError): p.project(tables, self.digests)

if __name__ == '__main__': unittest.main()
