# Nota para FUENTES.md — archivo crudo de Nicol

**Archivo:** `datos/sivigila_dengue_meta_2026_semanal.csv` (columnas: `semana`, `registros`)

- **Fuente:** Instituto Nacional de Salud (INS), Portal Sivigila 4.0 — tablero Power BI
  "Notificaciones por eventos acumulados - Datos básicos — Departamento y municipio de notificación".
  https://portalsivigila.ins.gov.co/
- **Filtros aplicados:** Año = 2026 · Nombre del evento = DENGUE (sin dengue grave ni mortalidad) · Departamento = Meta. Los demás filtros quedaron en "Todas".
- **Gráfico usado:** "No. de Registros por Semana".
- **Fecha de actualización del tablero:** miércoles 18 de noviembre de 2026.
- **Fecha de consulta:** 19 de noviembre de 2026.
- **Cómo se obtuvo:** el tablero público no permite exportar. Los valores se leyeron de los datos internos del gráfico (las coordenadas de cada punto semanal), calibrados con las etiquetas visibles del propio gráfico. La extracción la hizo una IA (Claude) y está registrada en la bitácora de IA de Nicol.
- **Verificación:**
  1. Los 46 valores salen como números enteros exactos.
  2. La suma de las 46 semanas es 20.190, igual al total "No. Registros notificados" del tablero con esos filtros.
  3. Todos los valores coinciden con las etiquetas visibles (por ejemplo: semana 1 = 223, semana 19 = 705, semana 23 = 703, semana 44 = 335).
  4. Revisión manual: Nicol Vélez pasó el mouse sobre las barras del tablero con los mismos filtros el 19 de noviembre de 2026. Las 3 semanas que quedan registradas son:
     - Semana 9: el tablero muestra 480 y el CSV dice 480 → coincide ✅
     - Semana 12: el tablero muestra 420 y el CSV dice 420 → coincide ✅
     - Semana 21: el tablero muestra 696 y el CSV dice 696 → coincide ✅
- **Evidencia (capturas en `datos/`):**
  - `captura_1_tablero_filtros_total.jpg`: filtros 2026 · DENGUE · Meta, total 20.190 y fecha de actualización.
  - `captura_2_grafico_registros_por_semana.jpg`: el gráfico "No. de Registros por Semana" ampliado.
- **¿Qué semana es?** El tablero solo rotula el eje como "Semana" y no aclara si es de notificación o de inicio de síntomas. Todo el tablero está organizado por notificación: el título es "Notificaciones por eventos acumulados" y los datos son por "Departamento y municipio de notificación". Por eso el equipo asume que es la **semana epidemiológica de notificación**. Así, el rezago de las semanas 45–46 se entiende como registros que todavía no se han terminado de reportar e ingresar al sistema, y no como fechas de inicio de síntomas pendientes.
- **Advertencias:**
  - Son datos crudos ("Datos sin depurar"), sujetos a depuración. Aproximadamente el 97 % de los registros están clasificados como "Probables", por eso hablamos de **registros notificados** y no de casos confirmados.
  - Son registros por departamento de **notificación**, no de residencia.
  - Las semanas 45 (199) y 46 (11) están incompletas por rezago en la notificación. **Se dejan en el archivo crudo sin cambios.** Se excluyen en la limpieza (Sofía), donde queda documentado.

---

**Actualización (26 de noviembre de 2026):** con los microdatos depurados del INS de 2024 y 2025 verificamos que la columna SEMANA de Sivigila es la **semana de inicio de síntomas** y no la de notificación: en el 100 % de los registros del Meta coincide con la fecha de inicio de síntomas (INI_SIN), y con la fecha de notificación solo en cerca de la mitad. El tablero no lo dice, pero lo más probable es que use esa misma variable. Por eso la suposición de "semana de notificación" que hicimos arriba queda **corregida**. Esta carpeta se conserva como registro de la primera versión: el proyecto pasó a usar 2025 (ver `datos/nota_fuentes_2025.md`).
