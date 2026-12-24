\# Progress log



\## Week 1 (20–24 Dec 2026)

\*\*Done\*\*

\- Repo, environment and solo work plan set up; requirements with solo scope; layout v2 design record

\- Data: DMA AIS 13 Mar 2025, Kattegat box → 9,899,359 rows, 1,587 vessels (`extract\_region.py`)

\- Notebook 01: 47% duplicates found; reporting interval analysed; 2 h gap threshold chosen

\- Boundary artefact found (MMSI 219592000, 21.8 h gap, 0.1 km from edge) → 10 km edge rule

\- `clean.py`: 851,380 rows, 1,041 vessels at 1 point/minute (`docs/cleaning\_report.md`)

\- Notebook 02: 67 gap candidates after edge rule (edge rule removed 46%); top 3 all vessels in port

\- Navigation status unreliable: 44.9% of "under way" points are stationary



\*\*Decisions\*\*

\- Gap rule: > 2 h while moving, not within 10 km of region edge; confidence 1 / 2 / 4 h

\- Port/anchorage zones will be learned from clusters of stationary vessels, not from navigation status



\*\*Next (Week 2–3)\*\*

\- Port/anchorage mask with DBSCAN on stationary points → filter gap candidates

\- Loitering detection (stationary outside port/anchorage zones)

