#!/usr/bin/env python3
"""Exporta únicamente los datos públicos de IPC histórico admitidos."""
from pathlib import Path
from catalogo_precios import extract, encode

ROOT=Path(__file__).resolve().parents[1]
def main():
    source=ROOT/'app/data/seed/observations.csv'
    target=ROOT/'dist/data/public-prices-base2021.json'
    rows=extract(source.read_text(encoding='utf-8-sig'))
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_bytes(encode(rows))
    print('IPC histórico base 2021:',len(rows),'observaciones')
if __name__=='__main__': main()
