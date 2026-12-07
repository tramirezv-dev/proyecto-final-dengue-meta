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

Qué acepté: la estructura de P1 y P2. En P1 dejé las variables (t en semanas, r(t) los registros nuevos de cada semana y C(t) los registros acumulados), los dominios y las condiciones para detectar datos inválidos. En P2 dejé el código que lee y revisa los datos del INS: semanas faltantes, semanas repetidas y que la suma dé el total.

Qué corregí o rechacé: el equipo cambió los datos de 2026 por los de 2025, porque los de 2026 estaban incompletos y con un año cerrado el análisis es más confiable. La IA había escrito C(t) como "casos"; en la versión final dice "registros".

Cómo se verificó:
- La IA ejecutó el cuaderno sin el CSV y confirmó que se detiene con un mensaje claro.
- La IA lo ejecutó con datos de prueba inventados solo para probar el código (no se guardaron en el proyecto): uno limpio y otro con errores a propósito (semana repetida, texto, registro negativo, semana 0, valor vacío, decimal). Las revisiones detectaron cada error.
- Ese mismo día Nicol mandó el CSV (llegó como `sivigila_dengue_meta_2026_semanal_1.csv`). La IA lo copió a `datos/sivigila_dengue_meta_2026_semanal.csv` sin cambiarlo y corrió el cuaderno completo con los datos reales. Pasaron las 11 revisiones: 46 semanas, sin duplicadas ni faltantes, y la suma de 1 a 46 da 20.190, igual al tablero. El total de 1 a 44 es 19.980, y las semanas 45 y 46 (210 registros) quedan excluidas del análisis.
- La comparación de filas con la captura del tablero de 2026 ya no aplica: la versión final usa 2025.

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

Qué acepté: el ajuste logístico y sus parámetros: K = 9.461 registros (el techo del modelo), r = 0,129 por semana (qué tan rápido crece) y t0 = 20,2 semanas (la semana en que la curva crece más rápido). También la comparación con la Gompertz de Sofía.

Qué corregí o rechacé: no cambié nada del ajuste. La IA no escogió el modelo; lo decidió el equipo, según cuál representaba mejor el comportamiento de los datos.

Cómo se verificó:
- `python datos/limpieza.py` vuelve a producir el mismo congelado de Sofía (53 semanas, C(53) = 9.992).
- El cuaderno se ejecutó completo de arriba a abajo sin errores y pasaron las 15 revisiones de P2.
- El RMSE y el R² de la logística coinciden con la referencia que calculó Sofía por su cuenta (253,7 y 0,9932).
- La derivada a mano de la logística la hizo Sebastián (P4 ii); con ella se ve cómo cambia la velocidad de crecimiento de los registros acumulados.
- El 7 de diciembre corrí el cuaderno completo en Colab, con la IA manejando mi Chrome mientras yo miraba: corrió hasta el anexo sin errores.

Parte del proyecto que se benefició: P1, P2 y P3 del cuaderno, organización del repositorio.

## Entrada 3. Sábado 5 de diciembre de 2026 (H3, mi parte de P4)

Herramienta: Claude (modelo Claude Opus 5.5) en la aplicación de Claude, con acceso a la carpeta del proyecto en mi computador y a mi Chrome con mi cuenta de GitHub.

Qué le pedí: que leyera los mensajes del grupo con el reparto de P4 y que hiciera mis dos partes: (ii) verificar con SymPy la derivada a mano de Sebastián y (iii) la tabla del cociente incremental en a = 20 comparada con C′(20).

Resumen de la respuesta:
- Bajó la versión más reciente del repositorio (con P3, la derivada a mano de Sebastián y P5) para no trabajar sobre una copia vieja.
- En (ii) escribió una celda que deriva el modelo con SymPy y resta ese resultado menos la fórmula a mano. La resta da 0, y también da 0 contra la forma C′ = r C (1 − C/K) de P3. Evaluó en a = 20 con los parámetros del ajuste: C′(20) ≈ 304,74 registros/semana, contra unos 305 de la cuenta a mano, que usó valores redondeados.
- En (iii) escribió la tabla del cociente incremental para h = 1; 0,1; 0,01; 0,001; 0,0001 con la diferencia y el error relativo frente a C′(20), y una gráfica.
- Explicó por qué con h = 1 el cociente ya es muy bueno: a = 20 está casi en el punto de inflexión, donde la curva se parece a una recta.
- Propuso la decisión 17 (valores de h) con sus alternativas.
- Puso mis celdas entre la derivada a mano de Sebastián y P5, sin tocar las celdas de los demás.

Qué acepté: la verificación con SymPy y la tabla. La resta da cero porque las dos expresiones son la misma derivada, aunque una salió a mano y la otra del programa. La tabla con h = 1; 0,1; 0,01; 0,001; 0,0001 muestra cómo el cociente se acerca a C′(20) ≈ 304,74.

Qué corregí o rechacé: nada, dejé las celdas como estaban.

