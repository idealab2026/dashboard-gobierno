"""Public-only offline data loaders. No Google access or tokens."""
import csv
import hashlib
import json
import sys
from pathlib import Path
BASE=Path(__file__).resolve().parent/"seed"
ROOT=Path(__file__).resolve().parents[2]
FINANCE={'fact_finanzas_publicas_2024.csv':'hechos',
         'dim_fuentes_finanzas_publicas.csv':'fuentes',
         'figuras_ingresos_2024.csv':'figuras'}
def read_table(name):
    source=BASE/name
    with source.open(encoding="utf-8-sig",newline="") as stream:
        rows=list(csv.reader(stream,delimiter=";"))
    if len(rows)<2:raise ValueError("Dataset sin filas: "+name)
    status=ROOT/'.finance-build-status.json'
    if name in FINANCE and status.exists():
        state=json.loads(status.read_text(encoding='utf-8'))
        if state.get('origin') == 'central_verified':
            raw=(ROOT/'.finance-central.json').read_bytes()
            if hashlib.sha256(raw).hexdigest()!=state.get('sha256'):
                raise ValueError('Snapshot central alterado')
            doc=json.loads(raw)
            kind=FINANCE[name]
            if (doc.get('schema')!='idealab.spain.public_finance.experimental.v1' or
                doc.get('source_files',{}).get(kind)!=name or
                doc.get('source_sha256',{}).get(kind)!=hashlib.sha256(source.read_bytes()).hexdigest()):
                raise ValueError('Snapshot central distinto de la fuente')
            header=rows[0]; records=doc.get(kind)
            if (not isinstance(records,list) or len(records)!=len(rows)-1 or
                any(not isinstance(row,dict) or set(row)!=set(header) or
                    any(not isinstance(value,str) for value in row.values()) for row in records)):
                raise ValueError('Filas centrales inválidas')
            return [header]+[[row[key] for key in header] for row in records], 'central_verified'
        if state.get('origin') != 'producer_fallback':
            raise ValueError('Estado de finanzas inválido')
    return rows,"snapshot_publico"
def emit_local(name,column_map,delimiter=";"):
    if delimiter!=";":raise ValueError("Delimitador no esperado")
    rows,_=read_table(name)
    writer=csv.writer(sys.stdout,lineterminator="\n")
    writer.writerow([column_map.get(x,x) for x in rows[0]])
    writer.writerows(rows[1:])
