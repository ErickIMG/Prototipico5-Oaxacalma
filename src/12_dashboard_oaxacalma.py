
from pathlib import Path
import duckdb
import pandas as pd
import matplotlib.pyplot as plt

base_dir = Path(__file__).resolve().parent
archivo = base_dir / "datos" / "parquet" / "datatur_oaxaca.parquet"
reportes = base_dir / "reportes"
reportes.mkdir(parents=True, exist_ok=True)

if not archivo.exists():
    raise FileNotFoundError("No se encontro el archivo Parquet de DataTur.")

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
                (
                    COALESCE(cuartos_ocupados_no_residentes, 0)
                    + COALESCE(cuartos_ocupados_residentes, 0)
                ) * 100.0 / cuartos_disponibles
            ELSE NULL
        END AS ocupacion
    FROM read_parquet('{ruta}')
""")

print("\nDASHBOARD OAXACALMA")
print("=" * 55)

total = conexion.execute(
    "SELECT COUNT(*) FROM turismo"
).fetchone()[0]

print("Registros analizados:", total)

# 1. Ocupacion promedio por destino
destinos = conexion.execute("""
    SELECT
        centro,
        ROUND(AVG(ocupacion), 2) AS ocupacion_promedio
    FROM turismo
    WHERE ocupacion IS NOT NULL
    GROUP BY centro
    ORDER BY ocupacion_promedio DESC
""").df()

# 2. Evolucion anual
anual = conexion.execute("""
    SELECT
        anio,
        centro,
        ROUND(AVG(ocupacion), 2) AS ocupacion_promedio
    FROM turismo
    WHERE ocupacion IS NOT NULL
    GROUP BY anio, centro
    ORDER BY anio, centro
""").df()

# 3. Ocupacion por categoria hotelera
categorias = conexion.execute("""
    SELECT
        categoria,
        ROUND(AVG(ocupacion), 2) AS ocupacion_promedio
    FROM turismo
    WHERE ocupacion IS NOT NULL
    GROUP BY categoria
    ORDER BY ocupacion_promedio DESC
""").df()

# Guardar resultados
destinos.to_csv(
    reportes / "dashboard_destinos.csv",
    index=False,
    encoding="utf-8-sig"
)

anual.to_csv(
    reportes / "dashboard_evolucion_anual.csv",
    index=False,
    encoding="utf-8-sig"
)

categorias.to_csv(
    reportes / "dashboard_categorias.csv",
    index=False,
    encoding="utf-8-sig"
)

# Grafica 1: destinos
plt.figure(figsize=(10, 6))
plt.bar(destinos["centro"], destinos["ocupacion_promedio"])
plt.title("Ocupacion hotelera promedio por destino")
plt.xlabel("Destino")
plt.ylabel("Ocupacion promedio (%)")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(reportes / "dashboard_destinos.png", dpi=300)
plt.close()

# Grafica 2: evolucion anual
plt.figure(figsize=(11, 6))

for centro in anual["centro"].unique():
    datos = anual[anual["centro"] == centro]
    plt.plot(
        datos["anio"],
        datos["ocupacion_promedio"],
        marker="o",
        label=centro
    )

plt.title("Evolucion anual de la ocupacion hotelera")
plt.xlabel("Año")
plt.ylabel("Ocupacion promedio (%)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(reportes / "dashboard_evolucion_anual.png", dpi=300)
plt.close()

# Grafica 3: categorias
plt.figure(figsize=(10, 6))
plt.barh(
    categorias["categoria"].astype(str),
    categorias["ocupacion_promedio"]
)
plt.title("Ocupacion promedio por categoria hotelera")
plt.xlabel("Ocupacion promedio (%)")
plt.ylabel("Categoria")
plt.tight_layout()
plt.savefig(reportes / "dashboard_categorias.png", dpi=300)
plt.close()

# Resumen general
print("\nOCUPACION PROMEDIO POR DESTINO")
print(destinos.to_string(index=False))

print("\nOCUPACION POR CATEGORIA")
print(categorias.to_string(index=False))

print("\nARCHIVOS GENERADOS")
print("- dashboard_destinos.csv")
print("- dashboard_evolucion_anual.csv")
print("- dashboard_categorias.csv")
print("- dashboard_destinos.png")
print("- dashboard_evolucion_anual.png")
print("- dashboard_categorias.png")

conexion.close()

print("\nDASHBOARD GENERADO CORRECTAMENTE")
print("Ubicacion:", reportes)
