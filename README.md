# Un brote de dengue en el Meta (2025)

Proyecto final de Cálculo Diferencial 2026-II — Universidad Nacional de Colombia, sede Manizales  
Profesor: Carlos Manuel Orrego Franco · Monitor: Juan Miguel Galeano

## Integrantes
- Sebastián Gutiérrez Rodríguez
- Nicol Vélez Arboleda
- Sofía Hoyos Tabares
- Thomas Ramírez Villa

## Pregunta
¿En qué semana epidemiológica, entre la 1 y la 53 de 2025, fue máxima la tasa de cambio
de los casos acumulados de dengue notificados en el departamento del Meta?

## Datos
- Fuente: Instituto Nacional de Salud (INS), Portal Sivigila — microdatos del evento
  dengue (código 210), año 2025. https://portalsivigila.ins.gov.co/
- Filtro: departamento de notificación = Meta (el archivo original pesa 79 MB y se
  filtró porque GitHub no acepta archivos de más de 100 MB)
- Indicador: casos notificados por semana epidemiológica de inicio de síntomas
  (datos depurados, año cerrado). A partir de ellos construimos los casos acumulados C(t).
- Variable independiente: t, semana epidemiológica de inicio de síntomas (semanas)
- Variable dependiente: C(t), casos acumulados de dengue notificados (casos)
- Periodo: semanas 1 a 53 de 2025 (el año epidemiológico 2025 tiene 53 semanas)
- Total: 9.992 casos notificados
- Fecha de descarga: 25 de noviembre de 2026
- Detalles en `datos/FUENTES.md`
- Versión inicial con datos de 2026 en `datos/2026_version_inicial/`

## Modelo
Pendiente (H2).

## Respuesta
Pendiente (entrega final, 7 de diciembre).

## Estructura del repositorio
- `proyecto.ipynb`: cuaderno de Colab con las piezas P1 a P6
- `datos/`: datos crudos, archivo congelado y FUENTES.md
- `modelo/`: celdas y gráficas de los ajustes de P3 (logística y Gompertz)
- `bitacora_decisiones.md`: decisiones del equipo
- `bitacoras_ia/`: una bitácora de IA por integrante
- `predicciones/`: fotos de las predicciones a mano