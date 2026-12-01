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
import catalogo_empleo_epa as contract
import catalogo_salarios_epa as wages
import select_labour as selector
import catalogo_precios as prices
import catalogo_poblacion as population
SOURCE=(ROOT/'app/data/seed/observations.csv').read_text(encoding='utf-8-sig')

class LabourConsumer(unittest.TestCase):
    def setUp(self):
        self.raw=contract.encode_csv(SOURCE.encode())
        self.sha=hashlib.sha256(self.raw).hexdigest()
        self.manifest={'schema':'idealab.dataset.snapshot.v1','dataset_id':'spain.labour.epa.annual',
            'owner_project':'España en Datos','canonical_source':selector.PRODUCER,
            'source_schema':contract.SCHEMA,'quality':'values_compared_with_ine_tables_2026',
            'sha256':self.sha,'snapshot':'snapshots/'+self.sha+'.json','records':32}
        self.blobs={selector.BASE+'manifest.json':json.dumps(self.manifest).encode(),selector.BASE+self.manifest['snapshot']:self.raw}
    def test_selects_verified_and_falls_back_on_failure(self):
        self.assertEqual(selector.choose(SOURCE,self.blobs.__getitem__)[0]['origin'],'central_verified')
        self.blobs[selector.BASE+self.manifest['snapshot']]=self.raw+b' '
        self.assertEqual(selector.choose(SOURCE,self.blobs.__getitem__)[0]['origin'],'producer_fallback')
        self.manifest['snapshot']='../../other'
        self.blobs[selector.BASE+'manifest.json']=json.dumps(self.manifest).encode()
        self.assertEqual(selector.choose(SOURCE,self.blobs.__getitem__)[0]['origin'],'producer_fallback')
        def unavailable(_): raise OSError('unavailable')
        self.assertEqual(selector.choose(SOURCE,unavailable)[0]['origin'],'producer_fallback')
    def test_loader_combines_four_sources_and_rejects_late_tampering(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/'app/data/seed').mkdir(parents=True);(root/'scripts').mkdir()
            (root/'app/data/seed/observations.csv').write_text(SOURCE,encoding='utf8')
            shutil.copy(ROOT/'app/data/observations.csv.py',root/'app/data/observations.csv.py')
            for name in ('catalogo_empleo_epa','catalogo_salarios_epa','catalogo_precios','catalogo_poblacion'):
                shutil.copy(ROOT/'scripts'/f'{name}.py',root/'scripts'/f'{name}.py')
            pop=population.encode(population.extract(SOURCE));price=prices.encode(prices.extract(SOURCE));wage=wages.encode_csv(SOURCE.encode())
            for name,raw in (('labour',self.raw),('wages',wage),('population',pop),('prices',price)):
                (root/f'.{name}-central.json').write_bytes(raw)
                (root/f'.{name}-build-status.json').write_text(json.dumps({'origin':'central_verified','sha256':hashlib.sha256(raw).hexdigest()}))
            cmd=[sys.executable,str(root/'app/data/observations.csv.py')]
            actual=subprocess.run(cmd,capture_output=True,text=True,check=True).stdout
            self.assertEqual(list(csv.DictReader(io.StringIO(actual))),list(csv.DictReader(io.StringIO(SOURCE))))
            (root/'.labour-central.json').write_bytes(self.raw+b' ')
            self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0)
            (root/'.labour-build-status.json').write_text(json.dumps({'origin':'producer_fallback'}))
            actual=subprocess.run(cmd,capture_output=True,text=True,check=True).stdout
            self.assertEqual(list(csv.DictReader(io.StringIO(actual))),list(csv.DictReader(io.StringIO(SOURCE))))

if __name__=='__main__': unittest.main()
