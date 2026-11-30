#!/usr/bin/env python3
"""Proyección local experimental, sin publicar ni alterar los productores."""
import csv
from decimal import Decimal, InvalidOperation
import hashlib
import io
import json
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1] / "app" / "data" / "seed"
FILES = {'hechos': 'fact_finanzas_publicas_2024.csv',
         'fuentes': 'dim_fuentes_finanzas_publicas.csv',
         'figuras': 'figuras_ingresos_2024.csv'}
REQUIRED = {
    'hechos': {'año', 'categoria', 'subcategoria', 'indicador_id', 'indicador', 'fuente_oficial',
               'valor', 'url_verificable', 'unidad', 'periodo_referencia', 'frecuencia', 'tipo_periodo',
               'estado_dato', 'geo_nivel', 'geo_nombre', 'definicion', 'fecha_revision_fuente', 'notas',
               'lado', 'sector_sec', 'clasificacion', 'codigo', 'parent_codigo', 'nivel', 'vintage',
               'metodologia', 'source_id', 'es_ajuste_vintage', 'es_corte_analitico'},
    'fuentes': {'source_id', 'organismo', 'titulo', 'url', 'uso_en_laboratorio', 'vintage_o_fecha',
                'caracter', 'notas'},
    'figuras': {'año', 'grupo_sec', 'subsector', 'figura', 'valor_mill_eur', 'es_exhaustivo',
                'es_sumable_en_sankey', 'fuente_oficial', 'url_verificable', 'vintage', 'notas'},
}
HOST = 'www.igae.pap.hacienda.gob.es'
STATUSES = {'oficial_revisado', 'oficial_vintage_4t', 'ajuste_tecnico', 'provisional_oficial_2024P'}

def load(folder=ROOT):
    tables, digests = {}, {}
    for kind, filename in FILES.items():
        raw = (folder / filename).read_bytes()
        digests[kind] = hashlib.sha256(raw).hexdigest()
        reader = csv.DictReader(io.StringIO(raw.decode('utf-8-sig'), newline=''), delimiter=';')
        header = reader.fieldnames or []
        if len(header) != len(set(header)) or set(header) != REQUIRED[kind]:
            raise ValueError('Cabecera inválida: ' + kind)
        tables[kind] = list(reader)
        if not tables[kind] or any(None in row or None in row.values() for row in tables[kind]):
            raise ValueError('Filas inválidas: ' + kind)
    return tables, digests

def unique(rows, fields):
    keys = [tuple(row[k] for k in fields) for row in rows]
    if any(not all(key) for key in keys) or len(set(keys)) != len(keys):
        raise ValueError('Identificadores vacíos o duplicados')
    return keys

def safe_url(url):
    parsed = urlsplit(url)
    if parsed.scheme != 'https' or parsed.hostname != HOST or parsed.username or parsed.password or parsed.port:
        raise ValueError('Fuente fuera del dominio previsto')

def number(value):
    try:
        parsed = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError('Valor numérico inválido') from exc
    if not parsed.is_finite():
        raise ValueError('Valor no finito')

def validate(tables):
    facts, sources, figures = (tables[k] for k in ('hechos', 'fuentes', 'figuras'))
    unique(facts, ('indicador_id',)); unique(facts, ('codigo',)); unique(sources, ('source_id',))
    unique(figures, ('año', 'grupo_sec', 'subsector', 'figura'))
    source_ids = {r['source_id'] for r in sources}
    parents = {r['codigo']: r['parent_codigo'] for r in facts}
    for row in facts:
        if row['año'] != '2024' or row['estado_dato'] not in STATUSES or row['source_id'] not in source_ids:
            raise ValueError('Hecho no admitido')
        if row['es_ajuste_vintage'] not in ('sí', 'no') or row['es_corte_analitico'] not in ('sí', 'no'):
            raise ValueError('Indicador de revisión no admitido')
        if bool(row['estado_dato'] == 'ajuste_tecnico') != bool(row['es_ajuste_vintage'] == 'sí'):
            raise ValueError('Ajuste técnico inconsistente')
        if row['parent_codigo'] and row['parent_codigo'] not in parents:
            raise ValueError('Padre ausente')
        safe_url(row['url_verificable']); number(row['valor'])
    for code in parents:
        seen, current = set(), code
        while current:
            if current in seen:
                raise ValueError('Ciclo en jerarquía')
            seen.add(current)
            current = parents[current]
    for row in sources:
        safe_url(row['url'])
    for row in figures:
        if row['año'] != '2024' or row['es_exhaustivo'] != 'no' or row['es_sumable_en_sankey'] != 'no':
            raise ValueError('Limitaciones de figura cambiaron: revisar')
        safe_url(row['url_verificable']); number(row['valor_mill_eur'])

def project(tables, digests):
    validate(tables)
    return {'schema': 'idealab.spain.public_finance.experimental.v1',
            'producer': 'dashboard-gobierno', 'source_files': FILES, 'source_sha256': digests,
            'attribution': 'Fuentes IGAE; selección, notas y conciliación del observatorio.',
            'quality': 'source_import_not_independently_verified',
            'scope': 'Datos importados; las figuras no son exhaustivas ni sumables y el ajuste no es un ingreso.',
            'counts': {kind: len(rows) for kind, rows in tables.items()}, **tables}

def encode(document):
    return (json.dumps(document, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()

if __name__ == '__main__':
    tables, digests = load()
    document = project(tables, digests)
    raw = encode(document)
    target = Path('dist/data/public-finance-producer.json')
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
    print(f"Productor público: {sum(document['counts'].values())} registros; SHA-256 {hashlib.sha256(raw).hexdigest()}")
