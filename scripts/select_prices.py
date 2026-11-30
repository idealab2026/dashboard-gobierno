#!/usr/bin/env python3
"""Selecciona una copia central solo si es idéntica al productor vigente."""
import hashlib
import json
from pathlib import Path
import re
from urllib.request import HTTPRedirectHandler, Request, build_opener
import catalogo_precios as contract

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://idealab2026.github.io/idealab-data/v1/spain/prices-base2021/'
PRODUCER = 'https://idealab2026.github.io/dashboard-gobierno/data/public-prices-base2021.json'
MAX_BYTES = 1_000_000
CENTRAL = ROOT / '.prices-central.json'
STATUS = ROOT / '.prices-build-status.json'
SOURCE = ROOT / 'app/data/seed/observations.csv'

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError('Clave JSON duplicada')
        obj[key] = value
    return obj

def fetch(url):
    request = Request(url, headers={'User-Agent':'IdeaLabPricesConsumer/1.0', 'Accept':'application/json'})
    with build_opener(NoRedirect()).open(request, timeout=20) as response:
        if response.status != 200 or response.geturl() != url:
            raise ValueError('Respuesta HTTP inesperada')
        raw = response.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError('Respuesta demasiado grande')
    return raw

def choose(source, read=fetch):
    local = contract.extract(source)
    local_digest = hashlib.sha256(contract.encode(local)).hexdigest()
    try:
        manifest = json.loads(read(BASE + 'manifest.json'), object_pairs_hook=unique)
        digest = manifest['sha256']
        if (manifest.get('schema') != 'idealab.dataset.snapshot.v1' or manifest.get('dataset_id') != 'spain.prices.base2021.public'
                or manifest.get('owner_project') != 'España en Datos' or manifest.get('canonical_source') != PRODUCER
                or manifest.get('source_schema') != 'idealab.spain.prices.base2021.v1'
                or manifest.get('quality') != 'source_import_not_independently_verified'
                or not isinstance(digest, str) or not re.fullmatch(r'[a-f0-9]{64}', digest)
                or manifest.get('snapshot') != 'snapshots/' + digest + '.json'
                or type(manifest.get('records')) is not int or manifest['records'] != len(local)):
            raise ValueError('Manifiesto central incompatible')
        raw = read(BASE + manifest['snapshot'])
        snapshot = json.loads(raw, object_pairs_hook=unique)
        if not isinstance(snapshot, dict) or set(snapshot) != {'schema', 'records'}:
            raise ValueError('Esquema de snapshot incompatible')
        origin, _ = contract.select(source, raw, digest)
        if origin != 'central_verified':
            raise ValueError('Snapshot central diferente del productor')
        return {'schema':'idealab.consumer.status.v1', 'origin':origin, 'sha256':digest}, raw
    except (OSError, ValueError, TypeError, KeyError, UnicodeDecodeError):
        return {'schema':'idealab.consumer.status.v1', 'origin':'producer_fallback', 'sha256':local_digest}, None

def main():
    source = SOURCE.read_text(encoding='utf-8-sig')
    CENTRAL.unlink(missing_ok=True)
    STATUS.unlink(missing_ok=True)
    state, raw = choose(source)
    if raw is not None:
        CENTRAL.write_bytes(raw)
    STATUS.write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('IPC histórico:', state['origin'], state['sha256'])

if __name__ == '__main__':
    main()
