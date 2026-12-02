
from pathlib import Path
import duckdb

base_dir = Path(__file__).resolve().parent
archivo = base_dir / "datos" / "parquet" / "datatur_oaxaca.parquet"
salida = base_dir / "reportes"
salida.mkdir(parents=True, exist_ok=True)

if not archivo.exists():
    raise FileNotFoundError(f"No se encontro el archivo: {archivo}")

conexion = duckdb.connect()

ruta = archivo.as_posix()

conexion.execute(f"""
    CREATE VIEW turismo AS
    SELECT
        anio,
        mes,
        centro,
        categoria,
        cuartos_disponibles,
        COALESCE(cuartos_ocupados_no_residentes, 0)
        + COALESCE(cuartos_ocupados_residentes, 0)
            AS cuartos_ocupados,
        CASE
            WHEN cuartos_disponibles > 0 THEN
                ROUND(
                    (
                        COALESCE(cuartos_ocupados_no_residentes, 0)
                        + COALESCE(cuartos_ocupados_residentes, 0)
                    ) * 100.0 / cuartos_disponibles,
                    2
                )
            ELSE NULL
        END AS ocupacion_porcentaje,
        COALESCE(llegada_turistas_no_residentes, 0)
        + COALESCE(llegada_turistas_residentes, 0)
            AS llegada_turistas,
        COALESCE(turistas_noche_no_residentes, 0)
        + COALESCE(turistas_noche_residentes, 0)
            AS turistas_noche
    FROM read_parquet('{ruta}')
""")

print("\nCONSULTAS ANALITICAS DE OAXACALMA")
print("Registros disponibles:",
      conexion.execute("SELECT COUNT(*) FROM turismo").fetchone()[0])

consultas = {
    "ocupacion_por_destino": """
        SELECT
            centro,
            COUNT(*) AS registros,
            ROUND(AVG(ocupacion_porcentaje), 2) AS ocupacion_promedio,
            SUM(cuartos_disponibles) AS cuartos_disponibles,
            SUM(cuartos_ocupados) AS cuartos_ocupados
        FROM turismo
        GROUP BY centro
        ORDER BY ocupacion_promedio DESC
    """,

    "ocupacion_por_anio": """
        SELECT
            anio,
            centro,
            ROUND(AVG(ocupacion_porcentaje), 2) AS ocupacion_promedio
        FROM turismo
        GROUP BY anio, centro
        ORDER BY anio, centro
    """,

    "ocupacion_por_categoria": """
        SELECT
            categoria,
            COUNT(*) AS registros,
            ROUND(AVG(ocupacion_porcentaje), 2) AS ocupacion_promedio
        FROM turismo
        GROUP BY categoria
        ORDER BY ocupacion_promedio DESC
    """,

    "meses_mayor_ocupacion": """
        SELECT
            centro,
            anio,
            mes,
            ROUND(AVG(ocupacion_porcentaje), 2) AS ocupacion_promedio
        FROM turismo
        GROUP BY centro, anio, mes
        ORDER BY ocupacion_promedio DESC
        LIMIT 15
    """
}

for nombre, consulta in consultas.items():
    resultado = conexion.execute(consulta).df()

    destino = salida / f"{nombre}.csv"
    resultado.to_csv(
        destino,
        index=False,
        encoding="utf-8-sig"
    )

    print(f"\n{nombre.upper()}")
    print(resultado.to_string(index=False))
    print("Reporte generado:", destino.name)

conexion.close()

print("\nCONSULTAS FINALIZADAS")
print("Reportes generados:", len(consultas))
print("Ubicacion:", salida)
