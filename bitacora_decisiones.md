# Bitácora de decisiones — Dengue en el Meta (2025)

## Decisión 1: Territorio de estudio
- **Fecha:** 17 de noviembre de 2026
- **Alternativas consideradas:** Caldas (sugerido en la tarjeta del fenómeno) / Meta
- **Elegimos:** departamento del Meta.
- **Razón:** según la información que buscamos y los resultados encontrados, el Meta es uno de los
  departamentos con más casos de dengue en 2026. Con más casos esperamos una
  curva más clara y menos ruido semana a semana que en Caldas, donde hay pocos
  casos. La cifra debe verificarse con los datos oficiales del INS.

## Decisión 2: Forma de la predicción a mano
- **Fecha:** 19 de noviembre de 2026
- **Alternativas consideradas:** crecimiento constante (recta) / crecimiento
  que se acelera todo el año / crecimiento que se acelera y luego se frena.
- **Elegimos:** casos acumulados casi planos al inicio, que suben desde la
  semana 8, se aceleran desde la 27 y tienen su mayor crecimiento hacia la
  semana 48. Después de la 48 esperamos que los casos por semana (C′) bajen.
- **Razón:** la temporada de lluvias en el Meta va de marzo a noviembre, con
  pico en mayo y junio; el agua estancada favorece la reproducción del mosquito
  y los casos aumentan con retraso.
- **Incoherencia identificada:** en nuestra predicción, C(t) sigue igual de
  empinada entre la semana 48 y la 52, mientras que C′(t) baja después de la 48.
  Eso no es coherente: si C′ disminuye, C debería crecer más despacio (aplanarse).
  Lo identificamos después de dibujar y dejamos la predicción como la hicimos,
  porque es un registro de lo que pensábamos antes de ver los datos. Lo
  retomamos en P6 al comparar la predicción con los datos reales.

## Decisión 3: Periodo de estudio
- **Fecha:** 19 de noviembre de 2026
- **Alternativas consideradas:** semanas 1–44 / semanas 1–40 / semanas 1–44
  con verificación cortando en la 40.
- **Elegimos:** semanas 1 a 44 de 2026, y repetir el cálculo con las semanas
  1 a 40 para comprobar.
- **Razón:** la semana 44 es la última publicada por el INS. Las últimas
  semanas pueden estar incompletas porque hay casos que se notifican tarde
  (rezagos), y eso podría mover la semana del máximo de C′, que es justo
  nuestra pregunta. Si al cortar en la 40 la respuesta no cambia, el resultado
  es confiable; si cambia, lo analizamos en P6.
- **Aprobada por:** todo el equipo (encuesta en el grupo).
- **Estado:** reemplazada por la decisión 8 (cambio al año 2025, 26 de noviembre).

## Decisión 4: Fuente de los datos
- **Fecha:** 19 de noviembre de 2026
- **Alternativas consideradas:** datos.gov.co / Boletín Epidemiológico Semanal
  del INS (BES) / Portal Sivigila del INS.
- **Elegimos:** Portal Sivigila 4.0 del INS, tablero "Notificaciones por eventos
  acumulados - Datos básicos".
- **Razón:** es la única fuente que encontramos con los casos semana por semana
  del Meta en 2026. En datos.gov.co solo había datos de Medellín y Bucaramanga
  hasta 2023, y los BES solo dan acumulados, no la serie semanal.
- **Descartadas también:** el resto de la lista de bases del monitor, porque son
  de otros países o no tienen datos de dengue en Colombia.

## Decisión 5: Evento epidemiológico
- **Fecha:** 19 de noviembre de 2026
- **Alternativas consideradas:** solo DENGUE / DENGUE + dengue grave /
  incluir mortalidad por dengue.
- **Elegimos:** solo el evento DENGUE.
- **Razón:** es el evento principal y concentra casi todos los casos. Dengue
  grave es un evento aparte en Sivigila, y mortalidad por dengue cuenta muertes,
  no casos, así que es otra variable y no se debe mezclar.

## Decisión 6: Método de obtención de los datos
- **Fecha:** 19 de noviembre de 2026
- **Alternativas consideradas:** descargar el archivo del tablero / copiar a
  mano las 46 semanas / extraer los valores del gráfico con ayuda de IA.
- **Elegimos:** extraer los valores del gráfico semanal con ayuda de IA,
  porque el tablero público no permite exportar.
- **Verificación:** la suma de las 46 semanas da 20.190, igual al total del
  tablero; revisamos a mano las semanas 9, 12 y 21 y coinciden; guardamos
  capturas del tablero en `datos/` como evidencia. Queda registrado en la
  bitácora de IA de Nicol.
- **Estado:** reemplazada por la decisión 9. Con los microdatos de 2025 ya no
  extraemos valores de un gráfico.

## Decisión 7: Tipo de semana epidemiológica (supuesto)
- **Fecha:** 19 de noviembre de 2026
- **Alternativas consideradas:** semana de notificación / semana de inicio
  de síntomas.
- **Elegimos:** asumir que es la semana epidemiológica de notificación.
- **Razón:** el tablero no lo aclara, pero todo está organizado por
  notificación (título y filtros). Es un supuesto, no un dato, y lo
  retomamos en P6.
