# Bitácora de IA Sebastián Gutiérrez Rodríguez

## Proyecto final de Cálculo Diferencial 2026-II · Dengue en el Meta

## Entrada 1 — 19 de noviembre de 2026

**Herramienta:** Claude

**Para qué la usé:**

Entender qué pedía el hito H1, decidir el periodo de estudio y organizar el trabajo del equipo.

**Qué hice yo antes de preguntar:**

Leí el enunciado del proyecto. Busqué cuándo es la temporada de lluvias en el Meta (marzo a noviembre, más fuerte en mayo y junio) y cuántos casos de dengue tenía el Meta en 2026.

**Qué le pregunté:**

* Qué había que entregar para el H1.
* Que me pasara mi idea de la curva a un boceto para copiarlo a la hoja.
* Qué periodo de semanas era mejor usar.
* Cómo repartir el trabajo.

**Qué acepté:**

* Usar curvas continuas y no barras, porque el modelo es una función que vamos a derivar.
* La regla de que la altura de C′ en una semana es la pendiente de C en esa semana.
* Anotar con honestidad lo que ya sabíamos antes de dibujar (el total aproximado de casos).
* La propuesta de estudiar las semanas 1 a 44 y comprobar cortando en la 40, por los rezagos en la notificación. La llevé al grupo y todos la aprobamos.

**Qué corregí o rechacé:**

* La forma de la curva y la semana 48 como la de mayor crecimiento las decidí yo, con mi razonamiento sobre las lluvias. La IA me hizo preguntas, pero no me dio la respuesta.
* Al principio pensé en decir que la curva empezaba "decreciente", y la IA me corrigió: los casos acumulados nunca bajan.
* Al revisar mi dibujo vimos que después de la semana 48 C(t) no era coherente con C′(t): si C′ baja, C debería aplanarse. Dejamos la predicción como la hicimos y la incoherencia quedó registrada en la bitácora de decisiones para analizarla en P6.
* De la lista de bases de datos del monitor, descartamos las que no son de Colombia o no tienen datos de dengue.

**Qué aprendí:**

* Cuando C′ disminuye, C sigue creciendo, pero más despacio.
* Los casos acumulados nunca pueden disminuir, porque eso sería un valor ilegal.
* Las últimas semanas de los boletines pueden estar incompletas porque hay casos que se reportan tarde.

## Entrada 2 — 26 de noviembre de 2026

**Herramienta:** Claude

**Para qué la usé:**

Entender qué cambiaba en el proyecto al pasar de 2026 a 2025 (recomendación del monitor), y armar el argumento del fenómeno para P3.

**Qué hice yo antes de preguntar:**

Le pedí a Nicol que comparara 2024 y 2025 con los mismos filtros y revisé su gráfica. Después respondí con mis palabras 5 preguntas sobre la forma de la curva de 2025. Estas fueron mis respuestas:

**1. Semanas 1 a 13: crece parejo.**

La naranja se mueve entre unos 155 y 250, sin una tendencia fuerte. Sube un poco al principio (de \~170 a \~245 en la semana 7) y luego se queda alrededor de 220–240. Como cada semana se suma más o menos lo mismo (\~215), C es casi una recta con pendiente de unos 200 casos por semana. Al llegar a la semana 13, C anda por unos 2.800 casos.

**2. Semanas 13 a 21: se empina cada vez más.**

La naranja sube sin parar, de \~210 en la semana 13 hasta \~362 en la 20–21. Cada semana se suman más casos que la anterior, entonces C se acelera (cóncava hacia arriba). En la semana 21 C está en su punto más empinado, y ahí está el punto de inflexión. Ojo: la naranja sigue alta hasta la 24 (hay otro pico de \~338 en la 23), así que C sigue muy empinada hasta más o menos la 24.

**3. Después de la 21: sigue subiendo, pero más lento.**

La naranja cae, primero rápido (de \~310 en la 24 a \~190 en la 26) y luego despacio hasta su mínimo de \~85 hacia la semana 42. Como nunca llega a cero, C nunca deja de subir, pero cada semana suma menos y se va aplanando (cóncava hacia abajo). Un detalle que vale la pena mencionar: después de la 42 la naranja vuelve a subir un poco (\~145 en la semana 50), así que al final del año C se empina ligeramente otra vez. Al cerrar el año, C llega a 9.992 casos (el total de 2025 que aparece en la leyenda).

**4. ¿Sin límite o se estabiliza?**

Si hablamos de un solo brote, C tendería a estabilizarse. Un brote se acaba porque se reduce la gente susceptible (quien ya tuvo ese serotipo queda inmune), entran las medidas de control (fumigación, eliminación de criaderos) y cambian las lluvias que afectan al mosquito. Entonces los casos nuevos se acercan a cero, la pendiente de C también, y C se acerca a un tope.

