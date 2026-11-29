#!/usr/bin/env python3
"""Exporta únicamente filas públicas validadas para intercambio institucional."""
from pathlib import Path
from catalogo_poblacion import encode, extract

ROOT = Path(__file__).resolve().parents[1]

def main():
    source = ROOT / "app/data/seed/observations.csv"
    target = ROOT / "dist/data/public-population.json"
    records = extract(source.read_text(encoding="utf-8-sig"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(encode(records))
    print(f"Catálogo público de población: {len(records)} observaciones")

if __name__ == "__main__":
    main()
