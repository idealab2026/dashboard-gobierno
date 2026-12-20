import csv
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
import catalogo_smi as contract
import select_smi as selector
SOURCE=(ROOT/'app/data/seed/observations.csv').read_text(encoding='utf-8-sig')

class SmiConsumer(unittest.TestCase):
    def setUp(self):
        self.raw=contract.encode_csv(SOURCE.encode())
        self.sha=hashlib.sha256(self.raw).hexdigest()
        self.manifest={'schema':'idealab.dataset.snapshot.v1','dataset_id':'spain.minimum-wage.smi.annual',
          'owner_project':'España en Datos','canonical_source':selector.PRODUCER,'source_schema':contract.SCHEMA,
          'quality':'values_compared_with_mites_and_boe_dates','sha256':self.sha,
          'snapshot':'snapshots/'+self.sha+'.json','records':18}
        self.blobs={selector.BASE+'manifest.json':json.dumps(self.manifest).encode(),selector.BASE+self.manifest['snapshot']:self.raw}
    def test_selects_or_falls_back_without_losing_context(self):
        state,raw=selector.choose(SOURCE,self.blobs.__getitem__)
        self.assertEqual(state['origin'],'central_verified')
        self.assertEqual(contract.verify(raw)['provenance'],contract.provenance())
        self.blobs[selector.BASE+self.manifest['snapshot']]=self.raw+b' '
        state,raw=selector.choose(SOURCE,self.blobs.__getitem__)
        self.assertEqual(state['origin'],'producer_fallback')
        self.assertIsNone(raw)
        self.assertEqual(contract.verify(contract.encode_csv(SOURCE.encode()))['provenance'],contract.provenance())
        self.manifest['snapshot']='../../otro'
        self.blobs[selector.BASE+'manifest.json']=json.dumps(self.manifest).encode()
        self.assertEqual(selector.choose(SOURCE,self.blobs.__getitem__)[0]['origin'],'producer_fallback')
        def unavailable(_): raise OSError('unavailable')
        self.assertEqual(selector.choose(SOURCE,unavailable)[0]['origin'],'producer_fallback')
    def test_loader_preserves_real_rows_and_rejects_late_tampering(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/'app/data/seed').mkdir(parents=True);(root/'scripts').mkdir()
            (root/'app/data/seed/observations.csv').write_text(SOURCE,encoding='utf8')
            shutil.copy(ROOT/'app/data/observations.csv.py',root/'app/data/observations.csv.py')
            shutil.copy(ROOT/'scripts/catalogo_smi.py',root/'scripts/catalogo_smi.py')
            shutil.copy(ROOT/'scripts/smi_public_provenance.json',root/'scripts/smi_public_provenance.json')
            (root/'.smi-central.json').write_bytes(self.raw)
            (root/'.smi-build-status.json').write_text(json.dumps({'origin':'central_verified','sha256':self.sha}))
            cmd=[sys.executable,str(root/'app/data/observations.csv.py')]
            rows=lambda x:list(csv.DictReader(io.StringIO(x)))
            actual=subprocess.run(cmd,capture_output=True,text=True,check=True).stdout
            self.assertEqual(rows(actual),rows(SOURCE))
            (root/'.smi-central.json').write_bytes(self.raw+b' ')
            self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0)
            (root/'.smi-build-status.json').write_text(json.dumps({'origin':'producer_fallback'}))
            self.assertEqual(rows(subprocess.run(cmd,capture_output=True,text=True,check=True).stdout),rows(SOURCE))

if __name__=='__main__': unittest.main()
