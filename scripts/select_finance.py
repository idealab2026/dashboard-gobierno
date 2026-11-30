#!/usr/bin/env python3
"""Select the central finance snapshot only when equal to local producer bytes."""
import hashlib
import json
from pathlib import Path
import re
from urllib.request import HTTPRedirectHandler, Request, build_opener
import export_finance_producer as producer

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://idealab2026.github.io/idealab-data/v1/spain/public-finance-2024/'
PRODUCER = 'https://idealab2026.github.io/dashboard-gobierno/data/public-finance-producer.json'
MAX_BYTES = 1_000_000
CENTRAL = ROOT / '.finance-central.json'
STATUS = ROOT / '.finance-build-status.json'

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result: raise ValueError('Duplicate JSON key')
        result[key] = value
    return result

def fetch(url):
    request = Request(url, headers={'User-Agent':'IdeaLabFinanceConsumer/1.0','Accept':'application/json'})
    with build_opener(NoRedirect()).open(request, timeout=20) as response:
        if response.status != 200 or response.geturl() != url: raise ValueError('Unexpected HTTP response')
        raw = response.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES: raise ValueError('Oversized response')
    return raw

def choose(tables, digests, read=fetch):
    document = producer.project(tables, digests)
    local = producer.encode(document)
    local_sha = hashlib.sha256(local).hexdigest()
    try:
        manifest = json.loads(read(BASE + 'manifest.json'), object_pairs_hook=unique)
        sha = manifest['sha256']
        if (manifest.get('schema') != 'idealab.dataset.snapshot.v1' or
            manifest.get('dataset_id') != 'spain.public-finance.2024' or
            manifest.get('owner_project') != 'España en Datos' or
            manifest.get('canonical_source') != PRODUCER or
            manifest.get('source_schema') != document['schema'] or
            manifest.get('quality') != 'source_import_not_independently_verified' or
            not isinstance(sha, str) or not re.fullmatch(r'[a-f0-9]{64}', sha) or
            manifest.get('source_sha256') != sha or
            manifest.get('snapshot') != 'snapshots/' + sha + '.json' or
            type(manifest.get('records')) is not int or manifest['records'] != sum(document['counts'].values())):
            raise ValueError('Incompatible central manifest')
        raw = read(BASE + manifest['snapshot'])
        if hashlib.sha256(raw).hexdigest() != sha or raw != local:
            raise ValueError('Central snapshot differs from the producer')
        return {'schema':'idealab.consumer.status.v1','origin':'central_verified','sha256':sha}, raw
    except (OSError, ValueError, TypeError, KeyError, AttributeError, UnicodeDecodeError):
        return {'schema':'idealab.consumer.status.v1','origin':'producer_fallback','sha256':local_sha}, None

def main():
    tables, digests = producer.load()
    CENTRAL.unlink(missing_ok=True)
    STATUS.unlink(missing_ok=True)
    state, raw = choose(tables, digests)
    if raw is not None: CENTRAL.write_bytes(raw)
    STATUS.write_text(json.dumps(state, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print('Finanzas públicas:',state['origin'],state['sha256'])

if __name__ == '__main__': main()
