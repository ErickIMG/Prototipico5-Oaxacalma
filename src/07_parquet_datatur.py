
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

ORIGEN = BASE_DIR / "datos" / "procesados" / "datatur_oaxaca_validado.csv"
DESTINO_DIR = BASE_DIR / "datos" / "parquet"

DESTINO_DIR.mkdir(parents=True, exist_ok=True)

DESTINO = DESTINO_DIR / "datatur_oaxaca.parquet"

if not ORIGEN.exists():
    raise FileNotFoundError(
        f"No se encontro el archivo: {ORIGEN}"
    )

df = pd.read_csv(ORIGEN, encoding="utf-8-sig")

print("\nREGISTROS ORIGINALES:", len(df))
print("COLUMNAS:", len(df.columns))

df.to_parquet(
    DESTINO,
    engine="pyarrow",
    compression="snappy",
    index=False
)

df_verificado = pd.read_parquet(
    DESTINO,
    engine="pyarrow"
)

tamano_csv = ORIGEN.stat().st_size / 1024
tamano_parquet = DESTINO.stat().st_size / 1024

print("\nVERIFICACION DEL ALMACENAMIENTO")
print("Registros originales:", len(df))
print("Registros almacenados:", len(df_verificado))
print("Columnas almacenadas:", len(df_verificado.columns))
print("Tamano CSV:", round(tamano_csv, 2), "KB")
print("Tamano Parquet:", round(tamano_parquet, 2), "KB")
print("Compresion: Snappy")

if len(df) == len(df_verificado):
    print("\nVERIFICACION CORRECTA")
else:
    print("\nERROR EN LA VERIFICACION")

print("\nARCHIVO GENERADO:", DESTINO)
print("PROCESO FINALIZADO")
