# Script que recorre la carpeta ./datos, lee cada archivo CSV
# con columnas cedula, fecha y minutos, valida cada fila con
# las funciones de Tramites.py y escribe resumen.csv con el
# total de filas válidas, las descartadas y el promedio de
# minutos. Usa solo la librería estándar (csv, pathlib).
# No debe detenerse si una fila tiene datos inválidos.

import csv
from pathlib import Path

from Tramites import validar_cedula, validar_fecha, clasificar_tiempo_atencion


def procesar_carpeta(carpeta: str = "datos") -> dict:
    base_dir = Path(__file__).resolve().parent
    carpeta_path = (base_dir / carpeta).resolve()
    archivos_csv = sorted(carpeta_path.glob("*.csv"))

    filas_validas = 0
    filas_descartadas = 0
    tiempos_validos = []
    detalles = []

    for archivo in archivos_csv:
        with archivo.open("r", encoding="utf-8", newline="") as fh:
            lector = csv.DictReader(fh)
            validas = 0
            descartadas = 0
            tiempos = []

            for fila in lector:
                cedula = (fila.get("cedula") or "").strip()
                fecha = (fila.get("fecha") or "").strip()
                minutos_raw = (fila.get("minutos") or "").strip()

                try:
                    minutos = int(minutos_raw)
                except (TypeError, ValueError):
                    descartadas += 1
                    continue

                if not validar_cedula(cedula) or not validar_fecha(fecha):
                    descartadas += 1
                    continue

                if minutos < 0:
                    descartadas += 1
                    continue

                validas += 1
                tiempos.append(minutos)
                tiempos_validos.append(minutos)

            promedio = round(sum(tiempos) / len(tiempos), 2) if tiempos else 0.0
            detalles.append({
                "archivo": archivo.name,
                "validas": validas,
                "descartadas": descartadas,
                "promedio": promedio,
            })

            filas_validas += validas
            filas_descartadas += descartadas

    promedio_general = round(sum(tiempos_validos) / len(tiempos_validos), 2) if tiempos_validos else 0.0

    return {
        "archivos": detalles,
        "total_validas": filas_validas,
        "total_descartadas": filas_descartadas,
        "promedio_general": promedio_general,
    }


def escribir_resumen(resumen: dict, salida: str = "resumen.csv") -> None:
    base_dir = Path(__file__).resolve().parent
    salida_path = (base_dir / salida).resolve()

    with salida_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["archivo", "validas", "descartadas", "promedio"])
        writer.writeheader()

        for item in resumen["archivos"]:
            writer.writerow({
                "archivo": item["archivo"],
                "validas": item["validas"],
                "descartadas": item["descartadas"],
                "promedio": item["promedio"],
            })

        writer.writerow({
            "archivo": "TOTAL",
            "validas": resumen["total_validas"],
            "descartadas": resumen["total_descartadas"],
            "promedio": resumen["promedio_general"],
        })


if __name__ == "__main__":
    resumen = procesar_carpeta()
    escribir_resumen(resumen)
    print("Resumen generado en resumen.csv")
    print(resumen)





    