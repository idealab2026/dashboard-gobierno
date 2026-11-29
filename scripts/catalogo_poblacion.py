"""Prototipo local: intercambio de dos indicadores públicos de España en Datos.

No descarga, publica ni modifica los datos de origen. El productor vigente
conserva la autoridad y no se recalcula ninguna observación histórica.
"""
import csv
import hashlib
import io
import json
from decimal import Decimal, InvalidOperation
from urllib.parse import urlparse

INDICATORS = {"poblacion_residente": "personas", "crecimiento_poblacion": "%"}
REQUIRED = {"year", "indicator_id", "value", "unit", "period_type", "geo_name", "status", "source", "source_url", "reference_period"}
PUBLIC_COLUMNS = {"year", "category", "subcategory", "indicator_id", "indicator_name", "source", "value", "source_url", "unit", "reference_period", "frequency", "period_type", "status", "geo_level", "geo_name", "definition", "source_revision_date", "notes"}

def extract(csv_text):
    reader = csv.DictReader(io.StringIO(csv_text, newline=""))
    if not reader.fieldnames or set(reader.fieldnames) != PUBLIC_COLUMNS or len(reader.fieldnames) != len(PUBLIC_COLUMNS):
        raise ValueError("Columnas desconocidas, duplicadas o ausentes")
    records, identities = [], set()
    for row in reader:
        if row.get("indicator_id") not in INDICATORS:
            continue
        if None in row or any(v is None for v in row.values()):
            raise ValueError("Fila CSV mal formada")
        indicator = row["indicator_id"]
        if row["geo_name"] != "España" or row["geo_level"] != "País" or row["unit"] != INDICATORS[indicator] or row["period_type"] != "1 de enero":
            raise ValueError("Ámbito, unidad o periodo inesperados")
        if not row["year"].isdigit() or row["reference_period"] != row["year"]:
            raise ValueError("Año o periodo inválidos")
        url = urlparse(row["source_url"])
        if row["status"] not in {"oficial", "provisional", "calculado"} or not row["source"] or url.scheme != "https" or url.hostname not in {"ine.es", "www.ine.es"} or url.username or url.password:
            raise ValueError("Falta procedencia o estado")
        try:
            value = Decimal(row["value"])
            if not value.is_finite() or (indicator == "poblacion_residente" and (value <= 0 or value != value.to_integral_value())):
                raise ValueError("Valor inválido")
        except InvalidOperation as exc:
            raise ValueError("Valor inválido") from exc
        key = (indicator, row["year"], row["geo_name"])
        if key in identities:
            raise ValueError("Observación duplicada")
        identities.add(key)
        records.append(row)
    if not records or {r["indicator_id"] for r in records} != set(INDICATORS):
        raise ValueError("Falta algún indicador")
    return records

def encode(records):
    return (json.dumps({"schema": "idealab.spain.population.v1", "records": records}, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")

def select(producer_csv, central_bytes=None, expected_sha256=None):
    """El central solo se acepta si su huella y todas las filas coinciden."""
    local = extract(producer_csv)
    try:
        if not isinstance(central_bytes, bytes) or not expected_sha256:
            raise ValueError("Snapshot central no disponible")
        if hashlib.sha256(central_bytes).hexdigest() != expected_sha256:
            raise ValueError("Huella incorrecta")
        obj = json.loads(central_bytes)
        if obj.get("schema") != "idealab.spain.population.v1" or obj.get("records") != local:
            raise ValueError("El snapshot difiere del productor")
        return "central_verified", obj["records"]
    except (ValueError, TypeError, AttributeError, UnicodeDecodeError):
        return "producer_fallback", local
