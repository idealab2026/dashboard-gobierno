import csv
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
import catalogo_smi as contract

class MinimumWageContract(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.raw=(ROOT/'app/data/seed/observations.csv').read_bytes()
 def test_real_values_and_temporal_context_are_preserved(self):
  raw=contract.encode_csv(self.raw);doc=contract.verify(raw)
  self.assertEqual(len(doc['records']),18)
  self.assertEqual(sum(r['reference_period']=='1900' for r in doc['records']),14)
  self.assertTrue(all('septiembre de 2021' in r['notes'] and '950 euros/mes' in r['notes'] for r in doc['records'] if r['year']=='2021'))
  p=doc['provenance'];self.assertIsNone(p['historical_availability'])
  years={x['observed_year']:x for x in p['legal_publications']}
  self.assertEqual((years[2023]['publication_date'],years[2023]['effects_start']),('2023-02-15','2023-01-01'))
  self.assertEqual((years[2021]['publication_date'],years[2021]['effects_start']),('2021-09-29','2021-09-01'))
  self.assertIn('no describe una vigencia continua',p['legal_review'])
  self.assertIn('no es un documento oficial',p['projection_note'].lower())
  self.assertEqual(p['reuse_notices'][1]['attribution_url'],'https://www.boe.es/')
 def test_changes_to_smi_or_provenance_are_rejected(self):
  raw=contract.encode_csv(self.raw)
  with self.assertRaises(ValueError):contract.verify(raw+b' ')
  altered=self.raw.replace(b'13510',b'13511',1)
  self.assertNotEqual(altered,self.raw)
  with self.assertRaises(ValueError):contract.encode_csv(altered)
  doc=contract.verify(raw);rows=[dict(r) for r in doc['records']];rows[0]['reference_period']='2018'
  with self.assertRaises(ValueError):contract.validate(rows)
  rows=[dict(r) for r in doc['records']];row=next(r for r in rows if r['year']=='2021');row['notes']=''
  with self.assertRaises(ValueError):contract.validate(rows)
  rows=[dict(r) for r in doc['records']];rows[-1]=dict(rows[0])
  with self.assertRaises(ValueError):contract.validate(rows)
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'provenance.json';p.write_bytes(contract.PROVENANCE.read_bytes()+b' ')
   with patch.object(contract,'PROVENANCE',p),self.assertRaises(ValueError):contract.encode_csv(self.raw)
 def test_unrelated_data_can_change_without_reissuing_smi(self):
  altered=self.raw.replace(b'tasa_actividad',b'tasa_actividax',1)
  self.assertNotEqual(altered,self.raw)
  self.assertEqual(contract.encode_csv(altered),contract.encode_csv(self.raw))
 def test_selection_rejects_tampering_and_keeps_source(self):
  local=contract.encode_csv(self.raw);source=self.raw.decode('utf-8-sig')
  status,rows=contract.select(source,local,contract.EXPECTED_SHA)
  self.assertEqual(status,'central_verified');self.assertEqual(rows,contract.verify(local)['records'])
  for candidate,digest in ((None,None),(local+b'x',contract.EXPECTED_SHA),(local,'0'*64)):
   status,rows=contract.select(source,candidate,digest)
   self.assertEqual(status,'producer_fallback');self.assertEqual(rows,contract.verify(local)['records'])
if __name__=='__main__':unittest.main()
