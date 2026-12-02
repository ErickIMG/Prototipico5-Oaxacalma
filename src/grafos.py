
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

from itertools import combinations
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
REPORTES_DIR = BASE_DIR / "reportes"
REPORTES_DIR.mkdir(parents=True, exist_ok=True)

datos = {
    "Destino": [
        "Oaxaca de Juárez",
        "Bahías de Huatulco",
        "Puerto Escondido",
        "Capulálpam de Méndez",
        "Región Mixteca",
        "San Pablo Villa de Mitla"
    ],
    "Experiencias": [
        ["Cultura", "Gastronomía", "Historia", "Artesanías"],
        ["Playa", "Naturaleza", "Ecoturismo"],
        ["Playa", "Surf", "Gastronomía", "Naturaleza"],
        ["Naturaleza", "Ecoturismo", "Cultura", "Tradiciones"],
        ["Cultura", "Historia", "Artesanías", "Tradiciones"],
        ["Cultura", "Historia", "Artesanías", "Gastronomía"]
    ]
}

df = pd.DataFrame(datos)

print("\nBase de datos turística")
print(df.to_string(index=False))

red = nx.Graph()
destinos = df["Destino"].tolist()
red.add_nodes_from(destinos)

for destino_a, destino_b in combinations(destinos, 2):
    experiencias_a = set(
        df.loc[df["Destino"] == destino_a, "Experiencias"].iloc[0]
    )

    experiencias_b = set(
        df.loc[df["Destino"] == destino_b, "Experiencias"].iloc[0]
    )

    compartidas = experiencias_a & experiencias_b
    union = experiencias_a | experiencias_b

    if compartidas:
        similitud = len(compartidas) / len(union)

        red.add_edge(
            destino_a,
            destino_b,
            peso=len(compartidas),
            similitud=similitud,
            experiencias=", ".join(sorted(compartidas))
        )

print("\nRelaciones entre destinos")

relaciones = []

for origen, destino, atributos in red.edges(data=True):
    print(
        f"{origen} - {destino} | "
        f"Experiencias: {atributos['experiencias']} | "
        f"Similitud: {atributos['similitud']:.2f}"
    )

    relaciones.append({
        "Destino de origen": origen,
        "Destino relacionado": destino,
        "Experiencias compartidas": atributos["experiencias"],
        "Cantidad de experiencias": atributos["peso"],
        "Similitud": atributos["similitud"]
    })

centralidad = nx.degree_centrality(red)

resultados = pd.DataFrame({
    "Destino": destinos,
    "Conexiones": [red.degree(d) for d in destinos],
    "Centralidad": [centralidad[d] for d in destinos],
    "Centralidad ponderada": [
        red.degree(d, weight="peso") for d in destinos
    ]
})

resultados = resultados.sort_values(
    by="Centralidad",
    ascending=False
)

print("\nCentralidad de los destinos")
print(resultados.to_string(index=False))

comunidades = nx.community.louvain_communities(
    red,
    weight="peso",
    seed=42
)

print("\nComunidades encontradas")

for i, comunidad in enumerate(comunidades, start=1):
    print(f"Comunidad {i}: {', '.join(sorted(comunidad))}")

recomendaciones = []

print("\nDestinos alternativos")

for destino in destinos:
    vecinos = sorted(
        red[destino].items(),
        key=lambda x: x[1]["similitud"],
        reverse=True
    )

    print(f"\nAlternativas para {destino}:")

    for alternativa, atributos in vecinos[:3]:
        print(
            f"- {alternativa}: "
            f"{atributos['similitud']:.2f} de similitud"
        )

        recomendaciones.append({
            "Destino de origen": destino,
            "Destino alternativo": alternativa,
            "Similitud": atributos["similitud"],
            "Experiencias compartidas": atributos["experiencias"]
        })

plt.figure(figsize=(12, 8))

pos = nx.spring_layout(red, seed=42, weight="peso")

nx.draw_networkx(
    red,
    pos,
    node_color="lightgreen",
    node_size=2200,
    font_size=8,
    edge_color="gray",
    width=2
)

nx.draw_networkx_edge_labels(
    red,
    pos,
    edge_labels=nx.get_edge_attributes(red, "peso"),
    font_size=8
)

plt.title("Relaciones entre destinos turísticos de Oaxaca")
plt.axis("off")
plt.tight_layout()

plt.savefig(
    REPORTES_DIR / "grafo_oaxacalma.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

plt.figure(figsize=(11, 6))

plt.bar(
    resultados["Destino"],
    resultados["Centralidad"]
)

plt.title("Centralidad de los destinos turísticos")
plt.xlabel("Destinos")
plt.ylabel("Centralidad")
plt.xticks(rotation=35, ha="right")
plt.tight_layout()

plt.savefig(
    REPORTES_DIR / "centralidad_oaxacalma.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

pd.DataFrame(relaciones).to_csv(
    REPORTES_DIR / "relaciones_destinos.csv",
    index=False,
    encoding="utf-8-sig"
)

resultados.to_csv(
    REPORTES_DIR / "resultados_centralidad.csv",
    index=False,
    encoding="utf-8-sig"
)

pd.DataFrame(recomendaciones).to_csv(
    REPORTES_DIR / "recomendaciones_destinos.csv",
    index=False,
    encoding="utf-8-sig"
)

pd.DataFrame([
    {"Comunidad": i, "Destino": destino}
    for i, comunidad in enumerate(comunidades, start=1)
    for destino in sorted(comunidad)
]).to_csv(
    REPORTES_DIR / "comunidades_destinos.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nAnálisis de Minería de Datos finalizado.")
print("Destinos analizados:", len(destinos))
print("Relaciones encontradas:", red.number_of_edges())
print("Comunidades identificadas:", len(comunidades))
print("Archivos guardados en:", REPORTES_DIR)
