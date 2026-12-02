
import pandas as pd
from pathlib import Path
import pyarrow as pa
import pyarrow.parquet as pq

# Rutas del proyecto
BASE_DIR = Path(__file__).resolve().parent
DATOS_DIR = BASE_DIR / "datos" / "procesados"
PARQUET_DIR = BASE_DIR / "datos" / "parquet"

PARQUET_DIR.mkdir(parents=True, exist_ok=True)

# Archivos CSV que se almacenarán en Parquet
archivos = [
    "predicciones_integrado.csv",
    "importancia_integrado.csv",
    "centralidad_integrado.csv",
    "recomendaciones_integrado.csv",
    "comunidades_integrado.csv"
]

print("=" * 55)
print("OAXACALMA DATA HUB")
print("ALMACENAMIENTO EN FORMATO PARQUET")
print("=" * 55)

total_registros = 0
archivos_convertidos = 0

for nombre in archivos:

    ruta_csv = DATOS_DIR / nombre

    if not ruta_csv.exists():
        print(f"\nArchivo no encontrado: {nombre}")
        continue

    # Lectura del archivo CSV
    df = pd.read_csv(ruta_csv, encoding="utf-8-sig")

    # Conversión a tabla PyArrow
    tabla = pa.Table.from_pandas(df, preserve_index=False)

    # Nombre del archivo Parquet
    nombre_parquet = nombre.replace(".csv", ".parquet")
    ruta_parquet = PARQUET_DIR / nombre_parquet

    # Guardar archivo Parquet
    pq.write_table(
        tabla,
        ruta_parquet,
        compression="snappy"
    )

    # Verificar el archivo guardado
    tabla_verificada = pq.read_table(ruta_parquet)

    registros = tabla_verificada.num_rows
    total_registros += registros
    archivos_convertidos += 1

    print(f"\nArchivo convertido: {nombre}")
    print("Registros almacenados:", registros)
    print("Tamaño Parquet:", round(
        ruta_parquet.stat().st_size / 1024, 2
    ), "KB")
    print("Verificación: correcta")

print("\n" + "=" * 55)
print("RESUMEN DEL ALMACENAMIENTO")
print("=" * 55)
print("Archivos convertidos:", archivos_convertidos)
print("Total de registros:", total_registros)
print("Formato: Parquet")
print("Compresión: Snappy")
print("Ubicación:", PARQUET_DIR)

if archivos_convertidos == len(archivos):
    print("\nALMACENAMIENTO COMPLETADO CORRECTAMENTE")
else:
    print("\nALMACENAMIENTO PARCIAL: revisar archivos pendientes")