- **Estado:** corregida por la decisión 10. En los microdatos verificamos que
  la semana es de inicio de síntomas, no de notificación.

## Decisión 8: Cambio de año de estudio (2026 a 2025)
- **Fecha:** 26 de noviembre de 2026
- **Alternativas consideradas:** seguir con 2026 (semanas 1 a 44) / 2024 / 2025.
- **Elegimos:** año 2025, semanas epidemiológicas 1 a 53.
- **Razón:** el monitor nos recomendó usar un año anterior porque los datos de
  2026 todavía no están completos. Comparamos 2024 y 2025 con los mismos
  filtros: 2025 muestra un brote claro (sube desde unos 170 casos por semana
  hasta un pico en las semanas 20-21, de unos 362, y después baja hasta unos 90),
  mientras que 2024 es casi plano y no permite distinguir una semana de mayor
  crecimiento. Además 2025 es un año cerrado, con datos depurados y sin rezagos,
  y tiene más casos (9.992 frente a 7.866).
- **Dato a tener en cuenta:** en Colombia los casos bajaron cerca de 60 % de
  2024 a 2025, pero en el Meta pasó lo contrario. No generalizamos el dato nacional.
- **Sobre la predicción a mano:** se hizo el 19 de noviembre pensando en 2026,
  antes de ver los datos semanales. No la repetimos para 2025 porque ya habíamos
  visto esos datos y una nueva predicción no sería honesta. En P6 la comparamos
  con los datos de 2025.
- **Aprobada por:** todo el equipo.

## Decisión 9: Nueva fuente de los datos (microdatos)
- **Fecha:** 26 de noviembre de 2026
- **Alternativas consideradas:** tablero Power BI del Portal Sivigila / microdatos
  del evento dengue publicados en el Portal Sivigila.
- **Elegimos:** los microdatos del evento dengue (código 210) de 2025 del Portal
  Sivigila del INS, filtrados por departamento de notificación = Meta.
- **Razón:** los microdatos son la base oficial completa, caso por caso, y se
  pueden descargar. Así ya no dependemos de extraer valores de un gráfico con IA.
  La suma de los casos semanales (9.992) coincide con el número de registros
  del Meta en el archivo.

## Decisión 10: Tipo de semana epidemiológica (corrección)
- **Fecha:** 26 de noviembre de 2026
- **Alternativas consideradas:** semana de notificación / semana de inicio de síntomas.
- **Elegimos:** trabajar con la semana epidemiológica de inicio de síntomas.
- **Razón:** en los microdatos la columna SEMANA coincide con la fecha de inicio
  de síntomas de cada caso (dentro de cada semana, todas las fechas de inicio de
  síntomas caen en los mismos 7 días). Esto corrige el supuesto de la decisión 7:
  lo que antes era un supuesto ahora es un dato verificado.

## Decisión 11: Filtrar el archivo original por su tamaño
- **Fecha:** 26 de noviembre de 2026
- **Alternativas consideradas:** subir el archivo nacional completo / subir solo
  las filas del Meta / no subir microdatos y dejar solo el link.
- **Elegimos:** subir al repositorio solo las filas del Meta, con todas sus columnas.
- **Razón:** los archivos originales pesan 79 MB (2025) y 201 MB (2024), y GitHub
  no acepta archivos de más de 100 MB. Filtrar por el Meta deja archivos de 3 a
  4 MB sin perder información para nuestro estudio. En `datos/FUENTES.md` queda el
  link del archivo original, su tamaño y el filtro aplicado, para que otra persona
  pueda repetir el proceso.

## Decisión 12: Familias de funciones a comparar
- **Fecha:** 26 de noviembre de 2026
- **Alternativas consideradas:** logística vs Gompertz / logística vs exponencial /
  lineal / polinomio.
- **Elegimos:** comparar la logística y la Gompertz.
- **Razón:** los casos acumulados de 2025 tienen forma aproximada de S y un brote
  tiende a estabilizarse, así que buscamos familias con forma de S y con un valor
  máximo. Descartamos la lineal porque no representa la aceleración ni el frenado,
  la exponencial porque crece sin límite y el polinomio porque fuera de los datos
  se dispara. Entre las dos que quedan, la logística es simétrica alrededor de su
  punto de inflexión y la Gompertz es asimétrica; queremos ver cuál representa
  mejor el brote, que sube más despacio de lo que cae.
- **Advertencia:** después de la semana 26 la curva no se aplana, sigue subiendo
  casi en línea recta por el dengue endémico. Las dos familias tienden a un tope,
  así que puede que ninguna represente bien esa parte final. Lo tenemos en cuenta
  al declarar el intervalo de validez.
- **Aprobada por:** todo el equipo (encuesta en el grupo).

