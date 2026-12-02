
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

consulta = f"""
SELECT
    centro AS destino,
    anio,
    mes,
    categoria,
    SUM(cuartos_disponibles) AS cuartos_disponibles,
    SUM(cuartos_ocupados_residentes)
        + SUM(cuartos_ocupados_no_residentes) AS cuartos_ocupados,
    ROUND(
        100.0 * (
            SUM(cuartos_ocupados_residentes)
            + SUM(cuartos_ocupados_no_residentes)
        ) / NULLIF(SUM(cuartos_disponibles), 0),
        2
    ) AS ocupacion_porcentaje,
    SUM(llegada_turistas_residentes)
        + SUM(llegada_turistas_no_residentes) AS llegada_turistas,
    SUM(turistas_noche_residentes)
        + SUM(turistas_noche_no_residentes) AS turistas_noche
FROM read_parquet('{ruta}')
GROUP BY centro, anio, mes, categoria
ORDER BY centro, anio, mes, categoria
"""

resultados = con.execute(consulta).fetchdf()

print("\nANALISIS DE OCUPACION HOTELERA")
print("Registros analizados:", len(resultados))
print("\nMUESTRA DE RESULTADOS")
print(resultados.head(15).to_string(index=False))

resultados.to_csv(
    REPORTES_DIR / "analisis_ocupacion_datatur.csv",
    index=False,
    encoding="utf-8-sig"
)

resumen = (
    resultados.groupby("destino")
    .agg(
        meses_registrados=("mes", "count"),
        ocupacion_promedio=("ocupacion_porcentaje", "mean"),
        cuartos_disponibles=("cuartos_disponibles", "sum"),
        cuartos_ocupados=("cuartos_ocupados", "sum")
    )
    .reset_index()
)

resumen["ocupacion_promedio"] = resumen[
    "ocupacion_promedio"
].round(2)

resumen.to_csv(
    REPORTES_DIR / "resumen_turistico_destinos.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nRESUMEN POR DESTINO")
print(resumen.to_string(index=False))

con.close()

print("\nREPORTES GENERADOS")
print("analisis_ocupacion_datatur.csv")
print("resumen_turistico_destinos.csv")
print("\nPROCESO FINALIZADO")
