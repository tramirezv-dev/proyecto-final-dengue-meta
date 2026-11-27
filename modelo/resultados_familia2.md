# P3 — Familia 2: Gompertz (Sofía)

Datos: `datos/dengue_meta_2025_congelado.csv`, C(t) para t = 1, …, 53.
Código: `celda_familia2_gompertz.py` (se pega como una celda en `proyecto.ipynb`, después de P2).

## Modelo

C(t) = K · exp(−b · e^(−c·t))

| Parámetro | Valor | Unidades | Qué significa |
|---|---|---|---|
| K | 10.124 ± 85 | casos | Tope al que tiende C(t) |
| b | 3,585 ± 0,084 | sin unidades | Desplaza la curva: fija cuántos casos hay al principio |
| c | 0,0788 ± 0,0017 | 1/semana | Rapidez del crecimiento |

## Error del ajuste

| Medida | Gompertz |
|---|---|
| RMSE | 145,9 casos |
| R² | 0,9978 |

**Para comparar con la familia 1 hay que usar las mismas medidas (RMSE y R²) sobre los mismos 53 datos.** Como referencia, ajustando la logística K/(1+e^(−r(t−t₀))) con los mismos datos me dio RMSE = 253,7 casos y R² = 0,9932; Thomas puede usarlo para revisar su resultado.

## Punto de inflexión (donde C′ es máxima)

En la Gompertz la inflexión está en t* = ln(b)/c, con C(t*) = K/e:

- t* = **16,2 semanas**, C(t*) ≈ 3.724 casos, C′(t*) ≈ 293 casos/semana.

## Cosas para discutir en la decisión del modelo

1. **La Gompertz tiene menor error, pero pone la máxima tasa en la semana 16, y en los datos el pico de casos semanales está en las semanas 20–21 (361 y 362).** La logística, con más error, pone su inflexión en la semana 20,2. Como nuestra pregunta es justo en qué semana la tasa fue máxima, el error solo no basta para escoger: hay que mirar qué modelo responde mejor la pregunta.
2. **Los residuos tienen patrón** (ver `gompertz_residuos.png`): bloques seguidos positivos y negativos, no alternan al azar. Ninguna de las dos familias captura del todo la forma del brote.
3. **Al final (semanas 49–53) el modelo se queda por debajo de los datos y la diferencia crece** (hasta 411 casos en la semana 53). Es lo que advertía la decisión 12: después del brote C(t) sigue subiendo casi en línea recta por el dengue endémico, y la Gompertz se aplana hacia K = 10.124, que es apenas un poco más que los 9.992 casos ya observados. Esto va en el intervalo de validez y en P6.
