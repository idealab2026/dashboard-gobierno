import csv
import hashlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
import catalogo_poblacion as contract
import select_population as selector

SOURCE = (ROOT / 'app/data/seed/observations.csv').read_text(encoding='utf-8-sig')

class PopulationConsumerTests(unittest.TestCase):
    def setUp(self):
        self.rows = contract.extract(SOURCE)
        self.raw = contract.encode(self.rows)
        self.sha = hashlib.sha256(self.raw).hexdigest()
        self.manifest = {'schema':'idealab.dataset.snapshot.v1', 'dataset_id':'spain.population.public', 'owner_project':'España en Datos', 'canonical_source':selector.PRODUCER, 'source_schema':'idealab.spain.population.v1', 'sha256':self.sha, 'snapshot':'snapshots/' + self.sha + '.json', 'records':len(self.rows)}
        self.blobs = {selector.BASE + 'manifest.json':json.dumps(self.manifest).encode(), selector.BASE + self.manifest['snapshot']:self.raw}

    def test_real_contract_selection_and_source_failure(self):
        state, raw = selector.choose(SOURCE, self.blobs.__getitem__)
        self.assertEqual((state['origin'],raw), ('central_verified',self.raw))
        def unavailable(_):
            raise OSError('fuente no disponible')
        self.assertEqual(selector.choose(SOURCE, unavailable)[0]['origin'], 'producer_fallback')
        self.blobs[selector.BASE + self.manifest['snapshot']] = self.raw + b' '
        self.assertEqual(selector.choose(SOURCE, self.blobs.__getitem__)[0]['origin'], 'producer_fallback')

    def test_divergence_and_malicious_manifest_fallback(self):
        changed = [dict(row) for row in self.rows]
        changed[0]['value'] = '999'
        raw = contract.encode(changed)
        digest = hashlib.sha256(raw).hexdigest()
        self.manifest.update(sha256=digest, snapshot='snapshots/' + digest + '.json')
        self.blobs = {selector.BASE + 'manifest.json':json.dumps(self.manifest).encode(), selector.BASE + self.manifest['snapshot']:raw}
        self.assertEqual(selector.choose(SOURCE, self.blobs.__getitem__)[0]['origin'], 'producer_fallback')
        self.manifest['snapshot'] = '../../otro.json'
        self.blobs[selector.BASE + 'manifest.json'] = json.dumps(self.manifest).encode()
        self.assertEqual(selector.choose(SOURCE, self.blobs.__getitem__)[0]['origin'], 'producer_fallback')
        self.blobs[selector.BASE + 'manifest.json'] = b'{"sha256":"a","sha256":"b"}'
        self.assertEqual(selector.choose(SOURCE, self.blobs.__getitem__)[0]['origin'], 'producer_fallback')

    def test_loader_preserves_all_fields_and_detects_late_tampering(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root/'app/data/seed').mkdir(parents=True)
            (root/'scripts').mkdir()
            (root/'app/data/seed/observations.csv').write_text(SOURCE,encoding='utf-8')
            shutil.copy(ROOT/'app/data/observations.csv.py', root/'app/data/observations.csv.py')
            shutil.copy(ROOT/'scripts/catalogo_poblacion.py', root/'scripts/catalogo_poblacion.py')
            loader = [sys.executable,str(root/'app/data/observations.csv.py')]
            initial = subprocess.run(loader, capture_output=True, text=True, check=True).stdout
            self.assertEqual(initial,SOURCE)
            (root/'.population-central.json').write_bytes(self.raw)
            (root/'.population-build-status.json').write_text(json.dumps({'origin':'central_verified','sha256':self.sha}))
            produced = subprocess.run(loader, capture_output=True, text=True, check=True).stdout
            self.assertEqual(list(csv.DictReader(io.StringIO(produced))), list(csv.DictReader(io.StringIO(SOURCE))))
            (root/'.population-central.json').write_bytes(self.raw + b' ')
            self.assertNotEqual(subprocess.run(loader, capture_output=True).returncode,0)
            (root/'.population-build-status.json').write_text(json.dumps({'origin':'producer_fallback'}))
            self.assertEqual(subprocess.run(loader, capture_output=True, text=True, check=True).stdout,SOURCE)

if __name__ == '__main__':
    unittest.main()
