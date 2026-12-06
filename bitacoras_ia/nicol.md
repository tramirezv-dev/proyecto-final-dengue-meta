# Bitácora de IA Nicol Vélez Arboleda

## Proyecto final de Cálculo Diferencial 2026-II · Dengue en el Meta

## Entrada 1 — 19 de noviembre de 2026

**Herramienta:** Claude

**Para qué la usé:**

Conseguir los datos semanales de dengue del Meta en 2026 (mi parte en el H1: DATOS) y dejar documentado de dónde salieron.

**Qué hice yo antes de preguntar:**

Seguí el plan de Sebas. Busqué "dengue" en datos.gov.co y revisé los resultados. Después entré al Portal Sivigila, abrí el tablero "Notificaciones por eventos acumulados", puse los filtros Año 2026, DENGUE y Meta, y busqué cómo descargar el gráfico "No. de Registros por Semana". No había ninguna opción para exportar, así que le tomé capturas.

**Qué le pregunté:**

* Dónde tenía que buscar los datos y si el conjunto de datos.gov.co servía.
* La diferencia entre "Dengue", "Dengue grave" y "Mortalidad por dengue".
* Que sacara los valores semanales del tablero, porque no se podían descargar.
* Que me ayudara con los ajustes que pidió Sebas: las capturas, las semanas revisadas y si la semana era de notificación o de inicio de síntomas.

**Qué acepté:**

* Descartar datos.gov.co. Lo comprobé yo misma en la ficha del conjunto: era de la Alcaldía de Medellín y la última actualización era de 2023.
* El CSV con los valores del tablero (semanas 1 a 46, total 20.190), porque la suma daba igual al total que muestra el tablero.
* Guardar capturas del tablero como evidencia y una nota con la fuente, los filtros y las fechas para el FUENTES.md.
* Dejar las semanas 45 y 46 en el archivo crudo, aunque estén incompletas. Sofía las quita en la limpieza.

**Qué corregí o rechacé:**

* No me quedé solo con lo que dijo la IA. Pasé el mouse por varias barras del tablero y todas coincidían con el CSV. Dejé registradas la semana 9 (480), la semana 12 (420) y la semana 21 (696).
* La decisión de usar solo "Dengue", sin dengue grave ni mortalidad, la tomó el equipo. La IA solo me explicó la diferencia.
* El tablero no decía si la semana era de notificación o de inicio de síntomas. Quedó escrito como una suposición (notificación), no como un dato. El 25 de noviembre se comprobó que estaba mal (ver la entrada 2).

**Qué aprendí:**

* Los datos se tienen que poder comprobar con la fuente: por eso revisé tres semanas yo misma y guardamos capturas.
* Las últimas semanas de un año que no ha terminado salen incompletas porque hay casos que se reportan tarde (rezago).
* "Registros notificados" no es lo mismo que "casos confirmados".

## Entrada 2 — 25 de noviembre de 2026

**Herramienta:** Claude

**Para qué la usé:**

Comparar 2024 y 2025 después de que el monitor recomendara usar un año anterior con datos completos.

**Qué hice yo antes de preguntar:**

Leí el mensaje de Sebas: había que revisar 2024 y 2025 en el mismo tablero con los mismos filtros. Entré al portal de Sivigila, a la sección Microdatos, escogí Dengue y el año, llené el formulario del INS con mis datos y descargué yo misma los archivos originales: `Datos_2024_210.xlsx` y `Datos_2025_210.xlsx`.

**Qué le pregunté:**

* Si se podía hacer la comparación solo con el Meta.
* Que si se podia filtrara los registros del Meta, los contara por semana e hiciera un ejemplo de gráfica con los dos años.

**Qué acepté:**

* Usar Microdatos en vez del tablero, porque el tablero solo tiene 2026. Además, los microdatos son bases depuradas, de años completos y descargables, sin tener que sacar los valores de un gráfico.
* El filtro por departamento de notificación = Meta, igual que en el tablero de 2026.
* Los conteos: 7.866 registros en 2024 y 9.992 en 2025, y la gráfica de comparación.
* Guardar aparte solo las filas del Meta, porque los archivos originales pesan 79 MB y 201 MB y GitHub no acepta archivos de más de 100 MB.

**Qué corregí o rechacé:**

* La IA dijo primero que la columna SEMANA de los microdatos era la de notificación. Antes de mandárselo a Sebas lo comprobamos con las fechas: en el 100 % de los registros del Meta coincide con la fecha de inicio de síntomas, y con la de notificación solo en cerca de la mitad. Se corrigió: es la semana de inicio de síntomas.
* No aceptamos sin revisar que en 2025 los casos bajaron un 60 %. Eso es cierto para Colombia (309.627 → 120.564), pero en el Meta subieron (7.866 → 9.992).
* Qué año usar no lo decidí yo ni la IA. Lo decidió el equipo con la gráfica, y se escogió 2025.

