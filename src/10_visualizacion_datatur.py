
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent

ARCHIVO = BASE_DIR / "datos" / "parquet" / "datatur_oaxaca.parquet"
REPORTES_DIR = BASE_DIR / "reportes"
EVIDENCIAS_DIR = BASE_DIR / "evidencias"

REPORTES_DIR.mkdir(parents=True, exist_ok=True)
EVIDENCIAS_DIR.mkdir(parents=True, exist_ok=True)

if not ARCHIVO.exists():
    raise FileNotFoundError("No se encontro el archivo Parquet.")

df = pd.read_parquet(ARCHIVO)

df["cuartos_disponibles"] = pd.to_numeric(
    df["cuartos_disponibles"], errors="coerce"
)

df["cuartos_ocupados_residentes"] = pd.to_numeric(
    df["cuartos_ocupados_residentes"], errors="coerce"
)

df["cuartos_ocupados_no_residentes"] = pd.to_numeric(
    df["cuartos_ocupados_no_residentes"], errors="coerce"
)

df["cuartos_ocupados"] = (
    df["cuartos_ocupados_residentes"].fillna(0)
    + df["cuartos_ocupados_no_residentes"].fillna(0)
)

df["cuartos_disponibles"] = df["cuartos_disponibles"].fillna(0)

resumen = (
    df.groupby("centro", as_index=False)
    .agg(
        cuartos_disponibles=("cuartos_disponibles", "sum"),
        cuartos_ocupados=("cuartos_ocupados", "sum")
    )
)

resumen["ocupacion_global_pct"] = (
    100 * resumen["cuartos_ocupados"]
    / resumen["cuartos_disponibles"].replace(0, pd.NA)
)

resumen["ocupacion_global_pct"] = (
    resumen["ocupacion_global_pct"].round(2)
)

resumen = resumen.sort_values(
    "ocupacion_global_pct",
    ascending=False
)

resumen.to_csv(
    REPORTES_DIR / "resumen_ponderado_datatur.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nOCUPACION GLOBAL PONDERADA")
print(resumen.to_string(index=False))

anual = (
    df.groupby(["centro", "anio"], as_index=False)
    .agg(
        cuartos_disponibles=("cuartos_disponibles", "sum"),
        cuartos_ocupados=("cuartos_ocupados", "sum")
    )
)

anual["ocupacion_pct"] = (
    100 * anual["cuartos_ocupados"]
    / anual["cuartos_disponibles"].replace(0, pd.NA)
)

anual["ocupacion_pct"] = anual["ocupacion_pct"].round(2)

anual.to_csv(
    REPORTES_DIR / "ocupacion_anual_datatur.csv",
    index=False,
    encoding="utf-8-sig"
)

plt.figure(figsize=(10, 6))

plt.bar(
    resumen["centro"],
    resumen["ocupacion_global_pct"]
)

plt.title("Ocupacion hotelera global por destino")
plt.xlabel("Destino turistico")
plt.ylabel("Ocupacion global (%)")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()

plt.savefig(
    EVIDENCIAS_DIR / "ocupacion_por_destino.png",
    dpi=300
)
plt.close()

plt.figure(figsize=(11, 6))

for destino in anual["centro"].unique():
    datos_destino = anual[anual["centro"] == destino]

    plt.plot(
        datos_destino["anio"],
        datos_destino["ocupacion_pct"],
        marker="o",
        label=destino
    )

plt.title("Evolucion anual de la ocupacion hotelera")
plt.xlabel("Anio")
plt.ylabel("Ocupacion (%)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    EVIDENCIAS_DIR / "evolucion_anual_datatur.png",
    dpi=300
)
plt.close()

plt.figure(figsize=(10, 6))

posiciones = range(len(resumen))
ancho = 0.35

plt.bar(
    [p - ancho / 2 for p in posiciones],
    resumen["cuartos_disponibles"],
    width=ancho,
    label="Cuartos disponibles"
)

plt.bar(
    [p + ancho / 2 for p in posiciones],
    resumen["cuartos_ocupados"],
    width=ancho,
    label="Cuartos ocupados"
)

plt.xticks(
    list(posiciones),
    resumen["centro"],
    rotation=20,
    ha="right"
)

plt.title("Cuartos disponibles y ocupados por destino")
plt.xlabel("Destino turistico")
plt.ylabel("Cantidad de cuartos")
plt.legend()
plt.tight_layout()

plt.savefig(
    EVIDENCIAS_DIR / "cuartos_por_destino.png",
    dpi=300
)
plt.close()

print("\nARCHIVOS GENERADOS")
print("resumen_ponderado_datatur.csv")
print("ocupacion_anual_datatur.csv")
print("ocupacion_por_destino.png")
print("evolucion_anual_datatur.png")
print("cuartos_por_destino.png")

print("\nANALISIS Y VISUALIZACION FINALIZADOS")
