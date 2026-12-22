# Data Dictionary: Maritime AIS Anomaly Viewer

*Fill this in during Week 1 EDA and Week 2 cleaning. One row per column.*

## Raw → standard columns (after `src/extract_region.py`)
| Standard name | Danish column | NOAA column | Type | Unit | Valid range | Description |
|---|---|---|---|---|---|---|
| time | # Timestamp | BaseDateTime | datetime | UTC | in file's date | Time the message was received |
| mmsi | MMSI | MMSI | int | — | 9 digits (100000000–999999999) | Vessel identifier |
| lat | Latitude | LAT | float | degrees | -90 to 90 | Latitude |
| lon | Longitude | LON | float | degrees | -180 to 180 | Longitude |
| sog | SOG | SOG | float | knots | 0–50 (realistic) | Speed over ground |
| cog | COG | COG | float | degrees | 0–360 | Course over ground |
| heading | Heading | Heading | float | degrees | 0–359 (511 = unknown) | Bow direction |
| ship_type | Ship type | VesselType | str/int | — | — | Cargo, tanker, fishing, ... |
| nav_status | Navigational status | Status | str/int | — | — | Underway, at anchor, moored, ... |
| mobile_type | Type of mobile | TransceiverClass | str | — | Class A / B | Transponder class |
| name | Name | VesselName | str | — | — | Vessel name |

## Derived columns (added in later weeks)
| Name | Type | Unit | How it's computed |
|---|---|---|---|
| dt_prev | float | minutes | Time since previous message of the same vessel |
| gap_flag | bool | — | TODO |
| loiter_flag | bool | — | TODO |
| anomaly_score | float | 0–1 | TODO |

## Cleaning log
Source: `data/processed/region.parquet` (13 Mar 2025, Kattegat box): **9,899,359 rows, 1,587 vessels**.
Counts below come from `notebooks/01_first_look.ipynb` and **overlap** (one row can fail several checks).
Exact sequential counts will come from `src/clean.py` (Week 2).

| Step | Rule | Rows flagged | % | Action |
|---|---|---|---|---|
| 1 | Exact duplicate rows (same message received more than once) | 4,691,986 | 47.40 | Drop |
| 2 | Invalid MMSI (not 9 digits: base stations, navigation aids) | 623,019 | 6.29 | Drop |
| 3 | SOG missing | 695,567 | 7.03 | Drop |
| 4 | Not Class A (Class B leisure boats + non-ships) | 1,036,755 | 10.47 | Drop |
| 5 | SOG > 50 kn (unrealistic) | 33,104 | 0.33 | Drop |
| — | Heading = 511 / missing (unknown) | 2,051,818 | 20.73 | Keep (COG used instead) |
| — | Time missing | 0 | 0.00 | — |
| — | COG outside 0–360 | 0 | 0.00 | — |

## Reporting behaviour (from Day 3 EDA, Class A)
- Median interval between messages: 2 s (lowered by duplicates); 99th percentile 164 s; 99.9th percentile 287 s
- Peaks at ~180 s and ~360 s: anchored/moored ships report every 3 minutes (AIS standard behaviour)
- Gaps while moving (SOG > 1 kn before gap): > 1 h: 130 gaps / 79 vessels; > 2 h: 86 / 62; > 4 h: 47 / 43
