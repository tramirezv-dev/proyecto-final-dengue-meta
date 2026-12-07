# Un brote de dengue en el Meta (2025)

Proyecto final de Cálculo Diferencial 2026-II — Universidad Nacional de Colombia, sede Manizales  
Profesor: Carlos Manuel Orrego Franco · Monitor: Juan Miguel Galeano

## Integrantes
- Nicol Vélez Arboleda
- Sofía Hoyos Tabares
- Sebastián Gutiérrez Rodríguez
- Thomas Ramírez Villa

## Pregunta
¿En qué semana epidemiológica, entre la 1 y la 53 de 2025, fue máxima la tasa de cambio
de los registros acumulados de dengue notificados en el departamento del Meta?

## Datos
- Fuente: Instituto Nacional de Salud (INS), Portal Sivigila — microdatos del evento
  dengue (código 210), año 2025. https://portalsivigila.ins.gov.co/
- Filtro: departamento de notificación = Meta (el archivo original pesa 79 MB y se
  filtró porque GitHub no acepta archivos de más de 100 MB)
- Indicador: registros notificados por semana epidemiológica de inicio de síntomas
  (datos depurados, año cerrado). Con ellos construimos los registros acumulados C(t).
  Decimos "registros" y no "casos" porque el 45 % son probables (decisión 13).
- Variable independiente: t, semana epidemiológica de inicio de síntomas (semanas)
- Variable dependiente: C(t), registros acumulados de dengue notificados (registros)
- Periodo: semanas 1 a 53 de 2025 (el año epidemiológico 2025 tiene 53 semanas)
- Total: 9.992 registros notificados
- Fecha de descarga: 25 de noviembre de 2026
- Detalles en `datos/FUENTES.md`
- Versión inicial con datos de 2026 en `datos/2026_version_inicial/`

## Modelo
Logística (decisión 14): C(t) = K / (1 + e^(−r(t − t₀))), con K ≈ 9.461 registros,
r ≈ 0,129 semana⁻¹ y t₀ ≈ 20,2 semanas. Error: RMSE 253,7 registros, R² 0,9932.
La comparamos con la Gompertz, que ajusta mejor en todo el año (RMSE 145,9), pero ubica
el máximo crecimiento en la semana 16,2, cuatro semanas antes del pico de los datos.
Intervalo de validez: semanas 1 a 53 de 2025.

## Respuesta
La tasa de cambio de los registros acumulados fue máxima en la semana epidemiológica 20
de 2025. En el modelo, C″(t) = 0 solo en t₀ ≈ 20,2 y cambia de positiva a negativa, así
que C′ es máxima ahí: C′(t₀) = K·r/4 ≈ 305 registros por semana (P5, decisión 16). En los
datos, el mayor aumento semanal fue de 362 registros, entre la semana 20 y la 21. El modelo
suaviza el pico y lo subestima en altura, pero lo ubica en el mismo momento.

## Estructura del repositorio
- `proyecto.ipynb`: cuaderno de Colab con las piezas P1 a P6 y un anexo sobre biomarcadores
- `datos/`: datos crudos, archivo congelado y FUENTES.md
- `modelo/`: celdas y gráficas de los ajustes de P3 (logística y Gompertz)
- `predicciones/`: fotos de las predicciones y derivadas a mano
- `bitacora_decisiones.md`: decisiones del equipo
- `bitacoras_ia/`: una bitácora de IA por integrante
- `visualizacion/`: animación del dengue en Colombia 2025 para la socialización
  (también en https://dengue-en-colombia-2025.vercel.app)
