
from pathlib import Path
import duckdb

BASE_DIR = Path(__file__).resolve().parent

ARCHIVO = BASE_DIR / "datos" / "parquet" / "datatur_oaxaca.parquet"
REPORTES_DIR = BASE_DIR / "reportes"

REPORTES_DIR.mkdir(parents=True, exist_ok=True)

if not ARCHIVO.exists():
    raise FileNotFoundError("No se encontro el archivo Parquet.")

con = duckdb.connect()

ruta = ARCHIVO.as_posix().replace("'", "''")

print("\nREGISTROS ALMACENADOS")
print(
    con.execute(
        f"SELECT COUNT(*) FROM read_parquet('{ruta}')"
    ).fetchdf().to_string(index=False)
)

print("\nESTRUCTURA DEL ARCHIVO")
estructura = con.execute(
    f"DESCRIBE SELECT * FROM read_parquet('{ruta}')"
).fetchdf()

print(estructura.to_string(index=False))

print("\nMUESTRA DE REGISTROS")
muestra = con.execute(
    f"SELECT * FROM read_parquet('{ruta}') LIMIT 10"
).fetchdf()

print(muestra.to_string(index=False))

print("\nREGISTROS POR DESTINO")
destinos = con.execute(
    f"""
    SELECT centro, COUNT(*) AS registros
    FROM read_parquet('{ruta}')
    GROUP BY centro
    ORDER BY registros DESC
    """
).fetchdf()

print(destinos.to_string(index=False))

muestra.to_csv(
    REPORTES_DIR / "muestra_datatur.csv",
    index=False,
    encoding="utf-8-sig"
)

destinos.to_csv(
    REPORTES_DIR / "registros_por_destino.csv",
    index=False,
    encoding="utf-8-sig"
)

estructura.to_csv(
    REPORTES_DIR / "estructura_datatur.csv",
    index=False,
    encoding="utf-8-sig"
)

con.close()

print("\nCONSULTAS FINALIZADAS")
print("Reportes guardados correctamente.")
