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
| AIS gap | No message for > **TODO** h while moving before and after, not in port | Pick threshold from the gap histogram |
| Loitering | SOG < 2 kn within ~500 m for > **TODO** h, away from ports/anchorages | DBSCAN on slow points |
| Course deviation | Heading change > **TODO**° in < **TODO** min, or long time outside normal lanes | Lanes learned via DBSCAN |
| Impossible jump (bonus) | Implied speed between points > 50 kn | Possible spoofing |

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
- [ ] Which date(s) and region do we use? (default: one Danish daily file, Kattegat box)
- [ ] Which vessel types do we include? (default: Class A only)
- [ ] Who are our 5 usability-test users?