Pero la gráfica muestra algo más, y es bueno decirlo: en el Meta el dengue es endémico, o sea que los casos semanales nunca llegan a cero. En 2024 el piso fue de unos 100 por semana, y la línea gris de 2026 muestra un brote todavía más grande. Por eso, en la práctica, el brote se apaga, pero el acumulado sigue creciendo de forma más o menos lineal con ese piso, y vuelve a acelerarse cuando llega el siguiente brote.

**5. Forma en el año completo: más o menos una S.**

* Semanas 1–13: casi recta (parejo).
* Semanas 13–21/24: se acelera (la parte de abajo de la S).
* Semana 24 en adelante: se frena y se aplana (la parte de arriba de la S).

**Qué le pregunté:**

* Qué teníamos que corregir cada uno por el cambio de año a 2025.
* Que revisara mis respuestas y me ayudara a redactar el argumento del fenómeno para P3.

**Qué acepté:**

* No repetir la predicción a mano, porque ya habíamos visto los datos de 2025 y una nueva predicción no sería honesta.
* La redacción del texto de P3 hecha a partir de mis respuestas, y la verificación de mis números contra los datos.

**Qué corregí o rechacé:**

* Claude corrigió mi estimación de C en la semana 13: con los datos exactos son 2.716 casos (209 por semana en promedio), no unos 2.800.
* Quité de mi argumento la comparación con la línea de 2026, porque son datos crudos y no se deben comparar con los de 2025, que están depurados.
* Revisé el texto de P3 y no le cambié nada, porque refleja lo que yo respondí.

**Qué aprendí:**

* Que en el Meta el dengue es endémico: los casos semanales nunca llegan a cero, y eso limita un modelo en S, que supone que el brote se apaga del todo.
* Que un dato nacional (la baja de 60 % en Colombia) no aplica necesariamente a un departamento: en el Meta los casos subieron de 2024 a 2025.
* Que el máximo de los casos semanales (C′) corresponde al punto de inflexión de los casos acumulados (C).

## Entrada 3 — 26 de noviembre de 2026

**Herramienta:** Claude

**Para qué la usé:**

Construir en Google Colab los casos acumulados C(t) de 2025, revisar los valores ilegales y hacer la gráfica de C(t), para que Sofía y Thomas pudieran ajustar los modelos.

**Qué hice yo antes de preguntar:**

Subí a Colab el archivo semanal de 2025 de Nicol. Ya sabía qué resultados esperar porque los habíamos revisado antes: 53 semanas, un total de 9.992 casos y 2.716 casos acumulados en la semana 13.

**Qué le pregunté:**

* Qué hacer cuando me salió el error FileNotFoundError.

**Qué acepté:**

* El código para cargar los datos con pandas, calcular los acumulados con cumsum, revisar los valores ilegales y graficar con matplotlib, con la explicación de cada línea.
* Compartir mi cuaderno de Colab por enlace en vez de mandar el código por WhatsApp.

**Qué corregí o rechacé:**

* El primer intento falló con FileNotFoundError porque no había subido el archivo a Colab; además estaba dentro del zip de Nicol. Lo subí y funcionó.
* Comprobé que los resultados de Colab coincidieran con los valores esperados: (53, 2), total 9.992 y semana 13 = 2.716.

**Qué aprendí:**

* Que cumsum construye los acumulados sumando semana a semana, y que así se pasa de C′ (casos por semana) a C (casos acumulados).
* Que en 2025 no hay valores ilegales: están las 53 semanas sin huecos ni repetidas, no hay registros negativos y C(t) nunca baja.
* Que la curva de C(t) tiene forma de S, pero después de la semana 26 no se aplana: sigue subiendo casi en línea recta (unos 130 a 140 casos por semana) por el dengue endémico. Esto puede hacer que la logística y la Gompertz ajusten peor al final.

## Entrada 4 — 3 al 5 de diciembre de 2026

**Herramienta:** Claude

**Para qué la usé:**

Revisar qué faltaba en el repositorio, decidir entre la logística y la Gompertz, hacer la derivada a mano (P4 y P5), verificarlas con SymPy y subir todo al repositorio.

**Qué hice yo antes de preguntar:**

Subí las fotos de la predicción a mano, que no estaban en el repositorio. Propuse en el grupo la Gompertz porque me parecía que era la que mejor representaba el brote.

**Qué le pregunté:**

- Cuál modelo convenía más, la logística o la Gompertz.
- Que me guiara paso a paso con la primera derivada de la logística.
- Cómo abrir y guardar el cuaderno de Colab desde GitHub, porque el repositorio es privado.

**Qué acepté:**

