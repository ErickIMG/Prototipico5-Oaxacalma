
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
REPORTES_DIR = BASE_DIR / "reportes"
DATOS_DIR = BASE_DIR / "datos" / "procesados"

DATOS_DIR.mkdir(parents=True, exist_ok=True)

archivos = {
    "predicciones": [
        BASE_DIR / "predicciones_oaxacalma.csv",
        REPORTES_DIR / "predicciones_oaxacalma.csv"
    ],
    "importancia": [
        BASE_DIR / "importancia_variables_oaxacalma.csv",
        REPORTES_DIR / "importancia_variables_oaxacalma.csv"
    ],
    "centralidad": [
        REPORTES_DIR / "resultados_centralidad.csv",
        BASE_DIR / "resultados_centralidad.csv"
    ],
    "recomendaciones": [
        REPORTES_DIR / "recomendaciones_destinos.csv",
        BASE_DIR / "recomendaciones_destinos.csv"
    ],
    "comunidades": [
        REPORTES_DIR / "comunidades_destinos.csv",
        BASE_DIR / "comunidades_destinos.csv"
    ]
}

datos_integrados = {}

for nombre, rutas in archivos.items():

    ruta_encontrada = next(
        (ruta for ruta in rutas if ruta.exists()),
        None
    )

    if ruta_encontrada is None:
        print(f"Archivo pendiente: {nombre}")
        continue

    datos = pd.read_csv(
        ruta_encontrada,
        encoding="utf-8-sig"
    )

    datos_integrados[nombre] = datos

    print(f"\nArchivo integrado: {nombre}")
    print("Origen:", ruta_encontrada)
    print("Registros:", len(datos))
    print("Columnas:", list(datos.columns))

    salida = DATOS_DIR / f"{nombre}_integrado.csv"

    datos.to_csv(
        salida,
        index=False,
        encoding="utf-8-sig"
    )

    print("Guardado:", salida.name)

print("\nRESUMEN DE INTEGRACIÓN")
print("Archivos integrados:", len(datos_integrados))
print("Archivos pendientes:", len(archivos) - len(datos_integrados))
print("Ubicación:", DATOS_DIR)
print("Proceso finalizado.")
