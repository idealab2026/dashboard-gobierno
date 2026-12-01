import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"scripts"))
import catalogo_empleo_epa as contrato
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT.parents[1]/'app/data/seed/observations.csv'
class ContratoEPA(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.raw=SOURCE.read_bytes()
 def test_verifies_real_capture_and_unknown_availability(self):
  raw=contrato.encode_csv(self.raw);doc=contrato.verify(raw)
  self.assertEqual(len(doc['records']),32)
  self.assertIsNone(doc['historical_availability'])
  self.assertEqual(doc['primary_snapshot_checked_on'],'2026-12-01')
 def test_corruption_and_alterations_are_rejected(self):
  raw=contrato.encode_csv(self.raw)
  with self.assertRaises(ValueError):contrato.verify(raw+b' ')
  doc=contrato.verify(raw);rows=doc['records'][:];rows[-1]=rows[0]
  with self.assertRaises(ValueError):contrato.validate(rows)
  changed=[dict(r) for r in doc['records']]
  changed[0]['value']='999'
  with self.assertRaises(ValueError):contrato.validate(changed)
  changed=[dict(r) for r in doc['records']]
  changed[0]['reference_period']='1900'
  with self.assertRaises(ValueError):contrato.validate(changed)
  altered=self.raw.replace(b'58.96',b'58.97',1)
  self.assertNotEqual(altered,self.raw)
  with self.assertRaises(ValueError):contrato.encode_csv(altered)
 def test_annual_coherence_rejects_inconsistent_employment(self):
  rows=[dict(x) for x in contrato.verify(contrato.encode_csv(self.raw))['records']]
  for x in rows:
   if x['indicator_id']=='tasa_empleo' and x['year']=='2025':x['value']='90'
  with self.assertRaises(ValueError):contrato.validate(rows)
if __name__=='__main__':unittest.main()
