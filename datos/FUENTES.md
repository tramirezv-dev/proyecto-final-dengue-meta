# Fuentes y limpieza de los datos (2025)

## Archivos en esta carpeta

| Archivo | Qué es |
|---|---|
| `sivigila_microdatos_dengue_2025_meta.csv` | Microdatos del INS filtrados por el Meta: 9.992 registros de dengue 2025 con las 69 columnas originales. **Es el dato crudo del proyecto.** No se edita. |
| `dengue_meta_2025_semanal.csv` | Conteo de registros por semana (semanas 1 a 53), hecho por Nicol. |
| `dengue_meta_2025_congelado.csv` | **Archivo congelado que usa el cuaderno**: `semana`, `casos_semana` y `casos_acumulados` para las semanas 1 a 53. |
| `limpieza.py` | Script que genera el congelado a partir de los microdatos y hace todos los controles (`python datos/limpieza.py`). |
| `sivigila_microdatos_dengue_2024_meta.csv`, `dengue_meta_2024_semanal.csv` | Lo mismo para 2024. Solo se usaron para comparar y escoger el año (decisión 8). |
| `comparacion_dengue_meta_2024_2025.png` | Gráfica de comparación entre 2024 y 2025. |
| `nota_fuentes_2025.md` | Nota de Nicol con el detalle de la descarga. |
| `2026_version_inicial/` | Primera versión del proyecto con datos crudos de 2026 (tablero Power BI). Se conserva como registro. |

## Fuente

- **Entidad:** Instituto Nacional de Salud (INS), Portal Sivigila, sección **Microdatos** (bases depuradas, nominales y sin datos de identificación personal).
- **Enlace:** https://portalsivigila.ins.gov.co/Paginas/Buscador.aspx
- **Cómo se descarga:** en Microdatos se escoge el evento **Dengue** y el año **2025**, clic en **Buscar** y luego en "Dengue - Datos_2025_210". El INS pide un formulario (correo, entidad, nombre y propósito) antes de la descarga.
- **Archivo original:** `Datos_2025_210.xlsx` — evento Dengue, código 210 (sin dengue grave ni mortalidad). 120.564 registros de todo el país, 69 columnas.
- **Tamaño:** 78.631.203 bytes (unos 79 MB).
- **Huella SHA-256 del original:** `c9a75f551d47c357f78916f9897505df52549f09a8449bd74eb6e4e09db64e56`
- **Fecha de descarga:** 25 de noviembre de 2026. **Responsable:** Nicol Vélez.

## Qué indicador es

- **Variable independiente:** t, semana epidemiológica de **inicio de síntomas** de 2025 (semanas). Dominio: t = 1, 2, …, 53. El año epidemiológico 2025 tiene **53 semanas**, no 52.
- **Casos por semana:** número de registros de dengue notificados en el Meta cuya fecha de inicio de síntomas cae en la semana t (casos/semana).
- **Casos acumulados C(t):** registros desde la semana 1 hasta la semana t (casos). Es la función que modelamos.
- **Evento:** solo "DENGUE" (código 210). Dengue grave y mortalidad por dengue son eventos aparte en el Sivigila.
- **Lugar:** departamento de **notificación** = Meta (dónde se reportó el caso), igual que en la versión de 2026.
- **Tipo de semana verificado:** la columna `SEMANA` coincide en el 100 % de los registros del Meta con la semana de `INI_SIN` (fecha de inicio de síntomas); con la fecha de notificación (`FEC_NOT`) solo coincide en cerca de la mitad. Esto corrige el supuesto de la versión 2026 (decisiones 7 y 10).
- **Clasificación final de los casos (2025):** 4.465 probables (44,7 %), 3.331 confirmados por laboratorio y 2.196 confirmados por nexo epidemiológico (5.527 confirmados, 55,3 %). Usamos todos los registros notificados, no solo los confirmados.

## Limpieza

| Paso | Qué hicimos | Por qué |
|---|---|---|
| 1 | **Filtro del Meta:** del archivo nacional se dejaron solo las filas con `Departamento_Notificacion = META` (todas con `COD_DPTO_N = 50`, código DANE del Meta). Lo hizo Nicol. | Nuestro territorio es el Meta. Además, el original pesa 79 MB y GitHub no acepta archivos de más de 100 MB (el de 2024 pesa 201 MB); filtrado queda en unos 4,5 MB sin perder información para el estudio (decisión 11). |
| 2 | **Formato de celdas:** en el Excel del INS cada celda viene como `="valor"`. Se quitaron el `="` y la comilla final, sin cambiar ningún valor. | Para poder leer el archivo como CSV. |
| 3 | **Controles** (en `limpieza.py`): 9.992 registros, ninguno repetido (`CONSECUTIVE` único), todos del evento 210, del año 2025 y del Meta; todas las semanas entre 1 y 53. | Detectar errores del filtro antes de contar. No se encontró ningún registro fuera de lugar. |
| 4 | **Conteo por semana** de la columna `SEMANA`, semanas 1 a 53. | Es la tasa de casos por semana. Ninguna semana quedó vacía ni repetida. |
| 5 | **Acumulados:** `casos_acumulados` = suma de `casos_semana` desde la semana 1 hasta t (`cumsum`). | C(t) es la función que modelamos; los casos por semana son su tasa de cambio. |
| 6 | **Comparación cruzada:** el conteo coincide semana por semana con el de Nicol (`dengue_meta_2025_semanal.csv`) y con los acumulados que armó Sebas en Colab. | Que tres caminos distintos den lo mismo. |

**No se descartó ninguna semana:** 2025 es un año cerrado y depurado, sin el rezago de notificación que obligó a cortar 2026 en la semana 44.

**Valores ilegales:** no hay. Las 53 semanas están, sin huecos ni repetidas; no hay casos negativos y C(t) nunca baja.

**Resultado:** 53 semanas; C(13) = 2.716 y C(53) = **9.992** casos. La semana con más casos es la 21 (362), seguida de la 20 (361); la de menos es la 42 (84).

## Advertencias

- Son **registros notificados**, no infecciones reales: casos leves que no consultan no aparecen, y casi la mitad son "probables".
- Al ser por departamento de **notificación**, pueden incluir personas que se infectaron en otro departamento y fueron atendidas en el Meta.
- El dato nacional no se generaliza: en Colombia los registros bajaron de 309.627 (2024) a 120.564 (2025), pero en el Meta subieron de 7.866 a 9.992.
- 2025 (depurado) no se compara directamente con 2026 (crudo del tablero).
