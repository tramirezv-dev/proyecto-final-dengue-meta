# Animación: el dengue en Colombia, 2025

Complemento del proyecto para la socialización. No es una de las piezas P1 a P6 del enunciado.

Abrir `index.html` en el navegador (funciona sin internet salvo la librería D3 y las fuentes, que se cargan de cdnjs y Google Fonts).

## Qué muestra

- Mapa de Colombia por departamento, semana a semana (semanas epidemiológicas 1 a 53 de 2025, por semana de inicio de síntomas).
- Color: incidencia acumulada, incidencia semanal (por 100.000 habitantes) o registros de la semana.
- Ondas y puntos: dónde se notificaron registros cada semana. Un punto equivale a 5 registros, ubicado al azar dentro del departamento.
- Se puede escoger el departamento según ocurrencia, residencia o notificación. El proyecto usa notificación (Meta = 9.992 registros).

## Qué no muestra

No muestra rutas de contagio. Que un departamento se encienda después de otro no prueba que el dengue haya viajado entre ellos. De hecho, el pico nacional fue en la semana 5 (4.054 registros) y el del Meta en la semana 21, así que el brote del Meta no fue el origen del país.

## Fuentes

- INS, Portal Sivigila, microdatos de dengue (evento 210) 2025: `Datos_2025_210.xlsx`, 120.564 registros, 78.631.203 bytes. Descargado el 5 de diciembre de 2026 (mismo tamaño que el que descargó Nicol el 25 de noviembre).
- DANE, proyecciones de población departamental 2018-2050, actualización 2025 (`PPED-AreaDep-2018-2050_VP.xlsx`), población total 2025. El INS usa población en riesgo, así que nuestra incidencia no es igual a la oficial.
- DANE, Marco Geoestadístico Nacional 2018, límites departamentales.

## Archivos

- `index.html`: la animación, con los datos dentro.
- `preparar_datos.py`: genera los datos a partir de los tres archivos originales y comprueba que el Meta por notificación dé 9.992.
- `registros_por_departamento_semana.csv`: registros y confirmados por departamento (código DANE), semana y criterio (ocurrencia, residencia, notificación).

## Tecnología

D3 7.9 (proyección Mercator y geometría) y canvas para dibujar ondas y puntos. Se comparó con Mapbox GL JS, deck.gl, Three.js, Leaflet, Kepler.gl y Folium; la comparación está dentro de la página.
