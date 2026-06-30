# AgriLabor Insights: Pipeline de Auditoría de Nómina y Optimización de Costos

## 📊 Descripción del Proyecto

Este proyecto simula un pipeline de datos de extremo a extremo para una plataforma SaaS de gestión agrícola en EE. UU. El objetivo principal es auditar registros laborales para mitigar riesgos de multas gubernamentales (bajo la ley FLSA y regulaciones estatales de California/Texas) y optimizar los costos financieros derivados del sobretiempo errático.

## 🛠️ Stack Tecnológico

* **Generación de Datos:** Python (Pandas, NumPy)
* **Almacenamiento y Modelado:** PostgreSQL (Diseño de base de datos relacional con tablas de hechos y dimensiones)
* **Extracción de Insights:** SQL Avanzado (Consultas con CTEs, Funciones de ventana y Lógica condicional)
* **Visualización (Próximamente):** Power BI / Tableau

## 📈 Lógica de Negocio Auditada

1. **Control de Compliance:** Identificación de empleados con subutilización contractual o sobreutilización con riesgo crítico de penalización legal.
2. **Cálculo de Overtime (1.5x):** Transición de auditoría diaria a escala semanal acumulada para medir el impacto financiero real en el presupuesto laboral.
3. **Validación de Piece-Rate:** Detección de anomalías en registros manuales de recolección por pieza.
