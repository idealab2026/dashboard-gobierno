import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
import export_finance_producer as producer
import select_finance as selector

class FinanceConsumerTests(unittest.TestCase):
    def setUp(self):
        self.tables,self.digests=producer.load()
        self.raw=producer.encode(producer.project(self.tables,self.digests))
        self.sha=hashlib.sha256(self.raw).hexdigest()
        self.manifest={'schema':'idealab.dataset.snapshot.v1','dataset_id':'spain.public-finance.2024',
          'owner_project':'España en Datos','canonical_source':selector.PRODUCER,
          'source_schema':'idealab.spain.public_finance.experimental.v1',
          'quality':'source_import_not_independently_verified','source_sha256':self.sha,
          'sha256':self.sha,'snapshot':'snapshots/'+self.sha+'.json','records':130}
        self.blobs={selector.BASE+'manifest.json':json.dumps(self.manifest).encode(),
                    selector.BASE+self.manifest['snapshot']:self.raw}

    def test_selects_equal_and_falls_back_on_failures(self):
        self.assertEqual(selector.choose(self.tables,self.digests,self.blobs.__getitem__)[0]['origin'],'central_verified')
        self.blobs[selector.BASE+self.manifest['snapshot']]=self.raw+b' '
        self.assertEqual(selector.choose(self.tables,self.digests,self.blobs.__getitem__)[0]['origin'],'producer_fallback')
        self.manifest['snapshot']='../../outside'
        self.blobs[selector.BASE+'manifest.json']=json.dumps(self.manifest).encode()
        self.assertEqual(selector.choose(self.tables,self.digests,self.blobs.__getitem__)[0]['origin'],'producer_fallback')
        def unavailable(_): raise OSError('unavailable')
        self.assertEqual(selector.choose(self.tables,self.digests,unavailable)[0]['origin'],'producer_fallback')

    def test_loaders_preserve_all_three_csv_and_reject_tampering(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            shutil.copytree(ROOT/'app/data/seed',root/'app/data/seed')
            for name in ('_local.py','public-finance.csv.py','public-finance-sources.csv.py','public-finance-tax-figures.csv.py'):
                shutil.copy(ROOT/'app/data'/name,root/'app/data'/name)
            loaders=['public-finance.csv.py','public-finance-sources.csv.py','public-finance-tax-figures.csv.py']
            def execute(name):
                return subprocess.run([sys.executable,str(root/'app/data'/name)],capture_output=True,check=True).stdout
            original=[execute(name) for name in loaders]
            (root/'.finance-central.json').write_bytes(self.raw)
            (root/'.finance-build-status.json').write_text(json.dumps({'origin':'central_verified','sha256':self.sha}))
            self.assertEqual(original,[execute(name) for name in loaders])
            (root/'.finance-central.json').write_bytes(self.raw+b' ')
            self.assertNotEqual(subprocess.run([sys.executable,str(root/'app/data'/loaders[0])],capture_output=True).returncode,0)
            (root/'.finance-build-status.json').write_text(json.dumps({'origin':'producer_fallback'}))
            self.assertEqual(original,[execute(name) for name in loaders])

    def test_changed_local_source_cannot_reuse_old_central_copy(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            shutil.copytree(ROOT/'app/data/seed',root/'app/data/seed')
            shutil.copy(ROOT/'app/data/_local.py',root/'app/data/_local.py')
            shutil.copy(ROOT/'app/data/public-finance.csv.py',root/'app/data/public-finance.csv.py')
            (root/'.finance-central.json').write_bytes(self.raw)
            (root/'.finance-build-status.json').write_text(json.dumps({'origin':'central_verified','sha256':self.sha}))
            with (root/'app/data/seed/fact_finanzas_publicas_2024.csv').open('ab') as stream: stream.write(b'\n')
            result=subprocess.run([sys.executable,str(root/'app/data/public-finance.csv.py')],capture_output=True)
            self.assertNotEqual(result.returncode,0)

if __name__=='__main__': unittest.main()