- Cambiar de opinión sobre el modelo: la Gompertz tiene menos error, pero pone el máximo crecimiento en la semana 16,2 y los datos lo tienen en la 20-21. Como nuestra pregunta es esa semana, propuse la logística en el grupo y todos votamos por ella.
- Los pasos de las derivadas (regla de la cadena, regla del producto y factor común), que copié a mano con mis palabras.
- El código de SymPy para verificar la segunda derivada. Lo corrí y dio True: la derivada de SymPy es igual a la que hice a mano.

**Qué corregí o rechacé:**

- Claude me señaló errores en mis hojas y los corregí: en la primera derivada me faltaba el factor e^g(t) en la regla de la cadena; en la segunda derivada había escrito f′ − E′ en vez de f′ = E′ y me faltaba escribir la respuesta a la pregunta.
- En el mensaje de votación, Claude había escrito que el error de la logística estaba casi todo después de la semana 26. Lo revisó con los datos y no era así (también es mayor en las semanas 1 a 26), así que mandé la versión corregida.
- Cambié "casos" por "registros" en la elección del modelo y en la decisión 14, para que coincidiera con la decisión 13 y con el cuaderno.

**Qué aprendí:**

- Que el modelo con menos error no siempre es el mejor: depende de la pregunta que se quiere responder.
- Que el máximo de C′ está donde C″ = 0 y C″ cambia de signo de positivo a negativo, que es el punto de inflexión de C, y que en la logística eso pasa exactamente en t = t₀.
- Que en ese punto C′(t₀) = K·r/4 ≈ 305 registros por semana, y que la respuesta a nuestra pregunta es la semana 20 de 2025.

## Entrada 5 — 5 y 6 de diciembre de 2026

**Herramienta:** Claude

**Para qué la usé:**

Organizar lo que le faltaba a cada integrante para terminar el proyecto, revisar el repositorio, arreglar una foto que estaba vacía y que me ayudara a redactar la confrontación de las predicciones a mano con los resultados (P6).

**Qué hice yo antes de preguntar:**

Le pedí que revisara el repositorio para saber qué faltaba. Thomas me avisó que `derivada_a_mano_1.jpeg` estaba vacía y que faltaba confrontar las predicciones. Le mostré a Claude las fotos de nuestra predicción a mano y le expliqué que la habíamos hecho pensando en 2026, antes de cambiar a 2025.

**Qué le pregunté:**

- Que me armara un PDF con lo que le faltaba a cada uno, para mandarlo al grupo.
- Que me ayudara a redactar la celda de la confrontación.

**Qué acepté:**

- El PDF de pendientes, que mandé al grupo. El reparto ya lo habíamos acordado antes; Claude lo organizó por persona.
- La redacción de la celda de confrontación, que Claude me ayudó a escribir. El contenido sale de nuestra predicción a mano (la idea de las lluvias y la semana 48 eran nuestras) y de los resultados del cuaderno. Yo decidí qué comparar, verifiqué con las fotos que los datos de la predicción fueran correctos, revisé el texto y lo subí al cuaderno.
**Qué corregí o rechacé:**

- En el PDF, la confrontación de las predicciones estaba asignada a Thomas. Como yo ya había terminado mi parte y fui quien subió las fotos, decidí hacerla yo.
- Al principio no tenía claro si había que dibujar una predicción nueva. Aclaramos que no: la predicción vale porque se hizo antes de ver los datos, y lo que faltaba era compararla con los resultados.
- La corrección de la celda de Sofía «Qué pasa cuando t → ∞» (P6): a partir de lo que ella había escrito, Claude me propuso el texto con los dos límites escritos con fórmula, la ortografía corregida y «registros» en vez de «casos». Lo revisé, lo subí y le avisé a Sofía. También acepté las correcciones que Claude encontró al revisar el repositorio completo: aclarar en P5 que $t_0 \approx 20{,}2$ queda entre las semanas 20 y 21, corregir dos filas de la tabla de predicciones que no coincidían con los datos, agregar la incoherencia de nuestro dibujo (decisión 2) y cambiar «casos» por «registros» en el argumento de P3.

**Qué aprendí:**

- Que nos equivocamos en el momento del pico (semana 48 en la predicción, semana 20 en los datos) porque supusimos que entre las lluvias y los contagios pasaban muchas semanas, y en realidad el pico llegó en plena temporada de lluvias fuertes.
- Que acertamos en la forma: $C'(t)$ tiene un solo pico que sube y después baja.
- Que una intuición sobre el fenómeno no basta para ubicar el máximo; hay que medirlo con los datos y la derivada.
-  Que $t_0 \approx 20{,}2$ queda en la frontera entre las semanas 20 y 21, y que en los datos esas dos semanas están casi empatadas (361 y 362 registros). Por eso la respuesta se justifica como la semana entera más cercana a $t_0$.