**Qué aprendí:**

* Un dato nacional no sirve necesariamente para un departamento.
* Hay que revisar qué significa cada columna antes de usarla: la semana de inicio de síntomas y la de notificación no son lo mismo.
* En 2025 el brote del Meta tiene un pico claro en las semanas 20 y 21 (unos 362 registros por semana), y en 2024 la curva es casi plana.

## Entrada 3 — 26 de noviembre de 2026

**Herramienta:** Claude

**Para qué la usé:**

Hacer mis tareas del H2 después del cambio a 2025: organizar la carpeta datos/, la nota de fuentes de 2025 y lo de 2026.

**Qué hice yo antes de preguntar:**

Leí el plan del H2 de Sebas (el PDF) y sus mensajes con lo que le tocaba a cada uno. Me tocaba subir los microdatos y la gráfica, la nota de fuentes de 2025, mover lo de 2026 a `datos/2026_version_inicial/` y actualizar mi bitácora.

**Qué le pregunté:**

* Qué tenía que hacer y qué archivos tenía que mandar.
* Que me ayudara a armar la nota de fuentes de 2025 y la carpeta datos/.

**Qué acepté:**

* La nota de fuentes de 2025 con el link del portal, cómo se descarga, el tamaño (79 MB), el filtro, la fecha de descarga (25 de noviembre), la huella del archivo original y las 53 semanas.
* Mover lo de 2026 a `datos/2026_version_inicial/` sin borrar nada, y agregar en la nota de 2026 que la semana en realidad es de inicio de síntomas.
* Mandar todo en un solo .zip con las carpetas ya organizadas.

**Qué corregí o rechacé:**

* Revisé que los números de Sofía coincidieran con los míos: total de 9.992 y C(13) = 2.716.
* Al revisar el estado final de los casos encontramos que en la base depurada de 2025 no "casi todos son probables", como decíamos con el tablero de 2026: el 55 % están confirmados (3.331 por laboratorio y 2.196 por nexo epidemiológico) y el 45 % son probables. Se lo avisé al equipo para corregir la razón en la bitácora de decisiones.

**Qué aprendí:**

* Lo que es cierto para unos datos (2026, crudos) puede no serlo para otros (2025, depurados), así que hay que volver a revisar.
* No me pareció difícil encontrar los datos, porque están muy a la mano en las páginas del INS y todo está muy bien descrito. Aun así, tengo que seguir pendiente de lo que me ayuda la IA y revisar si es correcto.

*(Redacción organizada con ayuda de IA a partir de mis respuestas y del historial de la conversación.)*

## Entrada 4 — 3 y 5 de diciembre de 2026

**Herramienta:** Claude

**Para qué la usé:**

Hacer mi parte de P4 (iv), la interpretación de C′(20) y la comparación entre la tasa de los datos y la derivada, y mi parte de P6: qué es dato, qué es supuesto y qué dato cambiaría la conclusión.

**Qué hice yo antes de preguntar:**

Leí la propuesta de Sebas de escoger la logística y los parámetros del modelo (K = 9.461, r = 0,129 y t0 = 20,2), y después el PDF de pendientes con lo que me tocaba. Voté por la logística y por a = 20 en el grupo.

**Qué le pregunté:**

* Qué tenía que mandar para P4 (iv).
* Que me ayudara a preparar mis celdas de P4 (iv) y de P6 para el cuaderno.

**Qué acepté:**

* Los valores calculados: C′(20) ≈ 305 registros por semana según el modelo y 362 registros por semana con los datos ([C(21) − C(20)] / 1).
* La explicación de por qué no coinciden: los datos tienen ruido, la logística es suave y simétrica, su pendiente máxima es K·r/4 ≈ 305 y K queda por debajo del total real.
* Los ejemplos de qué dato cambiaría la conclusión, revisados con los microdatos: con solo confirmados el máximo también está en la semana 20, pero la curva es más plana; con la semana de notificación, el máximo pasa a la semana 21.

**Qué corregí o rechacé:**

* La elección del modelo y de a = 20 no la tomó la IA. La IA solo me mostró qué tenía de bueno el argumento de Sebas y qué había que revisar, y yo voté.
* [Escribe aquí si cambiaste algo del texto de las celdas antes de pegarlo.]

**Qué aprendí:**

* La derivada del modelo y la tasa de los datos miden lo mismo, pero no tienen que dar igual: el modelo es una aproximación suave.
* La diferencia entre 305 y 362 no es por usar h = 1, sino por comparar el modelo con los datos.
* Una conclusión depende de los datos que se usen: si se cambia el tipo de semana o se usan solo los confirmados, el resultado puede moverse.
