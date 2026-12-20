from pathlib import Path
import csv
import importlib
import io
import json
import sys

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / 'scripts'))
source = (root / 'app/data/seed/observations.csv').read_text(encoding='utf-8-sig')
replacement = {}
for name, module in (('population','catalogo_poblacion'), ('prices','catalogo_precios'), ('wages','catalogo_salarios_epa'), ('labour','catalogo_empleo_epa'), ('smi','catalogo_smi')):
    status = root / ('.' + name + '-build-status.json')
    if not status.exists():
        continue
    state = json.loads(status.read_text(encoding='utf-8'))
    if state.get('origin') == 'producer_fallback':
        continue
    if state.get('origin') != 'central_verified':
        raise ValueError('Estado de procedencia inválido')
    contract = importlib.import_module(module)
    central = root / ('.' + name + '-central.json')
    origin, rows = contract.select(source, central.read_bytes(), state.get('sha256'))
    if origin != 'central_verified':
        raise ValueError('El catálogo central ya no coincide con el productor')
    for row in rows:
        key = (row['indicator_id'], row['year'], row['geo_name'])
        if key in replacement: raise ValueError('Conjuntos centrales solapados')
        replacement[key] = row
if not replacement:
    sys.stdout.write(source)
else:
    reader = csv.DictReader(io.StringIO(source, newline=''))
    output = io.StringIO(newline='')
    writer = csv.DictWriter(output, fieldnames=reader.fieldnames, lineterminator='\n')
    writer.writeheader()
    for row in reader:
        key = (row['indicator_id'], row['year'], row['geo_name'])
        writer.writerow(replacement.get(key, row))
    sys.stdout.write(output.getvalue())
