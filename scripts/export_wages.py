#!/usr/bin/env python3
"""Exporta la captura salarial pública validada sin alterar el productor."""
from pathlib import Path
import catalogo_salarios_epa as contract

ROOT=Path(__file__).resolve().parents[1]

def main():
    source=ROOT/'app/data/seed/observations.csv'
    target=ROOT/'dist/data/public-wages-epa2024.json'
    raw=contract.encode_csv(source.read_bytes())
    contract.verify(raw)
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_bytes(raw)
    print('Salarios EPA 2024: 30 observaciones de una captura contrastada')

if __name__=='__main__': main()
