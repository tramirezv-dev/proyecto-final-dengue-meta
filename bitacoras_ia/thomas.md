# Bitácora de IA de Thomas Ramírez Villa

Proyecto final de Cálculo Diferencial 2026-II: un brote de dengue en el Meta.
Responsabilidad en el equipo: fotos de la predicción y cuaderno, piezas P1 y P2.

## Entrada 1. Jueves 19 de noviembre de 2026

Herramienta: Claude (modelo Claude Opus 5.5), en la aplicación de Claude, con acceso a la carpeta del proyecto en mi computador.

Qué le pedí: le pasé un prompt largo con los acuerdos del equipo (mensajes de Sebastián y Nicol) y le pedí que leyera el enunciado del profesor, revisara la carpeta, organizara las fotos de la predicción, escribiera P1 y P2 en `proyecto.ipynb` y empezara esta bitácora.

Resumen de la respuesta:
- Leyó `Enunciado_Proyecto_Final.pdf`. En la carpeta `PROYECTO FINAL` solo estaba ese PDF: no encontró el CSV de Nicol, ni las fotos `prediccion_frente.jpg` y `prediccion_respaldo.jpg`, ni un repositorio Git del proyecto.
- Creó las carpetas `datos/`, `predicciones/` y `bitacoras_ia/`, sin inventar datos ni imágenes.
- Escribió un borrador de P1: variables t, r(t), C(t), C'(t) y C''(t) con unidades, la relación r(t) = C(t) - C(t-1), los dominios (enteros 1 a 44 para los datos, intervalo [0, 44] para el modelo) y una tabla de valores ilegales.
- Escribió el código de P2: carga el CSV con ruta relativa, revisa columnas, vacíos, valores no numéricos, enteros, negativos, semanas fuera de 1 a 53, duplicadas, orden, total contra 20.190 y semanas faltantes, y calcula el acumulado.
- Propuso una pregunta afinada como borrador para que el equipo la decida.

Qué acepté: pendiente. Lo escribo después de leer el cuaderno completo.

Qué corregí o rechacé: pendiente. Lo escribo después de leer el cuaderno completo.

Cómo se verificó:
- La IA ejecutó el cuaderno sin el CSV y confirmó que se detiene con un mensaje claro.
- La IA lo ejecutó con datos de prueba inventados solo para probar el código (no se guardaron en el proyecto): uno limpio y otro con errores a propósito (semana repetida, texto, registro negativo, semana 0, valor vacío, decimal). Las revisiones detectaron cada error.
- Ese mismo día Nicol mandó el CSV (llegó como `sivigila_dengue_meta_2026_semanal_1.csv`). La IA lo copió a `datos/sivigila_dengue_meta_2026_semanal.csv` sin cambiarlo y corrió el cuaderno completo con los datos reales. Pasaron las 11 revisiones: 46 semanas, sin duplicadas ni faltantes, y la suma de 1 a 46 da 20.190, igual al tablero. El total de 1 a 44 es 19.980, y las semanas 45 y 46 (210 registros) quedan excluidas del análisis.
- Falta que yo lo corra en Colab y compare tres o cuatro filas de la tabla con la captura del gráfico.

Parte del proyecto que se benefició: P1 y P2 del cuaderno.

Nota para la sustentación: según el protocolo, la IA no decide por el equipo. La pregunta afinada, el periodo 1 a 44 y la regla de excluir sin borrar las semanas 45 y 46 deben quedar como decisiones del equipo en `bitacora_decisiones.md`, con sus razones.

## Entrada 2. Jueves 26 y viernes 27 de noviembre de 2026 (H2)

Herramienta: Claude (modelo Claude Opus 5.5) en Claude Code, con acceso a la carpeta del proyecto, a WhatsApp Web en mi Chrome y a mi cuenta de GitHub.

Qué le pedí: que leyera lo que el equipo escribió en el grupo de WhatsApp el 26 de noviembre (plan del H2, archivos de Sebastián, Nicol y Sofía) e hiciera las tareas que me tocaban.

Resumen de la respuesta:
- Leyó el chat y el `Plan_H2_dengue_2025.pdf`. Mis tareas: actualizar P1 y P2 a 2025, ajustar la familia 1 (logística), hacer la gráfica con los dos modelos y la tabla de errores, y subir todo al repositorio.
- Organizó la carpeta con la estructura del enunciado: los datos de Nicol y de Sofía en `datos/`, lo de 2026 en `datos/2026_version_inicial/`, el ajuste de Sofía en `modelo/`, y los archivos de Sebastián (README, bitácora de decisiones y `sebastian.md`) en su lugar.
- Reescribió P1 para 2025: t de 1 a 53, semana de inicio de síntomas, dominios y tabla de valores ilegales sin las semanas excluidas. Corrigió la aclaración sobre "registros" (55 % confirmados y 45 % probables, no 97 % probables).
- Reescribió P2: carga el congelado de 2025 y lo compara con los microdatos y con el conteo semanal de Nicol. Agregó las gráficas de r(t) y C(t).
- En P3 puso el argumento de Sebastián, el ajuste logístico, la celda de la Gompertz de Sofía y la comparación (gráfica de C y de C' de los dos modelos, y tabla con RMSE, R², semana de C' máxima y error en la semana 53).
- Dejó la elección del modelo como celda pendiente para el equipo, con los puntos de la discusión, porque la IA no decide por el equipo.
- Agregó la decisión 13 en `bitacora_decisiones.md`: la razón corregida para seguir diciendo "registros notificados".

Resultados de la logística: K = 9.461 ± 95 registros, r = 0,1289 ± 0,0041 por semana, t0 = 20,22 ± 0,29 semanas, RMSE = 253,7 registros y R² = 0,9932. Inflexión en la semana 20,2, con C'(t0) ≈ 305 registros por semana.

Qué acepté: pendiente. Lo escribo después de revisar el cuaderno.

Qué corregí o rechacé: pendiente. Lo escribo después de revisar el cuaderno.

Cómo se verificó:
- `python datos/limpieza.py` vuelve a producir el mismo congelado de Sofía (53 semanas, C(53) = 9.992).
- El cuaderno se ejecutó completo de arriba a abajo sin errores y pasaron las 15 revisiones de P2.
- El RMSE y el R² de la logística coinciden con la referencia que calculó Sofía por su cuenta (253,7 y 0,9932).
- Falta que yo lo corra en Colab y revise a mano la derivada de la logística.

Parte del proyecto que se benefició: P1, P2 y P3 del cuaderno, organización del repositorio.
