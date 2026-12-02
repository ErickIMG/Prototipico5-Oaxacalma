
from pathlib import Path
import pandas as pd
import time
import statistics

base_dir = Path(__file__).resolve().parent

archivo_csv = (
    base_dir / "datos" / "procesados" /
    "datatur_oaxaca_validado.csv"
)

archivo_parquet = (
    base_dir / "datos" / "parquet" /
    "datatur_oaxaca.parquet"
)

reportes = base_dir / "reportes"
reportes.mkdir(parents=True, exist_ok=True)

if not archivo_csv.exists():
    raise FileNotFoundError(f"No existe: {archivo_csv}")

if not archivo_parquet.exists():
    raise FileNotFoundError(f"No existe: {archivo_parquet}")

def medir_lectura(archivo, formato, repeticiones=5):
    tiempos = []

    for _ in range(repeticiones):
        inicio = time.perf_counter()

        if formato == "CSV":
            datos = pd.read_csv(archivo)
        else:
            datos = pd.read_parquet(archivo)

        fin = time.perf_counter()
        tiempos.append(fin - inicio)

    return len(datos), statistics.mean(tiempos)

registros_csv, tiempo_csv = medir_lectura(
    archivo_csv, "CSV"
)

registros_parquet, tiempo_parquet = medir_lectura(
    archivo_parquet, "PARQUET"
)

tamano_csv = archivo_csv.stat().st_size / 1024
tamano_parquet = archivo_parquet.stat().st_size / 1024

resultados = pd.DataFrame([
    {
        "Formato": "CSV",
        "Registros": registros_csv,
        "Tamano_KB": round(tamano_csv, 2),
        "Tiempo_lectura_segundos": round(tiempo_csv, 6)
    },
    {
        "Formato": "Parquet",
        "Registros": registros_parquet,
        "Tamano_KB": round(tamano_parquet, 2),
        "Tiempo_lectura_segundos": round(tiempo_parquet, 6)
    }
])

print("\nCOMPARACION DE RENDIMIENTO")
print("=" * 55)
print(resultados.to_string(index=False))

if registros_csv != registros_parquet:
    print("\nADVERTENCIA: Los archivos tienen diferente numero de registros.")
else:
    print("\nVERIFICACION: Ambos formatos contienen los mismos registros.")

reduccion = (1 - tamano_parquet / tamano_csv) * 100

print("\nRESULTADOS DE ALMACENAMIENTO")
print(f"Tamano CSV: {tamano_csv:.2f} KB")
print(f"Tamano Parquet: {tamano_parquet:.2f} KB")
print(f"Reduccion de tamano: {reduccion:.2f}%")

if tiempo_parquet < tiempo_csv:
    print("Lectura mas rapida en esta prueba: Parquet")
elif tiempo_csv < tiempo_parquet:
    print("Lectura mas rapida en esta prueba: CSV")
else:
    print("Ambos formatos tuvieron tiempos similares.")

resultados.to_csv(
    reportes / "comparacion_csv_parquet.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nREPORTE GENERADO: comparacion_csv_parquet.csv")
print("PROCESO FINALIZADO")
