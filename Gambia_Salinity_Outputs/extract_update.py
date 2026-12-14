"""Phase 3 update: GloFAS and CHIRPS to the end of August 2026. Writes a small CSV. Existing files untouched."""
import sys, json, glob, pathlib
import numpy as np, pandas as pd, xarray as xr, ee, shapely
from shapely.geometry import shape
ROOT = pathlib.Path(sys.argv[1]); OUTD = pathlib.Path(sys.argv[2])
LAT, LON = 13.475, -13.725
log=[]
def P(*a):
    s=" ".join(str(x) for x in a); print(s,flush=True); log.append(s)
gd = ROOT/"glofas_discharge"/"update_2026_to_aug"
ser={}
for f in sorted(gd.glob("*.nc")):
    d = xr.open_dataset(f)
    v = "avg_dis" if "avg_dis" in d else list(d.data_vars)[0]
    tn = "valid_time" if "valid_time" in d.coords else "time"
    lo = LON % 360 if float(d.longitude.max())>180 else LON
    c = d[v].sel(latitude=LAT, longitude=lo, method="nearest")
    assert abs(float(c.latitude)-LAT)<1e-3 and abs(float(c.longitude)-lo)<1e-3
    s = pd.Series(np.asarray(c.values,float).ravel(), index=pd.to_datetime(np.atleast_1d(d[tn].values)))
    ser[f.name]=s
    P(f.name, "var", v, "| stamps", s.index.min().date(), "to", s.index.max().date(), "| n", len(s), "| NaN", int(s.isna().sum()))
cons = ser["glofas_gambia_2026_a.nc"]
inter = pd.concat([v for k,v in ser.items() if "intermediate" in k]).sort_index()
inter = inter[~inter.index.duplicated()]
q = cons.dropna(); qi = inter[inter.index>q.index.max()].dropna()
qq = pd.concat([q,qi]); prod = pd.Series(["consolidated"]*len(q)+["intermediate"]*len(qi), index=qq.index)
qq.index = qq.index-pd.Timedelta(days=1); prod.index = qq.index
P("last consolidated day:", q.index.max().date()-pd.Timedelta(days=1), "| last value before the join:", round(float(q.iloc[-1]),2), "| first intermediate:", round(float(qi.iloc[0]),2))

ee.Initialize(project="gambia-rainfall")
g = ee.Geometry(json.load(open(sys.argv[3]))["geometry"])
col = ee.ImageCollection("UCSB-CHG/CHIRPS/DAILY").filterDate("2026-07-01","2026-09-01")
def f(i):
    v = i.reduceRegion(ee.Reducer.mean(), g, 5566, maxPixels=1e9, bestEffort=False).get("precipitation")
    return ee.Feature(None,{"date":i.date().format("YYYY-MM-dd"),"mm":v})
fs = col.map(f).getInfo()["features"]
r = pd.Series({pd.Timestamp(x["properties"]["date"]):x["properties"]["mm"] for x in fs}).sort_index()
P("GEE CHIRPS days:", len(r), r.index.min().date(), r.index.max().date())
X = pd.DataFrame({"discharge_m3s":qq,"discharge_product":prod,"rain_gee_mm":r}).sort_index(); X.index.name="date"
X = X.loc["2026-04-01":"2026-08-31"]; X.to_csv(OUTD/"drivers_update_2026.csv", float_format="%.6g")
P("rows", len(X)); open(OUTD/"extraction_update_log.txt","w").write("\n".join(log))
