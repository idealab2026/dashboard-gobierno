#!/usr/bin/env python3
"""Exporta 18 cuantías de cierre del SMI con sus advertencias y fuentes."""
from pathlib import Path
import catalogo_smi as contract
ROOT=Path(__file__).resolve().parents[1]
def main():
 source=ROOT/'app/data/seed/observations.csv'
 target=ROOT/'dist/data/public-minimum-wage-smi.json'
 raw=contract.encode_csv(source.read_bytes());contract.verify(raw)
 target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
 print('SMI: 18 observaciones de cierre, con procedencia y revisión parcial')
if __name__=='__main__':main()
