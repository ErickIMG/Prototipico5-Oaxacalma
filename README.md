# OAXACALMA: Turismo Inteligente y Sustentable en Oaxaca

##  ¿Qué es este Proyecto (PP)?
Este repositorio contiene el proyecto integrador del **Problema Prototípico (PP) de 5° Semestre** de la Licenciatura en Ciencias de Datos para Negocios (URC). 

El objetivo principal es resolver la hiperconcentración turística en Oaxaca (donde más del 80% del turismo se concentra en solo tres destinos). Para ello, desarrollamos **OAXACALMA**, un Sistema de Soporte a la Decisión (DSS) que no solo promociona el estado, sino que utiliza datos para redistribuir los flujos turísticos hacia comunidades emergentes y condicionar la inversión publicitaria a los límites de capacidad de cada región.

##  Materias y Técnicas Aplicadas
El proyecto integra de forma práctica las 6 Unidades Curriculares de Aprendizaje del semestre, aplicando las siguientes técnicas:

*   **Almacenamiento de Grandes Volúmenes:** Arquitectura NIST de cinco capas, almacenamiento columnar en formato Parquet con compresión Snappy, consultas analíticas con DuckDB y modelo relacional indexado en SQLite.
*   **Minería de Datos:** Algoritmo Apriori para reglas de asociación, Cadenas de Markov para transición de destinos y análisis de grafos de centralidad con NetworkX.
*   **Machine Learning:** Regresión Logística como modelo base, Árbol de Decisión para clasificación con poda por costo-complejidad y Árbol de Regresión para proyección de demanda continua.
*   **Modelos Estocásticos:** Simulación Monte Carlo para análisis de riesgo y Teoría de Colas con modelos M/M/s para líneas de espera.
*   **Investigación de Operaciones:** Programación Lineal Continua para asignación presupuestal mensual y Programación Entera Binaria para selección de comunidades bajo restricciones de capacidad.
*   **Mercadotecnia Digital:** Definición de Buyer Persona, diseño de embudo de conversión y estrategia de campaña condicionada por el semáforo analítico.que no están saturadas.

##  Organización del Repositorio
Para facilitar la navegación y auditoría:
*   `documentos/`: Contiene el informe final oficial, avances y la presentación del coloquio.
*   `datos/`: Alberga el ciclo de vida del dato (desde fuentes oficiales crudas hasta matrices procesadas y bases SQLite).
*   `src/`: Código fuente modularizado (almacenamiento, minería, modelos, optimización y visualización).
*   `resultados/` y `figuras/`: Salidas de los modelos, métricas y gráficos generados para el informe.
