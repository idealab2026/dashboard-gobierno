"""Peso de las prestaciones sociales netas en la renta del hogar.

python3 scripts/ecv_peso_prestaciones.py datos_2025.zip
INE, ECV 2025, ingresos de 2024. Elaboración de IDEA LAB.
https://www.ine.es/ftp/microdatos/ecv/ecv_b2013/datos_2025.zip
"""
import csv
import sys
from decimal import Decimal
from io import BytesIO, TextIOWrapper
from zipfile import ZipFile


def registros(archivo, tipo):
    tabla = f"ECV_T{tipo}_2025"
    with ZipFile(archivo) as fuente, ZipFile(BytesIO(fuente.read(tabla + ".zip"))) as datos:
        with datos.open(f"CSV/{tabla}.tab") as f:
            yield from csv.DictReader(TextIOWrapper(f, encoding="latin1"), delimiter="\t")


def estimar(archivo):
    rentas = {}
    for h in registros(archivo, "h"):
        hogar = int(h["HB030"])
        if hogar in rentas:
            raise ValueError("Hogar repetido en el fichero de hogares")
        disponible = Decimal(h["HY020"])
        rentas[hogar] = disponible, disponible - Decimal(h["HY023"])
    universo = mayoria = Decimal(0)
    vistos = set()
    for r in registros(archivo, "r"):
        persona = int(r["RB030"])
        if persona in vistos:
            raise ValueError("Persona repetida en el fichero de miembros")
        vistos.add(persona)
        # Los dos últimos dígitos identifican a la persona dentro del hogar.
        renta, prestaciones = rentas[persona // 100]
        if int(r["RB081"]) < 18 or renta <= 0:
            continue
        peso = Decimal(r["RB050"])
        if peso <= 0:
            raise ValueError("Ponderación de adulto inválida")
        universo += peso
        if prestaciones * 2 > renta:
            mayoria += peso
    return universo, mayoria


if __name__ == "__main__":
    total, parte = estimar(sys.argv[1])
    print("Adultos en hogares con renta positiva", round(total))
    print("Con prestaciones superiores al 50 % de esa renta", round(parte))
    print("Porcentaje de adultos", round(100 * parte / total, 4))
