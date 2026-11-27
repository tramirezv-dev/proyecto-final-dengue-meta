# P3 — Familia 1: logística (Thomas) y comparación

Datos: `datos/dengue_meta_2025_congelado.csv`, C(t) para t = 1, …, 53.
Código: sección P3 de `proyecto.ipynb`.

## Modelo

C(t) = K / (1 + e^(−r(t − t₀)))

| Parámetro | Valor | Unidades | Qué significa |
|---|---|---|---|
| K | 9.461 ± 95 | registros | Tope al que tiende C(t) |
| r | 0,1289 ± 0,0041 | 1/semana | Rapidez del crecimiento |
| t₀ | 20,22 ± 0,29 | semanas | Semana del punto de inflexión, C(t₀) = K/2 |

Inflexión: t₀ = 20,2 semanas, C(t₀) ≈ 4.730 registros, C′(t₀) = Kr/4 ≈ 305 registros/semana.

## Comparación con la Gompertz (mismos 53 datos)

| Familia | RMSE (registros) | R² | K (registros) | Semana de C′ máxima | C′ máxima (registros/semana) | C(53) modelo − dato |
|---|---|---|---|---|---|---|
| Logística | 253,7 | 0,9932 | 9.461 | 20,2 | 305 | −668 |
| Gompertz | 145,9 | 0,9978 | 10.124 | 16,2 | 293 | −411 |

En los datos, la semana con más registros es la 21 (362), seguida de la 20 (361).

Gráficas: `comparacion_modelos.png`, `logistica_ajuste.png`, `logistica_residuos.png`.

La elección del modelo la decide el equipo (celda pendiente al final de P3 en el cuaderno).