## Decisión 13: Seguir diciendo "registros notificados" (corrección de la razón)
- **Fecha:** 26 de noviembre de 2026
- **Alternativas consideradas:** hablar de "casos de dengue" / hablar de "registros notificados".
- **Elegimos:** seguir diciendo "registros notificados" en el cuaderno.
- **Razón:** la razón anterior (que cerca del 97 % de los registros eran casos
  probables) venía del tablero crudo de 2026 y no vale para 2025. En la base
  depurada de 2025 del Meta el 55 % de los registros están confirmados (3.331 por
  laboratorio y 2.196 por nexo epidemiológico) y el 45 % son probables (4.465)
  (columna `nom_est_f_caso`, ver `datos/FUENTES.md`). Aun así no son infecciones
  reales: casi la mitad son probables, los casos leves que no consultan no
  aparecen y se clasifican por el departamento que notifica, no por el de
  residencia. Por eso el término correcto sigue siendo "registros notificados".
- **Estado:** corrige la razón usada en P1 de la versión de 2026. La propuso Nicol
  y la aprobó todo el equipo.

## Decisión 14: Modelo elegido (logística)
- **Fecha:** 3 de diciembre de 2026
- **Alternativas consideradas:** logística / Gompertz.
- **Elegimos:** el modelo logístico, C(t) = K / (1 + e^(−r(t − t₀))), con
  K = 9.461 registros, r = 0,129 1/semana y t₀ = 20,2 semanas.
- **Razón:** la Gompertz tiene menor error (RMSE 145,9 registros frente a 253,7 y
  R² 0,9978 frente a 0,9932), y también ajusta mejor dentro del brote. Pero
  nuestra pregunta es la semana de máximo crecimiento de los registros
  acumulados, que en el modelo es el punto de inflexión. La logística lo ubica en
  la semana 20,2, de acuerdo con el pico observado de registros semanales
  (semanas 20 y 21, con un máximo de 362 en la 21). La Gompertz lo ubica en la
  semana 16,2, cuatro semanas antes, lo que contradiría nuestros propios datos.
  Preferimos el modelo que responde bien la pregunta, aunque tenga más error global.
- **Limitaciones que aceptamos:** el tope de la logística (9.461 registros) queda
  por debajo del total real (9.992), porque después de la semana 26 los registros
  siguen llegando por el piso endémico. Además, los residuos de las dos familias
  tienen patrón (bloques del mismo signo), así que ninguna captura del todo la
  forma del brote. Lo discutimos en P6.
- **Intervalo de validez:** semanas 1 a 53 de 2025 para describir el brote; el
  modelo no sirve para predecir después de la semana 53.
- **Aprobada por:** todo el equipo (votación en el grupo).

## Decisión 15: Punto de interés para P4
- **Fecha:** 3 de diciembre de 2026
- **Alternativas consideradas:** a = 13 (fin del tramo casi lineal) / a = 20 / a = 21 (pico de los datos).
- **Elegimos:** a = 20 (semana 20).
- **Razón:** es la semana entera más cercana al punto de inflexión del modelo
  (t₀ ≈ 20,2), donde C′ es máxima, así que es la semana que responde nuestra
  pregunta. En a = 20, C′(20) ≈ 305 registros/semana.
- **Aprobada por:** todo el equipo (reparto de P4 en el grupo).

## Decisión 16: Cómo responder la pregunta en P5
- **Fecha:** 5 de diciembre de 2026
- **Alternativas consideradas:** leer el pico en la gráfica de los datos / buscar
  el máximo de C′ con la segunda derivada del modelo.
- **Elegimos:** resolver C″(t) = 0 y estudiar el cambio de signo de C″.
- **Razón:** la rúbrica pide responder con un argumento de cálculo y no leyendo la
  gráfica. C″(t) = K r² E (E − 1) / (1 + E)³ solo se anula en t = t₀ ≈ 20,2;
  antes es positiva (C′ crece) y después negativa (C′ decrece), así que ahí C′
  es máxima: C′(t₀) = K r / 4 ≈ 305 registros/semana. Lo verificamos con SymPy.
  Los datos lo confirman: el máximo semanal observado fue 362 registros en la
  semana 21.
- **Respuesta:** semana epidemiológica 20 de 2025.

## Decisión 17: Valores de h para la tabla del cociente incremental (P4 iii)
- **Fecha:** 5 de diciembre de 2026
- **Alternativas consideradas:** h = 1; 0,5; 0,25 (mitades) / h = 1; 0,1; 0,01; 0,001; 0,0001 (dividir entre 10) / bajar hasta h = 10⁻¹² / usar también h negativos.
- **Elegimos:** h = 1; 0,1; 0,01; 0,001; 0,0001 semanas, con el cociente hacia adelante [C(a + h) − C(a)] / h en a = 20.
- **Razón:** h = 1 es el paso natural de los datos (una semana), así que la primera fila se puede comparar con las diferencias de la parte (i). Dividir entre 10 deja ver en pocas filas cómo el cociente se acerca a C′(20) ≈ 304,74 registros/semana: la diferencia también se divide más o menos entre 10 en cada fila. No bajamos de 0,0001 porque con h muy pequeño el computador resta dos números casi iguales y aparece error de redondeo (con h = 10⁻¹² el cociente da 303,77, peor que con h = 1). Los h negativos no cambian la conclusión y alargan la tabla.
- **Propuesta por:** Thomas.
