"""EPA del tercer trimestre de 2026. Ocupación principal y tres situaciones declaradas.

python3 scripts/epa_empleo_privado.py datos_3t26.zip > app/data/epa-empleo-privado.csv
Fuente INE https://www.ine.es/ftp/microdatos/epa/datos_3t26.zip
Las estimaciones y su fiabilidad son responsabilidad exclusiva de IDEA LAB.
"""
import csv
import io
import sys
import zipfile
from collections import Counter
from decimal import Decimal


def agrupar(archivo):
    grupos = {k: Counter() for k in ("16-19", "20-64", "65+")}
    vistos = set()
    with zipfile.ZipFile(archivo) as z, z.open("CSV/EPA_2026T3.tab") as f:
        for r in csv.DictReader(io.TextIOWrapper(f, encoding="latin1"), delimiter="\t"):
            pid = (r["NVIVI"], r["NPERS"])
            if not all(pid) or pid in vistos:
                raise ValueError("Identificador de persona inválido")
            vistos.add(pid)
            edad = int(r["EDAD1"])
            if edad < 16:
                continue
            c = grupos["16-19" if edad < 20 else "20-64" if edad < 65 else "65+"]
            w = Decimal(r["FACTOREL"])
            ocupada = r["AOI"] in {"03", "04"}
            publica = r["SITU"] == "07"
            privada = ocupada and not publica
            pension = any(r[k] in {"02", "05"} for k in ("SIDI1", "SIDI2", "SIDI3"))
            senal = publica or r["SITPLU"] == "07" or pension or r["OFEMP"] == "1"
            # La ocupación principal tiene prioridad, incluso si hay dos fuentes de renta.
            c["poblacion"] += w
            c["privado" if privada else "con_ingreso" if senal else "resto"] += w
            c["privado_con_ingreso"] += w * (privada and senal)
            c["publico_principal"] += w * publica
    return grupos


if __name__ == "__main__":
    datos = agrupar(sys.argv[1])
    columnas = ["poblacion", "privado", "con_ingreso", "resto", "privado_con_ingreso", "publico_principal"]
    tabla = csv.writer(sys.stdout, lineterminator="\n")
    tabla.writerow(["edad", *columnas])
    for edad, n in datos.items():
        tabla.writerow([edad, *(n[k] for k in columnas)])
