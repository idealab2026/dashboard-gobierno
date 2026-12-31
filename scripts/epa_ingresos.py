"""Reproduce los agregados de «¿Cuántos cobran del Estado?» con la EPA de 2026 T3.

Ejecutar python3 scripts/epa_ingresos.py datos_3t26.zip
Añadir --csv para regenerar app/data/epa-ingresos.csv. Edad 16 representa
16–19 años y 20 indica 20 o más. Sumar códigos para incluir criterios
1 empleo público, 2 pensión o prejubilación y 4 demandante con prestación.
Persona y hogar cuentan individuos de la edad indicada con alguno de los
criterios en primera persona o en algún integrante del hogar, incluido uno mismo.

Fuente primaria INE, https://www.ine.es/ftp/microdatos/epa/datos_3t26.zip
Los cálculos y su fiabilidad son responsabilidad exclusiva de IDEA LAB.
Se procesa el ZIP en memoria y solo se muestran agregados ponderados.
"""
import csv
import io
import sys
import zipfile
from collections import Counter
from decimal import Decimal


def tabular(archivo):
    filas, hogares, ids = [], Counter(), set()
    with zipfile.ZipFile(archivo) as carpeta, carpeta.open("CSV/EPA_2026T3.tab") as tabla:
        for r in csv.DictReader(io.TextIOWrapper(tabla, encoding="latin1"), delimiter="\t"):
            vivienda = r["NVIVI"]
            persona = (vivienda, r["NPERS"])
            if persona in ids or not all(persona):
                raise ValueError("Identificador de persona ambiguo")
            ids.add(persona)
            edad = int(r["EDAD1"])
            if edad < 16:
                continue
            peso = Decimal(r["FACTOREL"])
            empleo = "07" in (r["SITU"], r["SITPLU"])
            pension = any(r[k] in ("02", "05") for k in ("SIDI1", "SIDI2", "SIDI3"))
            demanda = r["OFEMP"] == "1"
            n = sum((empleo, pension, demanda))
            # Cada bit señala un criterio. La unión conserva las coincidencias
            # y evita contar dos veces a la misma persona o unidad de convivencia.
            criterios = int(empleo) + 2 * pension + 4 * demanda
            hogares[vivienda] |= criterios
            filas.append((edad, vivienda, peso, criterios, n, r["AOI"], r["SITU"]))
    grupos = {16: Counter(), 20: Counter()}
    for edad, hogar, peso, criterios, n, aoi, principal in filas:
        c = grupos[edad if edad == 16 else 20]
        c["muestra"] += 1
        c["población"] += peso
        for seleccion in range(1,8):
            if criterios & seleccion:
                c[f"persona_{seleccion}"] += peso
            if hogares[hogar] & seleccion:
                c[f"hogar_{seleccion}"] += peso
        c["solapamiento a descontar"] += peso * max(0, n-1)
        c["ocupados"] += peso * (aoi in ("03","04"))
        c["parados"] += peso * (aoi in ("05","06"))
        c["asalariados públicos principales"] += peso * (principal == "07")
    return grupos


if __name__ == "__main__":
    datos = tabular(sys.argv[1])
    if "--csv" in sys.argv:
        writer = csv.writer(sys.stdout, lineterminator="\n")
        writer.writerow(["edad","criterios","poblacion","persona","hogar"])
        for edad, c in datos.items():
            for i in range(1,8):
                writer.writerow([edad, i, c["población"], c[f"persona_{i}"], c[f"hogar_{i}"]])
        sys.exit(0)
    for edad, c in datos.items():
        print("16 a 19 años" if edad == 16 else "20 años o más")
        for k, v in c.items():
            print(k, v)
    total = datos[16] + datos[20]
    for k in ("ocupados","parados","asalariados públicos principales"):
        print(k, "desde 16 años", total[k])
    for k in ("persona_7", "hogar_7"):
        a, b = datos[20][k], datos[20]["población"]
        x, y = datos[16][k], datos[16]["población"]
        # EDAD1 agrupa 16-19. Extremos al atribuir 18-19 solo a quienes
        # no cumplen la condición o solo a quienes la cumplen.
        print(k, "20+", round(100*a/b, 4), "18+ extremos por edad",
              round(100*a/(b+y-x), 4), round(100*(a+x)/(b+x), 4))
