# Nota de fuentes — Dengue en el Meta, 2025 (y 2024 para comparar)

Parte de datos: Nicol Vélez. Es la base para que Sofía escriba `FUENTES.md`.

## 1. Archivo original

- **Fuente:** Instituto Nacional de Salud (INS), Portal Sivigila, sección **Microdatos**: "bases de datos depuradas, nominales y sin datos de identificación personal".
- **Link:** https://portalsivigila.ins.gov.co/Paginas/Buscador.aspx
- **Cómo se descarga:** en Microdatos se escoge el evento **Dengue** y el año **2025**, se da clic en **Buscar** y luego en "Dengue - Datos_2025_210". El INS pide llenar un formulario (correo, entidad, nombre y propósito) y después se descarga el archivo.
- **Archivo:** `Datos_2025_210.xlsx`. El evento es Dengue, código 210, sin dengue grave ni mortalidad.
- **Tamaño:** 78.631.203 bytes, unos 79 MB. Windows lo muestra como "74,9 MB" porque cuenta en otra unidad.
- **Contenido:** 120.564 registros de todo el país y 69 columnas.
- **Fecha de descarga:** 25 de noviembre de 2026. La descargó Nicol Vélez.
- **Huella SHA-256 del original** (sirve para comprobar que es el mismo archivo):
  `c9a75f551d47c357f78916f9897505df52549f09a8449bd74eb6e4e09db64e56`
- **No se sube a GitHub** porque pesa casi 79 MB y el límite práctico es de 100 MB por archivo. Para 2024 es imposible, porque pesa 201 MB. Quien lo necesite lo descarga con el link de arriba.

## 2. Filtro aplicado

- Se dejaron solo las filas con **`Departamento_Notificacion = META`**. Todas tienen `COD_DPTO_N = 50`, el código DANE del Meta.
- Se usa el departamento de **notificación**, igual que en el tablero de 2026 y en la gráfica de comparación.
- **Resultado:** 9.992 registros del Meta en 2025. Están en `sivigila_microdatos_dengue_2025_meta.csv`, con las 69 columnas originales.
- **Detalle técnico:** en el Excel del INS cada celda viene escrita como `="valor"`. Al filtrar se quitaron el `="` y las comillas del final, y no se cambió ningún valor.
- **Para comparar**, con 2024 se hizo lo mismo: `Datos_2024_210.xlsx`, 200.825.056 bytes (unos 201 MB), 309.627 registros del país y **7.866 del Meta**. Su huella SHA-256 es `b84f9c798d40ec7d0ca3d7e8bbbf6c1a992c21e76b2a043a6dab3f5b75c163da`.

## 3. La semana

- La columna **SEMANA** es la **semana epidemiológica de inicio de síntomas**. Lo comprobamos con las fechas: en el 100 % de los registros del Meta (2024 y 2025) coincide con la semana de `INI_SIN`, la fecha de inicio de síntomas. Con la fecha de notificación (`FEC_NOT`) solo coincide en cerca de la mitad.
- El año epidemiológico 2025 tiene **53 semanas**.

## 4. Conteo semanal

- `dengue_meta_2025_semanal.csv` tiene dos columnas, `semana` y `registros`, para las semanas 1 a 53. La suma da **9.992**.
- `dengue_meta_2024_semanal.csv` es lo mismo para 2024 (semanas 1 a 52), con una suma de **7.866**.
- Sofía revisó que coinciden con sus acumulados: C(53) = 9.992 y C(13) = 2.716.

## 5. Advertencias

- Son **registros notificados** de dengue. Según el estado final del caso (columna `nom_est_f_caso`), en el Meta 2025 hay **4.465 probables (44,7 %)**, 3.331 confirmados por laboratorio y 2.196 confirmados por nexo epidemiológico. En total, **5.527 confirmados (55,3 %)**. En 2024 fueron 4.566 probables y 3.300 confirmados. Esto es distinto de 2026, donde el tablero crudo mostraba un 97 % de "probables".
- El dato nacional no sirve para el Meta: en Colombia los registros bajaron de 309.627 (2024) a 120.564 (2025), pero en el Meta subieron de 7.866 a 9.992.
- 2025 (depurado) no se compara directamente con 2026, que son datos crudos del tablero. Lo de 2026 queda en `datos/2026_version_inicial/` como registro.

## 6. Archivos de esta carpeta (parte de Nicol)

| Archivo | Qué es |
|---|---|
| `sivigila_microdatos_dengue_2025_meta.csv` | Registros del Meta 2025, con todas las columnas (filtrado del original) |
| `sivigila_microdatos_dengue_2024_meta.csv` | Registros del Meta 2024, con todas las columnas (filtrado del original) |
| `dengue_meta_2025_semanal.csv` | Registros por semana, 2025 |
| `dengue_meta_2024_semanal.csv` | Registros por semana, 2024 |
| `comparacion_dengue_meta_2024_2025.png` | Gráfica de comparación entre 2024 y 2025 |
| `2026_version_inicial/` | CSV, capturas y nota de la primera versión con 2026 |

*El filtrado y el conteo se hicieron con ayuda de IA (Claude) a partir de los archivos que descargó Nicol. Queda registrado en `bitacoras_ia/nicol.md`.*
