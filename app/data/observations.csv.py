from pathlib import Path
import csv
import io
import json
import sys

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / 'scripts'))
import catalogo_poblacion as contract

source = (root / 'app/data/seed/observations.csv').read_text(encoding='utf-8-sig')
central = root / '.population-central.json'
status = root / '.population-build-status.json'
if not status.exists():
    sys.stdout.write(source)
else:
    state = json.loads(status.read_text(encoding='utf-8'))
    if state.get('origin') == 'producer_fallback':
        sys.stdout.write(source)
    elif state.get('origin') == 'central_verified':
        origin, rows = contract.select(source, central.read_bytes(), state.get('sha256'))
        if origin != 'central_verified':
            raise ValueError('El catálogo central ya no coincide con el productor')
        replacement = {(r['indicator_id'], r['year'], r['geo_name']): r for r in rows}
        reader = csv.DictReader(io.StringIO(source, newline=''))
        output = io.StringIO(newline='')
        writer = csv.DictWriter(output, fieldnames=reader.fieldnames, lineterminator='\n')
        writer.writeheader()
        for row in reader:
            key = (row['indicator_id'], row['year'], row['geo_name'])
            writer.writerow(replacement.get(key, row))
        sys.stdout.write(output.getvalue())
    else:
        raise ValueError('Estado de procedencia inválido')
