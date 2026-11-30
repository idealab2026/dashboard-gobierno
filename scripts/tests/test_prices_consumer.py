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
import catalogo_precios as contract
import select_prices as selector
import catalogo_poblacion as population
SOURCE=(ROOT/'app/data/seed/observations.csv').read_text(encoding='utf-8-sig')

class PricesConsumerTests(unittest.TestCase):
    def setUp(self):
        self.rows=contract.extract(SOURCE)
        self.raw=contract.encode(self.rows)
        self.sha=hashlib.sha256(self.raw).hexdigest()
        self.manifest={'schema':'idealab.dataset.snapshot.v1','dataset_id':'spain.prices.base2021.public',
            'owner_project':'España en Datos','canonical_source':selector.PRODUCER,
            'source_schema':contract.SCHEMA,'quality':'source_import_not_independently_verified',
            'sha256':self.sha,'snapshot':'snapshots/'+self.sha+'.json','records':len(self.rows)}
        self.blobs={selector.BASE+'manifest.json':json.dumps(self.manifest).encode(),
                    selector.BASE+self.manifest['snapshot']:self.raw}

    def test_selection_and_failures(self):
        self.assertEqual(selector.choose(SOURCE,self.blobs.__getitem__)[0]['origin'],'central_verified')
        self.blobs[selector.BASE+self.manifest['snapshot']]=self.raw+b' '
        self.assertEqual(selector.choose(SOURCE,self.blobs.__getitem__)[0]['origin'],'producer_fallback')
        self.manifest['snapshot']='../../outside'
        self.blobs[selector.BASE+'manifest.json']=json.dumps(self.manifest).encode()
        self.assertEqual(selector.choose(SOURCE,self.blobs.__getitem__)[0]['origin'],'producer_fallback')
        def unavailable(_): raise OSError('unavailable')
        self.assertEqual(selector.choose(SOURCE,unavailable)[0]['origin'],'producer_fallback')

    def test_loader_preserves_rows_and_checks_late_tampering(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            (root/'app/data/seed').mkdir(parents=True)
            (root/'scripts').mkdir()
            (root/'app/data/seed/observations.csv').write_text(SOURCE,encoding='utf8')
            shutil.copy(ROOT/'app/data/observations.csv.py',root/'app/data/observations.csv.py')
            shutil.copy(ROOT/'scripts/catalogo_precios.py',root/'scripts/catalogo_precios.py')
            loader=[sys.executable,str(root/'app/data/observations.csv.py')]
            self.assertEqual(subprocess.run(loader,capture_output=True,text=True,check=True).stdout,SOURCE)
            (root/'.prices-central.json').write_bytes(self.raw)
            (root/'.prices-build-status.json').write_text(json.dumps({'origin':'central_verified','sha256':self.sha}))
            actual=subprocess.run(loader,capture_output=True,text=True,check=True).stdout
            self.assertEqual(list(csv.DictReader(io.StringIO(actual))),list(csv.DictReader(io.StringIO(SOURCE))))
            (root/'.prices-central.json').write_bytes(self.raw+b' ')
            self.assertNotEqual(subprocess.run(loader,capture_output=True).returncode,0)
            (root/'.prices-build-status.json').write_text(json.dumps({'origin':'producer_fallback'}))
            self.assertEqual(subprocess.run(loader,capture_output=True,text=True,check=True).stdout,SOURCE)

    def test_population_and_prices_together(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            (root/'app/data/seed').mkdir(parents=True)
            (root/'scripts').mkdir()
            (root/'app/data/seed/observations.csv').write_text(SOURCE,encoding='utf8')
            shutil.copy(ROOT/'app/data/observations.csv.py',root/'app/data/observations.csv.py')
            for module in ('catalogo_precios','catalogo_poblacion'):
                shutil.copy(ROOT/'scripts'/f'{module}.py',root/'scripts'/f'{module}.py')
            pop=population.encode(population.extract(SOURCE))
            for name,raw in (('prices',self.raw),('population',pop)):
                (root/f'.{name}-central.json').write_bytes(raw)
                (root/f'.{name}-build-status.json').write_text(json.dumps({'origin':'central_verified','sha256':hashlib.sha256(raw).hexdigest()}))
            actual=subprocess.run([sys.executable,str(root/'app/data/observations.csv.py')],capture_output=True,text=True,check=True).stdout
            self.assertEqual(list(csv.DictReader(io.StringIO(actual))),list(csv.DictReader(io.StringIO(SOURCE))))

if __name__=='__main__': unittest.main()
