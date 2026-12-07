# Bitácora de IA de Sofía Hoyos Tabares

Proyecto final de Cálculo Diferencial 2026-II: un brote de dengue en el Meta.
Responsabilidad en el equipo: hice mi parte, comprendí lo que hacía el resto del equipo y seguí las indicaciones de mis compañeros.

## Entrada 1. Jueves 19 de noviembre de 2026 (CSV y `FUENTES.md`)

**Herramienta:** Claude (modelo Claude Opus 5.5 o Claude Sonnet 5.5), en el chat de Claude.

**Qué le pedí:** que me ayudara a armar el CSV y a redactar `FUENTES.md`.

**Resumen de la respuesta:** me dio código, explicaciones y otras ayudas.

**Qué acepté:** acepté todo como me lo mandó Claude. Antes de aceptarlo revisé cada parte por mi cuenta, y cuando no entendía algo le pedía una explicación.

**Qué corregí o rechacé:**
- Cambié cosas para dejarlas con mis palabras y entenderlas a mi manera.
- Cuando dudé, le pregunté a Claude para aclarar mis dudas y quedar segura de todo.
- Seguí el plan de Sebastián con lo que le correspondía a cada uno, igual que en el H2.

**Cómo se verificó:**
- Comparé el CSV con las dos capturas del tablero de Nicol: las etiquetas visibles del gráfico coinciden.
- Comparé el total: la suma de las 46 semanas da 20.190, igual al total del tablero.
- Comparé `FUENTES.md` con la nota de Nicol (`nota_para_FUENTES.md`), que es la fuente de los datos.
- Corrí los códigos y le pedí a Claude que me explicara las partes que no comprendía.

**Parte del proyecto que se benefició:** el CSV y `FUENTES.md`.

## Entrada 2. Jueves 26 de noviembre de 2026 (H2)

**Herramienta:** Claude (modelo Claude Opus 5.5 o Claude Sonnet 5.5), en el chat de Claude.

**Contexto:** para el H2 cambiamos el año de estudio de 2026 a 2025, porque el monitor recomendó un año cerrado. Con los microdatos del INS, filtrados por el Meta, armamos el archivo congelado de 2025: los registros por semana y los acumulados de las semanas 1 a 53, con un total de 9.992 registros.

**Qué le pedí:** que hiciera mi parte del H2: pasar los archivos de 2026 a su propia carpeta, armar el congelado de 2025, reescribir `FUENTES.md` y ajustar la familia 2 (la Gompertz).

**Resumen de la respuesta:**
- Pasó los archivos de 2026 a su carpeta para conservarlos como registro.
- Armó el congelado de 2025 y guardó el script que lo genera.
- Reescribió `FUENTES.md` con la fuente, el filtro, la semana de inicio de síntomas y la limpieza.
- Ajustó la Gompertz sobre el congelado de 2025: K ≈ 10.124 registros, RMSE ≈ 146 y R² ≈ 0,998. La corrió Claude en su entorno y me dejó la celda en `modelo/celda_familia2_gompertz.py`, con sus gráficas, para pegarla en Colab.

**Qué acepté:** acepté lo que me mandó Claude después de revisarlo por mi cuenta.

**Qué corregí o rechacé:**
- Cambié algunas cosas para comprenderlas con mis palabras.
- Dudé en algunos casos y le pregunté a Claude para aclararlos.
- Revisé cada uno de los archivos que me mandaron y confirmé con mis compañeros que los datos fueran correctos.

**Cómo se verificó:**
- Comparé el archivo congelado con el conteo de Nicol y con los acumulados de Sebastián, y coincidieron.
- Corrí la Gompertz en Colab y la verifiqué con las explicaciones de la IA.
- Revisé todo y corrí cada parte para verificar.
- Le pedí a Claude que me explicara las partes que no comprendía.

**Parte del proyecto que se benefició:** archivo congelado, `FUENTES.md` y ajuste de la Gompertz (P3).

## Entrada 3. Del 3 al 5 de diciembre de 2026 (H3, P4 (i) y P6)

**Herramienta:** Claude (modelo Claude Opus 5.5 o Claude Sonnet 5.5), en el chat de Claude.

**Qué le pedí:**
- Que me explicara de forma sencilla estas partes del cuaderno: (i) Tasas promedio por diferencias (texto y código), el título de P6. Los límites del modelo, y Qué pasa cuando t → ∞ (texto y código).
- Que me ayudara con la redacción de los textos de esas partes.
- Que revisara la ortografía y la coherencia de mis párrafos.

**Resumen de la respuesta:** me explicó de forma sencilla el texto y el código de esas secciones, me ayudó con la redacción y me hizo sugerencias de ortografía y coherencia.

**Qué acepté:** las sugerencias de ortografía y de coherencia entre párrafos.

**Qué corregí o rechacé:** los textos los redacté yo con mis propias palabras. La IA me ayudó a explicarlos y a revisarlos, no a escribirlos por mí.

**Cómo se verificó:**
- Corrí los códigos.
- Le pedí a Claude que me explicara las partes del código que no comprendía.
- Falta por comprobar: que el cuaderno corra completo en Colab. Las celdas de SymPy no las pude probar aquí.

**Parte del proyecto que se benefició:** P4 (i) y P6 del cuaderno.

**Para la sustentación tengo que poder explicar:** el proyecto sin ayuda de la IA.
