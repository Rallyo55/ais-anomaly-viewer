# Maritime AIS Anomaly Viewer

Detect and display suspicious vessel behaviour (AIS gaps, loitering, course deviations)
from public AIS data, and let an analyst inspect ranked anomalous voyages on a map.

**Status:** Week 1 (problem framing and setup)

## Team
| Name | Role | Owns |
|---|---|---|
| TODO | Data | Acquisition, cleaning, data dictionary |
| TODO | Analysis | Gap / loiter / deviation detectors, scoring |
| TODO | Viz / UX | Map, timeline, ranked list, usability tests |

## Quick start
```bash
conda env create -f environment.yml
conda activate ais-viewer
python src/check_env.py          # all lines should say OK
```

## Repository layout
```
data/raw/          original AIS CSVs (not committed, too large)
data/processed/    cleaned Parquet files (not committed)
notebooks/         exploration notebooks (01_first_look.ipynb, ...)
src/               reusable code: extraction, cleaning, detection, scoring
app/               Streamlit + pydeck viewer
docs/              requirements, data dictionary, report drafts
```

## Data sources
- Danish Maritime Authority historical AIS (daily CSV files, free download)
  https://www.dma.dk/safety-at-sea/navigational-information/ais-data
- NOAA MarineCadastre AIS (US waters, 1-minute daily files)
  https://marinecadastre.gov/ais

Only public, open data is used. See `docs/requirements.md` → Ethics.

## How to reproduce
1. Download one daily file into `data/raw/` (see Data sources).
2. `python src/extract_region.py data/raw/<file>.csv` → writes `data/processed/region.parquet`
3. Open `notebooks/01_first_look.ipynb`.