Cómo se verificó:
- El cuaderno completo se ejecutó de arriba a abajo sin errores.
- La IA comparó el valor de SymPy con la función d_logistica de P3: dan lo mismo (304,7427).
- Comprobé con calculadora C(21) − C(20) con la fórmula del modelo y los valores redondeados (K = 9.461, r = 0,129, t0 = 20,2): me dio unos 305 registros, igual que el primer renglón de la tabla (304,6 con todos los decimales).
- El cuaderno ya corre completo en Colab (ver entrada 2).

Parte del proyecto que se benefició: P4 (ii) y (iii).

Para la sustentación tengo que poder explicar: por qué la resta da 0, qué significa cada fila de la tabla y por qué no bajamos de h = 0,0001.

## Entrada 4. Sábado 5 de diciembre de 2026 (animación para la socialización)

Herramienta: Claude (modelo Claude Opus 5.5) en la aplicación de Claude, con acceso a mi carpeta y a mi Chrome.

Qué le pedí: le pasé un prompt largo para una animación interactiva de cómo se distribuye el dengue en Colombia, con el Meta como centro, usando solo datos oficiales y sin inventar rutas de contagio.

Resumen de la respuesta:
- Descargó con mi Chrome los microdatos nacionales de dengue 2025 del Portal Sivigila (llené el formulario del INS con mis datos de la UNAL), las proyecciones de población 2025 del DANE y los límites departamentales del DANE.
- Contó los registros por departamento y semana según ocurrencia, residencia y notificación. Comprobó que el Meta por notificación da 9.992, igual que en el proyecto.
- Comparó herramientas (Mapbox, deck.gl, Three.js, D3, Leaflet, Kepler.gl, Folium) y usó D3 con canvas.
- Hizo la página `visualizacion/index.html`: mapa animado, línea de tiempo, controles de reproducción, velocidad y semana, y panel con cifras.
- Encontró algo que no sabíamos: el pico nacional fue en la semana 5 y el del Meta en la 21. El Meta no fue el origen del brote del país, así que la animación no muestra el dengue "saliendo" del Meta.

Qué acepté: los datos oficiales del INS en el mapa. Pedí cambios visuales: puntos rojos que se van acumulando con los registros y que cada departamento se levante al pasar el cursor.

Qué corregí o rechacé: rechacé que la animación muestre el dengue saliendo del Meta hacia otros departamentos, como pedía el prompt. Los datos no permiten demostrar que el brote nacional tenga ese origen; de hecho el pico del país fue en la semana 5 y el del Meta en la 21. La animación muestra la distribución por semana y avisa que no son rutas de contagio.

Cómo se verificó:
- El total nacional (120.564 registros) y el tamaño del archivo (78.631.203 bytes) coinciden con lo que anotó Nicol en `datos/FUENTES.md`.
- `preparar_datos.py` vuelve a generar exactamente los mismos datos de la página.
- La IA revisó la página en pantalla de computador y de celular.
- Revisé tres o cuatro departamentos de la animación contra el boletín epidemiológico del INS.

Parte del proyecto que se benefició: socialización del 10 de diciembre (no es una pieza del enunciado).

## Entrada 5. Domingo 6 de diciembre de 2026 (biomarcadores)

Herramienta: Claude (modelo Claude Opus 5.5) en la aplicación de Claude.

Qué le pedí: agregar al proyecto una parte sobre biomarcadores del dengue que explico solo yo: diagnóstico, gravedad y relación con cálculo.

Resumen de la respuesta:
- Buscó fuentes oficiales: el protocolo de vigilancia de dengue del INS (versión 4, 2022) y las guías del CDC sobre pruebas y atención clínica.
- Explicó NS1, RT-PCR e IgM y el corte del INS (5 días o menos, 6 días o más) como una función a trozos.
- Explicó plaquetas y hematocrito como signos de alarma, y la regla del CDC de dos mediciones con 6 horas de diferencia como un cociente incremental con h = 6 horas.
- Con los microdatos del Meta calculó los días entre inicio de síntomas y consulta: 8.872 de 9.992 registros (88,8 %) consultaron en 5 días o menos.
- Lo puso en tres lugares: un anexo al final del cuaderno, una sección en la animación y un guion para mi exposición.

Qué acepté: la división de los biomarcadores en dos grupos (confirmar el dengue y vigilar la gravedad); NS1 y RT-PCR para detectar el virus al comienzo e IgM para los anticuerpos después; plaquetas y hematocrito como signos de gravedad.

Qué corregí o rechacé: voy a explicar que los días de cada prueba son una guía: dependen de cómo evoluciona cada paciente y del protocolo que se use. Por ejemplo, el INS corta en 5 y 6 días y el CDC habla de hasta 7 días para NS1.

Cómo se verificó:
- El conteo del cuaderno y el de la animación dan lo mismo para el Meta (8.872 registros en 5 días o menos).
- Las reglas médicas vienen de las fuentes citadas; los números de los ejercicios son de práctica.
- Leí en el protocolo de vigilancia de dengue del INS la parte de caso confirmado por laboratorio: con 5 días o menos de síntomas se usa NS1, RT-PCR o aislamiento viral, y con 6 días o más, IgM.

Parte del proyecto que se benefició: anexo del cuaderno y socialización.
