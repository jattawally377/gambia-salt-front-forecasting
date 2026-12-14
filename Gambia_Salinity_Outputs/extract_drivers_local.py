"""Phase 3 local extraction. Reads the laptop driver files and writes one small daily CSV.
No values are changed except: GloFAS dates are moved back one day (see below)."""
import sys, json, glob, pathlib
import numpy as np, pandas as pd, xarray as xr, shapely
from shapely.geometry import shape
ROOT = pathlib.Path(sys.argv[1]); OUTD = pathlib.Path(sys.argv[2])
LAT, LON = 13.475, -13.725            # GloFAS cell, Gouloumbou
log = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); log.append(s)

# GloFAS
parts = []
for f in sorted(glob.glob(str(ROOT/"glofas_discharge"/"glofas_gambia_*.nc"))):
    with xr.open_dataset(f) as d:
        c = d.avg_dis.sel(latitude=LAT, longitude=LON % 360, method="nearest")
        la, lo = float(c.latitude), float(c.longitude)
        assert abs(la-LAT) < 1e-3 and abs(lo-(LON % 360)) < 1e-3, (la, lo)
        parts.append(pd.Series(c.values.astype(float), index=pd.to_datetime(d.valid_time.values)))
q = pd.concat(parts).sort_index()
P("GloFAS files:", len(parts), "| cell lat lon:", round(la,4), round(lo-360,4), "| stamps", q.index.min().date(), "to", q.index.max().date(), "| duplicate stamps:", int(q.index.duplicated().sum()))
q = q[~q.index.duplicated()]
q.index = q.index - pd.Timedelta(days=1)   # stamp is end of the 24 h average, so stamp t describes day t-1
q.name = "discharge_m3s"

# CHIRPS over the Gouloumbou catchment, cosine latitude weighted, cell centres inside the polygon
g = shape(json.load(open(sys.argv[3]))["geometry"])
d = xr.open_dataset(ROOT/"chirps_rainfall"/"chirps_gambia.nc")
lon2, lat2 = np.meshgrid(d.lon.values, d.lat.values)
mask = shapely.contains_xy(g, lon2, lat2)
b = g.bounds
P("basin bounds W S E N:", [round(x,3) for x in b], "| CHIRPS grid lat", float(d.lat.min()), float(d.lat.max()), "lon", float(d.lon.min()), float(d.lon.max()), "| cells in basin:", int(mask.sum()), "of", mask.size)
w = np.where(mask, np.cos(np.deg2rad(lat2)), 0.0)
P("cell area estimate, km2:", round(float((np.cos(np.deg2rad(lat2))*mask).sum()*(0.05*111.32)**2),0))
wx = xr.DataArray(w, dims=("lat","lon"), coords={"lat":d.lat,"lon":d.lon})
pr = d.precip_chirps_mm
rain = (pr*wx).sum(("lat","lon"))/wx.sum()
rain = rain.to_series(); rain.name = "rain_basin_mm"
nanc = int(pr.where(wx>0).isel(time=slice(0,200)).isnull().sum() - (mask.size-mask.sum())*200)
P("CHIRPS days:", len(rain), rain.index.min().date(), "to", rain.index.max().date(), "| NaN in basin cells, first 200 days:", nanc)
bbox = pr.mean(("lat","lon")).to_series(); bbox.name = "rain_bbox_mean_check_mm"

# ERA5-Land, lower estuary box and upstream basin evaporation, wind
e = pd.read_csv(ROOT/"era5_land_gee"/"era5land_lower_estuary_1979_present.csv", parse_dates=["date"]).set_index("date").add_prefix("estuary_")
u = pd.read_csv(ROOT/"era5_land_gee"/"era5land_upstream_basin_1979_present.csv", parse_dates=["date"]).set_index("date").add_prefix("basin_")
wl = pd.concat([pd.read_csv(f, parse_dates=["date"]) for f in sorted(glob.glob(str(ROOT/"era5_land_gee"/"wind_pressure"/"era5land_windpress_lower_estuary_*.csv")))]).set_index("date").sort_index()
P("ERA5-Land estuary:", e.index.min().date(), e.index.max().date(), len(e), "| basin:", len(u), "| wind:", wl.index.min().date(), wl.index.max().date(), len(wl), "dup:", int(wl.index.duplicated().sum()))
t = pd.read_csv(ROOT/"eot20_tide"/"banjul_tide_1979_2026.csv", parse_dates=["date"]).set_index("date")
P("EOT20:", t.index.min().date(), t.index.max().date(), len(t))
m = pd.read_csv(ROOT/"gambia_daily_model_matrix.csv", parse_dates=["date"]).set_index("date")[["discharge_glofas_m3s","discharge_grdc_obs_m3s","rain_chirps_basin_mm"]].add_prefix("old_matrix_")

X = pd.concat([q, rain, bbox, e, u, wl, t[["tidal_range_m","tide_max","tide_min"]], m], axis=1).sort_index()
X = X.loc["1981-01-01":"2026-12-31"]; X.index.name = "date"
X.to_csv(OUTD/"drivers_extracted.csv.gz", compression="gzip", float_format="%.6g")
P("written rows:", len(X), "cols:", X.shape[1])
open(OUTD/"extraction_log.txt","w").write("\n".join(log))
