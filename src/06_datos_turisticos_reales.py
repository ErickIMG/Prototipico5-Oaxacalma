
from pathlib import Path
from datetime import datetime
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

ORIGINALES_DIR = BASE_DIR / "datos" / "originales"
PROCESADOS_DIR = BASE_DIR / "datos" / "procesados"
REPORTES_DIR = BASE_DIR / "reportes"

PROCESADOS_DIR.mkdir(parents=True, exist_ok=True)
REPORTES_DIR.mkdir(parents=True, exist_ok=True)

archivos = list(ORIGINALES_DIR.glob("*.csv"))

if not archivos:
    print("No se encontro ningun archivo CSV.")
    raise SystemExit

if len(archivos) > 1:
    print("Se encontraron varios archivos CSV:")
    for archivo in archivos:
        print("-", archivo.name)
    raise SystemExit

archivo = archivos[0]

df = None

for encoding in ["utf-8-sig", "latin1"]:
    try:
        df = pd.read_csv(
            archivo,
            encoding=encoding,
            sep=None,
            engine="python"
        )
        break
    except Exception:
        continue

if df is None:
    raise ValueError("No fue posible leer el archivo.")

df.columns = df.columns.astype(str).str.strip()

print("\nARCHIVO:", archivo.name)
print("REGISTROS:", len(df))
print("COLUMNAS:", len(df.columns))

print("\nDESTINOS REGISTRADOS")

if "centro" not in df.columns:
    print("No se encontro la columna centro.")
    raise SystemExit

destinos = sorted(
    df["centro"].dropna().astype(str).unique()
)

for destino in destinos:
    print("-", destino)

palabras_oaxaca = [
    "OAXACA",
    "HUATULCO",
    "PUERTO ESCONDIDO"
]

destinos_oaxaca = [
    destino for destino in destinos
    if any(palabra in destino.upper()
           for palabra in palabras_oaxaca)
]

print("\nDESTINOS RELACIONADOS CON OAXACA")

for destino in destinos_oaxaca:
    print("-", destino)

df_oaxaca = df[
    df["centro"].astype(str).isin(destinos_oaxaca)
].copy()

if df_oaxaca.empty:
    print("\nNo se encontraron registros para Oaxaca.")
    print("Se debe revisar la cobertura de la fuente.")
    raise SystemExit

duplicados = int(df_oaxaca.duplicated().sum())
faltantes = int(df_oaxaca.isnull().sum().sum())

df_oaxaca["fuente_datos"] = "SECTUR - DataTur"
df_oaxaca["archivo_origen"] = archivo.name
df_oaxaca["fecha_procesamiento"] = datetime.now().strftime(
    "%Y-%m-%d %H:%M:%S"
)

salida = PROCESADOS_DIR / "datatur_oaxaca_validado.csv"

df_oaxaca.to_csv(
    salida,
    index=False,
    encoding="utf-8-sig"
)

reporte = pd.DataFrame({
    "indicador": [
        "Archivo original",
        "Fuente",
        "Registros originales",
        "Destinos identificados",
        "Destinos relacionados con Oaxaca",
        "Registros procesados",
        "Valores faltantes",
        "Duplicados",
        "Fecha de procesamiento"
    ],
    "resultado": [
        archivo.name,
        "SECTUR - DataTur",
        len(df),
        len(destinos),
        len(destinos_oaxaca),
        len(df_oaxaca),
        faltantes,
        duplicados,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ]
})

reporte.to_csv(
    REPORTES_DIR / "control_datatur_oaxaca.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nRESUMEN")
print("Registros procesados:", len(df_oaxaca))
print("Valores faltantes:", faltantes)
print("Duplicados:", duplicados)
print("\nArchivo generado:", salida)
print("Reporte generado:", REPORTES_DIR / "control_datatur_oaxaca.csv")
print("\nPROCESO FINALIZADO")
