"""Day 1 check: confirms every library the project needs is installed.

Run:  python src/check_env.py
"""
import importlib
import sys

PACKAGES = [
    "pandas", "pyarrow", "geopandas", "shapely", "sklearn",
    "movingpandas", "plotly", "streamlit", "pydeck",
]

print(f"Python {sys.version.split()[0]}")
failed = []
for name in PACKAGES:
    try:
        mod = importlib.import_module(name)
        print(f"  OK    {name:<13} {getattr(mod, '__version__', '')}")
    except Exception as e:  # noqa: BLE001
        print(f"  FAIL  {name:<13} {e}")
        failed.append(name)

if failed:
    print(f"\nMissing: {', '.join(failed)}  ->  pip install {' '.join(failed)}")
    sys.exit(1)

# tiny smoke test: build one trajectory with MovingPandas
import pandas as pd
import geopandas as gpd
import movingpandas as mpd

df = pd.DataFrame({
    "t": pd.date_range("2025-01-01", periods=4, freq="5min"),
    "lon": [10.0, 10.01, 10.02, 10.03],
    "lat": [56.0, 56.0, 56.01, 56.01],
    "mmsi": [219000001] * 4,
})
gdf = gpd.GeoDataFrame(df, geometry=gpd.points_from_xy(df.lon, df.lat), crs="EPSG:4326")
traj = mpd.Trajectory(gdf, traj_id="mmsi", t="t")
print(f"\nSmoke test OK: trajectory length {traj.get_length():.0f} m")
print("Environment ready.")
