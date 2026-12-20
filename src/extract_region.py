"""Cut one big daily AIS CSV down to a region and save it as Parquet.

The daily Danish files are ~1.5-1.8 GB, so we read them in chunks instead of all at once.

Usage:
    python src/extract_region.py data/raw/aisdk-2025-06-01.csv
    python src/extract_region.py data/raw/aisdk-2025-06-01.csv --bbox 9 55 13 58
"""
import argparse
from pathlib import Path

import pandas as pd

# Column names differ between sources; map both to one standard set.
RENAME = {
    # Danish Maritime Authority
    "# Timestamp": "time", "Timestamp": "time", "MMSI": "mmsi",
    "Latitude": "lat", "Longitude": "lon", "SOG": "sog", "COG": "cog",
    "Heading": "heading", "Ship type": "ship_type", "Navigational status": "nav_status",
    "Type of mobile": "mobile_type", "Name": "name",
    # NOAA MarineCadastre
    "BaseDateTime": "time", "LAT": "lat", "LON": "lon",
    "VesselType": "ship_type", "Status": "nav_status", "VesselName": "name",
    "TransceiverClass": "mobile_type",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", type=Path)
    ap.add_argument("--bbox", nargs=4, type=float, default=[9.0, 55.0, 13.0, 58.0],
                    metavar=("MIN_LON", "MIN_LAT", "MAX_LON", "MAX_LAT"),
                    help="default: Kattegat / Danish straits")
    ap.add_argument("--out", type=Path, default=Path("data/processed/region.parquet"))
    args = ap.parse_args()
    min_lon, min_lat, max_lon, max_lat = args.bbox

    kept, total = [], 0
    for i, chunk in enumerate(pd.read_csv(args.csv, chunksize=1_000_000, low_memory=False)):
        chunk = chunk.rename(columns=RENAME)
        total += len(chunk)
        chunk = chunk[chunk.lon.between(min_lon, max_lon) & chunk.lat.between(min_lat, max_lat)]
        kept.append(chunk)
        print(f"chunk {i + 1}: read {total:,} rows so far, kept {sum(map(len, kept)):,}")

    df = pd.concat(kept, ignore_index=True)
    df["time"] = pd.to_datetime(df["time"], dayfirst=True, errors="coerce")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(args.out, index=False)
    print(f"\nSaved {len(df):,} rows ({df.mmsi.nunique():,} vessels) -> {args.out}")


if __name__ == "__main__":
    main()
