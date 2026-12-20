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
| Step | Rule | Rows removed | % |
|---|---|---|---|
| 1 | Invalid MMSI | TODO | TODO |
| 2 | Coordinates out of range | TODO | TODO |
| 3 | SOG > 50 kn | TODO | TODO |
| 4 | Exact duplicates | TODO | TODO |
