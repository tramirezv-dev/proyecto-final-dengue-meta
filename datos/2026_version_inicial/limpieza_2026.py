"""Construye el archivo congelado a partir del archivo crudo de Sivigila.

Entrada:  datos/sivigila_dengue_meta_2026_semanal.csv  (crudo, semanas 1-46)
Salida:   datos/dengue_meta_2026_congelado.csv         (semanas 1-44 + acumulados)

Uso (desde la raíz del repo):  python datos/limpieza.py
"""
import pandas as pd

CRUDO = "datos/sivigila_dengue_meta_2026_semanal.csv"
CONGELADO = "datos/dengue_meta_2026_congelado.csv"
SEMANA_CORTE = 44  # semanas 45 y 46 incompletas por rezago en la notificación

df = pd.read_csv(CRUDO)

# Controles sobre el crudo
assert df["semana"].is_unique, "hay semanas repetidas"
assert (df["semana"].diff().dropna() == 1).all(), "faltan semanas en la serie"
assert (df["registros"] >= 0).all(), "hay registros negativos"
assert df["registros"].sum() == 20190, "la suma no coincide con el total del tablero"

# Limpieza: cortar en la semana 44 y construir los casos acumulados
df = df[df["semana"] <= SEMANA_CORTE].copy()
df = df.rename(columns={"registros": "casos_semana"})
df["casos_acumulados"] = df["casos_semana"].cumsum()

df.to_csv(CONGELADO, index=False)
print(f"{len(df)} semanas guardadas en {CONGELADO}; acumulado final = {df['casos_acumulados'].iloc[-1]}")
