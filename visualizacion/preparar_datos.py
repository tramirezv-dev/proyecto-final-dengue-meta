"""Prepara los datos de la animación del dengue en Colombia (2025).

Entradas (no se suben al repositorio por su tamaño):
  - Datos_2025_210.xlsx: microdatos de dengue 2025 del Portal Sivigila (INS), 78.631.203 bytes.
  - PPED-AreaDep-2018-2050_VP.xlsx: proyecciones de población departamental del DANE (actualización 2025).
  - co_2018_MGN_DPTO_POLITICO.geojson: límites departamentales del Marco Geoestadístico Nacional 2018 (DANE).

Salidas:
  - deptos.json: límites simplificados para el navegador.
  - datos_mapa.json: registros por departamento y semana (ocurrencia, residencia y notificación).
  - registros_por_departamento_semana.csv: la misma tabla en formato largo, para revisarla.
  - bio.json: por departamento, registros según días entre inicio de síntomas y consulta (0 a 15+),
    confirmados por laboratorio y hospitalizados (sección de biomarcadores).

Uso: python preparar_datos.py Datos_2025_210.xlsx PPED-AreaDep-2018-2050_VP.xlsx co_2018_MGN_DPTO_POLITICO.geojson
Requiere pandas, python-calamine y shapely.
"""
import json
import sys

import pandas as pd
from shapely.geometry import MultiPolygon, mapping, shape
from shapely.geometry.polygon import orient

xlsx_ins, xlsx_dane, geojson = sys.argv[1:4]


def redondear(c, n):
    if isinstance(c[0], (int, float)):
        return [round(c[0], n), round(c[1], n)]
    return [redondear(x, n) for x in c]


# 1. Límites departamentales. D3 necesita el anillo exterior en sentido horario.
g = json.load(open(geojson, encoding="utf-8"))
feats = []
for f in g["features"]:
    cod = f["properties"]["DPTO_CCDGO"]
    s = shape(f["geometry"])
    if cod == "88":  # San Andrés: islas pequeñas, casi sin simplificar
        s = s.simplify(0.0008, preserve_topology=True)
        polys = s.geoms if s.geom_type == "MultiPolygon" else [s]
        s = MultiPolygon(sorted([orient(p, -1.0) for p in polys], key=lambda p: -p.area)[:2])
        n = 4
    else:
        s = s.simplify(0.012, preserve_topology=True)
        s = orient(s, -1.0) if s.geom_type == "Polygon" else MultiPolygon(
            [orient(p, -1.0) for p in s.geoms if p.area > 1e-5])
        n = 3
    c = (s.geoms[0] if s.geom_type == "MultiPolygon" and cod == "88" else s).representative_point()
    feats.append({"type": "Feature",
                  "properties": {"id": cod, "n": f["properties"]["DPTO_CNMBR"], "c": [round(c.x, n), round(c.y, n)]},
                  "geometry": {"type": s.geom_type, "coordinates": redondear(mapping(s)["coordinates"], n)}})
json.dump({"type": "FeatureCollection", "features": feats}, open("deptos.json", "w", encoding="utf-8"),
          separators=(",", ":"), ensure_ascii=False)
ids = [f["properties"]["id"] for f in feats]

# 2. Población 2025 por departamento (DANE, total del departamento)
p = pd.read_excel(xlsx_dane, sheet_name="PobDepartamentalxÁrea", header=7, dtype={"DP": str})
p = p[(p["AÑO"] == 2025) & (p["ÁREA GEOGRÁFICA"] == "Total")]
pob = {r.DP.zfill(2): int(r.TOTAL) for r in p.itertuples()}

# 3. Microdatos del INS. Cada celda viene como ="valor": se quitan el =" y la comilla final.
d = pd.read_excel(xlsx_ins, engine="calamine", dtype=str)
d = d.apply(lambda s: s.str.replace(r'^="?', "", regex=True).str.replace(r'"$', "", regex=True))
assert len(d) == 120_564, "El archivo no tiene los 120.564 registros esperados"
d["sem"] = d["SEMANA"].astype(int)
d["conf"] = d["nom_est_f_caso"].str.startswith("Confirmado")

out = {"semanas": 53, "deptos": ids, "pob": [pob[i] for i in ids], "geo": {}}
largo = []
for k, col in [("O", "COD_DPTO_O"), ("R", "COD_DPTO_R"), ("N", "COD_DPTO_N")]:
    c = d[col].str.zfill(2)
    tot = pd.crosstab(c, d["sem"]).reindex(index=ids, columns=range(1, 54), fill_value=0)
    cf = pd.crosstab(c[d.conf], d.loc[d.conf, "sem"]).reindex(index=ids, columns=range(1, 54), fill_value=0)
    fuera = c[~c.isin(ids)].value_counts().to_dict()  # 01 = exterior
    out["geo"][k] = {"t": tot.values.tolist(), "c": cf.values.tolist(), "fuera": int(sum(fuera.values())),
                     "fuera_det": fuera}
    for dep in ids:
        for s in range(1, 54):
            largo.append({"segun": {"O": "ocurrencia", "R": "residencia", "N": "notificacion"}[k],
                          "cod_dpto": dep, "semana": s, "registros": int(tot.loc[dep, s]),
                          "confirmados": int(cf.loc[dep, s])})
out["nac"] = d.groupby("sem").size().reindex(range(1, 54), fill_value=0).tolist()
out["nac_conf"] = d[d.conf].groupby("sem").size().reindex(range(1, 54), fill_value=0).tolist()
out["total"] = len(d)
out["clasif"] = d["nom_est_f_caso"].value_counts().to_dict()

# Control: el Meta por notificación debe dar lo mismo que el proyecto
meta_n = sum(out["geo"]["N"]["t"][ids.index("50")])
assert meta_n == 9_992, meta_n

json.dump(out, open("datos_mapa.json", "w", encoding="utf-8"), separators=(",", ":"), ensure_ascii=False)
pd.DataFrame(largo).to_csv("registros_por_departamento_semana.csv", index=False)
# 4. Biomarcadores: días entre inicio de síntomas (INI_SIN) y consulta (FEC_CON)
fi = pd.to_datetime(d["INI_SIN"].str.split(" ").str[0], format="%d/%m/%Y")
fc = pd.to_datetime(d["FEC_CON"].str.split(" ").str[0], format="%d/%m/%Y")
d["dd"] = (fc - fi).dt.days.clip(0, 15)  # 15 = 15 días o más
d["lab"] = d["nom_est_f_caso"] == "Confirmado por laboratorio"
d["hos"] = d["PAC_HOS"] == "1"  # 1 = hospitalizado
bio = {}
for k, col in [("O", "COD_DPTO_O"), ("R", "COD_DPTO_R"), ("N", "COD_DPTO_N")]:
    c = d[col].str.zfill(2)
    bio[k] = {"dias": pd.crosstab(c, d["dd"]).reindex(index=ids, columns=range(16), fill_value=0).values.tolist(),
              "lab": d[d.lab].groupby(c[d.lab]).size().reindex(ids, fill_value=0).tolist(),
              "hos": d[d.hos].groupby(c[d.hos]).size().reindex(ids, fill_value=0).tolist()}
bio["nac"] = {"dias": d["dd"].value_counts().reindex(range(16), fill_value=0).tolist(),
              "lab": int(d.lab.sum()), "hos": int(d.hos.sum())}
json.dump(bio, open("bio.json", "w", encoding="utf-8"), separators=(",", ":"))

print("Listo:", len(d), "registros; Meta por notificación =", meta_n)
