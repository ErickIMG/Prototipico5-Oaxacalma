
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PARQUET_DIR = BASE_DIR / "datos" / "parquet"

conexion = duckdb.connect()

archivos = {
    "predicciones": "predicciones_integrado.parquet",
    "importancia": "importancia_integrado.parquet",
    "centralidad": "centralidad_integrado.parquet",
    "recomendaciones": "recomendaciones_integrado.parquet",
    "comunidades": "comunidades_integrado.parquet"
}

print("=" * 60)
print("OAXACALMA DATA HUB")
print("CONSULTAS ANALÍTICAS CON DUCKDB")
print("=" * 60)

tablas_cargadas = []

for tabla, archivo in archivos.items():

    ruta = PARQUET_DIR / archivo

    if ruta.exists():
        ruta_sql = ruta.as_posix().replace("'", "''")

        conexion.execute(
            f"CREATE OR REPLACE VIEW {tabla} AS "
            f"SELECT * FROM read_parquet('{ruta_sql}')"
        )

        tablas_cargadas.append(tabla)
        print(f"\nTabla disponible: {tabla}")

    else:
        print(f"\nArchivo no encontrado: {archivo}")

print("\nRESUMEN DE REGISTROS")

for tabla in tablas_cargadas:

    total = conexion.execute(
        f"SELECT COUNT(*) FROM {tabla}"
    ).fetchone()[0]

    print(f"{tabla}: {total} registros")

if "centralidad" in tablas_cargadas:

    print("\nDESTINOS CON MAYOR CENTRALIDAD")

    consulta = conexion.execute("""
        SELECT Destino, Conexiones, Centralidad
        FROM centralidad
        ORDER BY Centralidad DESC
    """).df()

    print(consulta.to_string(index=False))

if "predicciones" in tablas_cargadas:

    print("\nPREDICCIONES DE DEMANDA ALTA")

    consulta = conexion.execute("""
        SELECT destino, anio, mes, demanda_real, demanda_predicha
        FROM predicciones
        WHERE demanda_predicha = 'Alta'
    """).df()

    print(consulta.to_string(index=False))

if "recomendaciones" in tablas_cargadas:

    print("\nRECOMENDACIONES CON MAYOR SIMILITUD")

    consulta = conexion.execute("""
        SELECT
            "Destino de origen",
            "Destino alternativo",
            Similitud
        FROM recomendaciones
        ORDER BY Similitud DESC
        LIMIT 10
    """).df()

    print(consulta.to_string(index=False))

print("\nCONSULTAS FINALIZADAS")
print("Tablas consultadas:", len(tablas_cargadas))

conexion.close()
