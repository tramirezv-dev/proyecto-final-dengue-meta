# ============================================================
# P3 — Familia 2: modelo de Gompertz   (Sofía)
#   C(t) = K · exp( -b · exp(-c·t) )
#   K: casos (tope al que tiende C)      b: sin unidades (fija dónde arranca la curva)
#   c: 1/semana (qué tan rápido sube)
# ============================================================
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

datos = pd.read_csv("datos/dengue_meta_2025_congelado.csv")
t = datos["semana"].to_numpy(dtype=float)            # semanas
C = datos["casos_acumulados"].to_numpy(dtype=float)  # casos

def gompertz(t, K, b, c):
    return K * np.exp(-b * np.exp(-c * t))

# Valores iniciales para que curve_fit empiece cerca de la solución:
# K ≈ un poco más que el total observado, b y c ≈ curva que sube hacia la mitad del año
p0 = [10000, 3, 0.08]
(K, b, c), cov = curve_fit(gompertz, t, C, p0=p0, maxfev=20000)
err_K, err_b, err_c = np.sqrt(np.diag(cov))           # incertidumbre de cada parámetro

# Error del ajuste (las mismas medidas que la familia 1)
residuos = C - gompertz(t, K, b, c)
RMSE = np.sqrt(np.mean(residuos**2))                  # casos
R2 = 1 - np.sum(residuos**2) / np.sum((C - C.mean())**2)

print(f"K = {K:,.0f} ± {err_K:,.0f} casos")
print(f"b = {b:.3f} ± {err_b:.3f} (sin unidades)")
print(f"c = {c:.4f} ± {err_c:.4f} 1/semana")
print(f"RMSE = {RMSE:.1f} casos    R² = {R2:.4f}")

# Punto de inflexión de la Gompertz: t* = ln(b)/c, donde C(t*) = K/e
t_inf = np.log(b) / c
print(f"Inflexión en t* = {t_inf:.1f} semanas, C(t*) = {K/np.e:,.0f} casos, "
      f"C'(t*) = {K*c/np.e:.0f} casos/semana")

# Gráfica del modelo sobre los datos
tt = np.linspace(1, 53, 300)
plt.figure(figsize=(8, 4.5))
plt.scatter(t, C, s=14, color="black", label="Datos 2025 (Sivigila)")
plt.plot(tt, gompertz(tt, K, b, c), color="tab:orange", label="Gompertz")
plt.axvline(t_inf, ls=":", color="tab:orange")
plt.xlabel("t: semana epidemiológica de inicio de síntomas (semanas)")
plt.ylabel("C(t): casos acumulados (casos)")
plt.title("Dengue en el Meta 2025 — ajuste de Gompertz")
plt.legend(); plt.grid(alpha=0.3); plt.tight_layout(); plt.show()

# Residuos: si el modelo fuera bueno, saldrían alternando sin patrón
plt.figure(figsize=(8, 2.8))
plt.bar(t, residuos, color="tab:orange")
plt.axhline(0, color="black", lw=0.8)
plt.xlabel("semana"); plt.ylabel("dato − modelo (casos)")
plt.title("Residuos de la Gompertz"); plt.tight_layout(); plt.show()
