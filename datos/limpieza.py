"""Construye el archivo congelado de 2025 a partir de los microdatos del Meta.

Entrada:  datos/sivigila_microdatos_dengue_2025_meta.csv  (filas del Meta, 69 columnas; lo filtró Nicol)
          datos/dengue_meta_2025_semanal.csv             (conteo semanal de Nicol, para comparar)
Salida:   datos/dengue_meta_2025_congelado.csv           (semana, casos_semana, casos_acumulados)

Uso (desde la raíz del repo):  python datos/limpieza.py
"""
import pandas as pd

MICRODATOS = "datos/sivigila_microdatos_dengue_2025_meta.csv"
SEMANAL_NICOL = "datos/dengue_meta_2025_semanal.csv"
CONGELADO = "datos/dengue_meta_2025_congelado.csv"
N_SEMANAS = 53  # el año epidemiológico 2025 tiene 53 semanas

# Se leen como texto para no alterar códigos con ceros a la izquierda
m = pd.read_csv(MICRODATOS, dtype=str)

# 1. Controles sobre los microdatos filtrados
assert len(m) == 9992, "el número de registros no es 9.992"
assert m["CONSECUTIVE"].is_unique, "hay registros repetidos"
assert (m["COD_EVE"] == "210").all(), "hay registros de otro evento (no dengue 210)"
assert (m["ANO"] == "2025").all(), "hay registros de otro año"
assert (m["COD_DPTO_N"] == "50").all(), "hay registros de otro departamento de notificación"

# 2. Contar casos por semana epidemiológica (de inicio de síntomas)
semana = m["SEMANA"].astype(int)
assert semana.between(1, N_SEMANAS).all(), "hay semanas fuera de 1 a 53"
conteo = semana.value_counts().reindex(range(1, N_SEMANAS + 1), fill_value=0)
assert (conteo > 0).all(), "hay semanas sin registros"

df = pd.DataFrame({"semana": conteo.index, "casos_semana": conteo.values})

# 3. Casos acumulados C(t) = suma de los casos de las semanas 1 a t
df["casos_acumulados"] = df["casos_semana"].cumsum()

# 4. Comparar con el conteo semanal de Nicol
nicol = pd.read_csv(SEMANAL_NICOL)
assert (nicol["registros"].values == df["casos_semana"].values).all(), "no coincide con el conteo de Nicol"
assert df["casos_acumulados"].iloc[-1] == 9992

df.to_csv(CONGELADO, index=False)
print(f"{len(df)} semanas guardadas en {CONGELADO}; C(53) = {df['casos_acumulados'].iloc[-1]}")
