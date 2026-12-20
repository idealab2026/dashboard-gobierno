#!/usr/bin/env python3
"""Selecciona la captura central de salario mínimo SMI solo al coincidir con el productor."""
import hashlib
import json
from pathlib import Path
import re
from urllib.request import HTTPRedirectHandler, Request, build_opener
import catalogo_smi as contract

ROOT=Path(__file__).resolve().parents[1]
BASE='https://idealab2026.github.io/idealab-data/v1/spain/minimum-wage-smi/'
PRODUCER='https://idealab2026.github.io/dashboard-gobierno/data/public-minimum-wage-smi.json'
MAX_BYTES=1_000_000
CENTRAL=ROOT/'.smi-central.json'
STATUS=ROOT/'.smi-build-status.json'
SOURCE=ROOT/'app/data/seed/observations.csv'

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl): return None

def fetch(url):
    req=Request(url,headers={'User-Agent':'IdeaLabSmiConsumer/1.0','Accept':'application/json'})
    with build_opener(NoRedirect()).open(req,timeout=20) as response:
        if response.status!=200 or response.geturl()!=url: raise ValueError('Respuesta inesperada')
        raw=response.read(MAX_BYTES+1)
    if len(raw)>MAX_BYTES: raise ValueError('Respuesta demasiado grande')
    return raw

def choose(source,read=fetch):
    local=contract.encode_csv(source.encode('utf-8'))
    digest_local=hashlib.sha256(local).hexdigest()
    try:
        manifest=json.loads(read(BASE+'manifest.json'),object_pairs_hook=contract.unique)
        digest=manifest['sha256']
        if (manifest.get('schema')!='idealab.dataset.snapshot.v1' or manifest.get('dataset_id')!='spain.minimum-wage.smi.annual'
            or manifest.get('owner_project')!='España en Datos' or manifest.get('canonical_source')!=PRODUCER
            or manifest.get('source_schema')!=contract.SCHEMA or manifest.get('quality')!='values_compared_with_mites_and_boe_dates'
            or not isinstance(digest,str) or not re.fullmatch(r'[a-f0-9]{64}',digest)
            or manifest.get('snapshot')!='snapshots/'+digest+'.json' or type(manifest.get('records')) is not int or manifest['records']!=18):
            raise ValueError('Manifiesto central incompatible')
        raw=read(BASE+manifest['snapshot'])
        origin,_=contract.select(source,raw,digest)
        if origin!='central_verified': raise ValueError('Snapshot distinto del productor')
        return {'schema':'idealab.consumer.status.v1','origin':origin,'sha256':digest},raw
    except (OSError,ValueError,TypeError,KeyError,UnicodeDecodeError):
        return {'schema':'idealab.consumer.status.v1','origin':'producer_fallback','sha256':digest_local},None

def main():
    source=SOURCE.read_text(encoding='utf-8-sig')
    CENTRAL.unlink(missing_ok=True);STATUS.unlink(missing_ok=True)
    state,raw=choose(source)
    if raw is not None: CENTRAL.write_bytes(raw)
    STATUS.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Salario mínimo SMI:',state['origin'],state['sha256'])

if __name__=='__main__': main()
