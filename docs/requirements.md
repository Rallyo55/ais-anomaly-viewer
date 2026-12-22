# Requirements: Maritime AIS Anomaly Viewer

*Phase 1: problem framing and user requirements. Draft v0.1, Week 1.*

## 1. Problem
Busy sea areas have hundreds of vessels at any moment. An analyst cannot inspect every track,
so suspicious behaviour (a ship switching off its transponder, waiting at sea for hours,
or leaving normal shipping lanes) goes unnoticed. This tool finds those voyages automatically,
ranks them, and shows *why* each one was flagged.

## 2. Target users
**Primary: maritime analyst** (coast guard, port authority, maritime researcher)
- Reviews a region's traffic once a day or once a shift
- Knows ships and sea areas, but is not a data scientist
- Needs to decide quickly which vessels deserve a closer look

**Secondary: student or researcher** exploring vessel behaviour patterns.

## 3. User stories
| ID | As a... | I want to... | So that... | Priority |
|---|---|---|---|---|
| US1 | analyst | see a ranked list of the most anomalous voyages | I start with the most suspicious ones | Must |
| US2 | analyst | click a vessel and see its track on a map with anomalies highlighted | I see where it happened | Must |
| US3 | analyst | see a timeline of each vessel's anomaly events | I understand the order of events | Must |
| US4 | analyst | see which rule flagged the vessel and how confident it is | I can judge if it's a false alarm | Must |
| US5 | analyst | filter by anomaly type, vessel type, time window and score | I focus on what matters to me | Should |
| US6 | analyst | see hotspots where ships often go dark or loiter | I spot risky areas | Should |
| US7 | analyst | export the flagged list | I can share it in a report | Could |

## 4. Questions the tool must answer → planned view
| # | Question | View |
|---|---|---|
| Q1 | Which voyages are most anomalous? | Ranked table with score |
| Q2 | Where did each anomaly happen? | Map: tracks + red anomaly segments |
| Q3 | When did it happen, and in what order? | Per-vessel timeline |
| Q4 | How sure are we? | Confidence badge + dashed low-confidence segments |
| Q5 | Where do anomalies cluster? | Hotspot / heatmap layer |

## 5. Anomaly definitions (first draft; thresholds tuned in Week 1 EDA)
| Anomaly | Rule (v0) | Notes |
|---|---|---|
| AIS gap | No message for > **2 h** while moving (SOG > 1 kn before the gap), not in port, and **not within 10 km of the region edge** just before or after the gap. Confidence: high > 4 h, medium > 2 h, low > 1 h | From Day 3 EDA: 99.9% of gaps < 5 min; 2 h flags 86 gaps / 62 vessels before cleaning. Longest gap (MMSI 219592000, 21.8 h) was a boundary artefact (0.1 km from edge) |
| Loitering | SOG < 2 kn within ~500 m for > **TODO** h, away from ports/anchorages | DBSCAN on slow points |
| Course deviation | Heading change > **TODO**° in < **TODO** min, or long time outside normal lanes | Lanes learned via DBSCAN |
| Impossible jump (bonus) | Implied speed between points > 50 kn | Possible spoofing |

## 5a. Scope (solo project)
This project is done by one person in parallel with a second project, so the guidance's
2–3 person scope is reduced. Core items are committed; stretch items are done only if time allows
and are otherwise listed as future work in the report.

| | Core (committed) | Stretch (if time allows) | Future work |
|---|---|---|---|
| Data | One region (Kattegat box), one day of Danish AIS, Class A vessels | A 2nd day or a NOAA region for comparison | Multi-week data, streaming |
| Detection | AIS gaps, loitering (DBSCAN), impossible jumps | Course deviation via learned lanes | ML-based anomaly models |
| Scoring | Weighted score + ranking, 3 threshold settings for confidence | Sensitivity analysis plot | Learned weights |
| Viewer | Ranked list → map (tracks + anomaly segments) → per-vessel timeline, filters | Hotspot heatmap layer, animated TripsLayer | Export, multi-user |
| Evaluation | Injected synthetic anomalies (precision/recall), 5 users + SUS, load-time test | Comparison of DBSCAN parameters | Field validation with experts |

User stories US1–US5 are core; US6 is stretch; US7 is future work.

## 6. Non-functional requirements
- **Performance:** handles one full day of regional data (millions of rows); map stays responsive.
- **Accessibility:** colour-blind-safe palette (Okabe–Ito) + different marker shapes per anomaly type.
- **Reproducibility:** whole pipeline runs from a fresh clone with documented commands.
- **Usability:** tested with at least 5 users (tasks + SUS questionnaire).

## 7. Out of scope
- Real-time streaming or live tracking
- Identifying or accusing specific vessels of crimes
- Any classified, sensitive or non-public data

## 8. Ethics
Only open public AIS data (Danish Maritime Authority, NOAA MarineCadastre). "Anomalous" means
"statistically unusual", **not** "guilty": fishing boats, pilot boats and research vessels
often loiter for normal reasons. The UI and report will state this clearly.

## 9. Open questions (answer by end of Week 1)
- [x] Which date and region? 13 March 2025 (Thursday), Danish Maritime Authority, Kattegat box (lon 9–13, lat 55–58): 9,899,359 rows, 1,587 vessels
- [x] Which vessel types? Class A only (larger commercial vessels; Class B is mostly leisure boats)
- [ ] Who are the 5 usability-test users? TODO (classmates briefed on the analyst role)
- [x] Team: solo project. All roles (data, analysis, viz, evaluation) done by one person.
