# OAXACALMA: Turismo Inteligente y Sustentable en Oaxaca

##  ¿Qué es este Proyecto (PP)?
Este repositorio contiene el proyecto integrador del **Problema Prototípico (PP) de 5° Semestre** de la Licenciatura en Ciencias de Datos para Negocios (URC). 

El objetivo principal es resolver la hiperconcentración turística en Oaxaca (donde más del 80% del turismo se concentra en solo tres destinos). Para ello, desarrollamos **OAXACALMA**, un Sistema de Soporte a la Decisión (DSS) que no solo promociona el estado, sino que utiliza datos para redistribuir los flujos turísticos hacia comunidades emergentes y condicionar la inversión publicitaria a los límites de capacidad de cada región.

##  Materias y Técnicas Aplicadas
El proyecto integra de forma práctica las 6 Unidades Curriculares de Aprendizaje (UCAs) del semestre, resolviendo el problema desde distintas aristas:

*   **Almacenamiento de Grandes Volúmenes:** Gestión de datos históricos de DataTur mediante formatos columnar comprimido (Parquet) y consultas analíticas con DuckDB y SQLite.
*   **Minería de Datos:** Descubrimiento de patrones de viaje usando el algoritmo Apriori (reglas de asociación) y análisis de redes de afinidad con NetworkX.
*   **Machine Learning:** Implementación de Árboles de Decisión. Un clasificador con 90.4% de exactitud para alertar sobre la saturación turística, y un modelo de regresión (R² = 0.899) para proyectar la demanda futura.
*   **Modelos Estocásticos:** Simulaciones de Monte Carlo (20,000 iteraciones) y modelos de teoría de colas para evaluar riesgos y la capacidad de carga en destinos.
*   **Investigación de Operaciones:** Optimización matemática (programación lineal y entera) para asignar un presupuesto de $600,000 MXN, garantizando que el 40% se destine directamente a las comunidades.
*   **Mercadotecnia Digital:** Diseño de una campaña enfocada en el "viajero consciente", ejecutada estratégicamente solo en aquellas zonas y temporadas que no están saturadas.

##  Organización del Repositorio
Para facilitar la navegación y auditoría:
*   `documentos/`: Contiene el informe final oficial, avances y la presentación del coloquio.
*   `datos/`: Alberga el ciclo de vida del dato (desde fuentes oficiales crudas hasta matrices procesadas y bases SQLite).
*   `src/`: Código fuente modularizado (almacenamiento, minería, modelos, optimización y visualización).
*   `resultados/` y `figuras/`: Salidas de los modelos, métricas y gráficos generados para el informe.
