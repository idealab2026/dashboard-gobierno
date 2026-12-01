#!/usr/bin/env python3
"""Exporta cuatro series públicas EPA cotejadas, sin alterar sus semillas."""
from pathlib import Path
import catalogo_empleo_epa as contract
ROOT=Path(__file__).resolve().parents[1]
def main():
 source=ROOT/'app/data/seed/observations.csv'
 target=ROOT/'dist/data/public-labour-epa.json'
 raw=contract.encode_csv(source.read_bytes());contract.verify(raw)
 target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
 print('Tasas laborales EPA: 32 observaciones contrastadas')
if __name__=='__main__':main()
