# Fuentes y limpieza de los datos

## Archivos en esta carpeta

| Archivo | Qué es |
|---|---|
| `sivigila_dengue_meta_2026_semanal.csv` | Archivo **crudo**: registros de dengue por semana, semanas 1 a 46 de 2026 (columnas `semana`, `registros`). No se edita. |
| `dengue_meta_2026_congelado.csv` | Archivo **congelado** que usa el cuaderno: semanas 1 a 44, con casos por semana y casos acumulados. |
| `limpieza.py` | Script que genera el congelado a partir del crudo (`python datos/limpieza.py`). |
| `capturas/` | Capturas del tablero con los filtros aplicados, como evidencia. |

## Fuente

- **Entidad:** Instituto Nacional de Salud (INS), Portal Sivigila 4.0.
- **Enlace:** https://portalsivigila.ins.gov.co/
- **Tablero:** "Notificaciones por eventos acumulados – Datos básicos – Departamento y municipio de notificación" (Power BI).
- **Gráfico usado:** "No. de Registros por Semana".
- **Filtros:** Año = 2026 · Nombre del evento = DENGUE · Departamento = Meta. Los demás filtros (semana, municipio, administradora, grupo de edad) quedaron en "Todas".
- **Fecha de actualización del tablero:** miércoles 18 de noviembre de 2026.
- **Fecha de consulta:** 19 de noviembre de 2026.
- **Responsable de la descarga:** Nicol.

## Fuentes revisadas y descartadas

| Fuente | Por qué no se usó |
|---|---|
| datos.gov.co | Solo había datos de dengue de Medellín y Bucaramanga hasta 2023; nada del Meta en 2026. |
| Boletín Epidemiológico Semanal (BES) del INS | Da cifras acumuladas por departamento, no la serie semana por semana. |
| Demás bases de la lista del monitor | Es una lista general para todos los equipos; ninguna trae casos de dengue del Meta. |

El Portal Sivigila fue la única fuente con los casos semana por semana del Meta en 2026.

## Qué indicador es

- **Variable:** número de registros de dengue notificados en el Meta en cada semana de 2026.
- **Unidad:** casos (registros notificados) por semana.
- **Evento:** solo "DENGUE". No se incluyen "DENGUE GRAVE" (en Sivigila es un evento aparte) ni "MORTALIDAD POR DENGUE" (cuenta muertes, no casos).
- **Lugar:** departamento de **notificación** (dónde se reportó el caso), no de residencia ni de procedencia.
- **Semana:** se asume que es la **semana epidemiológica** de notificación. El tablero no lo dice explícitamente; lo asumimos porque todo el tablero está organizado por notificación. Con el calendario epidemiológico, la semana 1 de 2026 empieza el domingo 4 de enero y la semana 44 el domingo 1 de noviembre.
- **Clasificación:** son datos crudos ("Datos sin depurar", sujetos a depuración); cerca del 97 % de los registros son casos "Probables", no confirmados.

## Cómo se obtuvieron

El tablero público no permite exportar los datos. Los valores se leyeron de los datos internos del gráfico semanal, calibrados con las etiquetas visibles del mismo gráfico. La extracción se hizo con ayuda de una IA (Claude) y está registrada en la bitácora de IA de Nicol (`bitacoras_ia/nicol.md`).

### Verificación

1. Los 46 valores son números enteros.
2. La suma de las 46 semanas es **20.190**, igual al total "No. Registros notificados" del tablero con los mismos filtros.
3. Los valores coinciden con todas las etiquetas visibles del gráfico (por ejemplo: semana 1 = 223, semana 19 = 705, semana 23 = 703, semana 44 = 335).
4. Se revisaron a mano en el tablero, pasando el mouse sobre las barras, las semanas 9, 12 y 21, y coinciden.

## Limpieza

| Paso | Qué hicimos | Por qué |
|---|---|---|
| 1 | Controles sobre el crudo: semanas sin repetir, sin huecos (1 a 46 seguidas), sin valores negativos y suma = 20.190. | Para detectar errores de extracción antes de usar los datos. No se encontraron valores ilegales. |
| 2 | Se descartaron las semanas **45 (199 registros)** y **46 (11 registros)**. | Están incompletas por el rezago en la notificación: los casos de esas semanas se siguen reportando después. Se dejan las semanas 1 a 44. |
| 3 | Se renombró `registros` a `casos_semana`. | Para que el nombre diga qué mide. |
| 4 | Se construyó `casos_acumulados` como la suma de los casos desde la semana 1 hasta cada semana. | El acumulado C(t) es la función que modelamos; los casos de cada semana son su tasa de cambio aproximada. |

Resultado: 44 semanas, **19.980** casos acumulados al cierre de la semana 44.

## Advertencias

- Las cifras pueden cambiar cuando el INS depure los datos o cuando lleguen notificaciones tardías, también en semanas anteriores a la 44. Por eso guardamos la fecha de actualización del tablero.
- Al ser por departamento de notificación, pueden incluir casos de personas que se infectaron en otro departamento y fueron atendidas en el Meta.
