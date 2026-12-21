# Layout v2: AIS Anomaly Viewer

*Design decision record, Week 1 Day 2 (21 Dec 2026).*
Inspiration screenshots: `docs/sketches/inspirations/`

## Design principle
**Map-first.** The map fills the screen; every control lives in slim, collapsible panels at the
edges. Analysts spend most of their time looking at tracks, so the map gets the most space.

## Layout
```
┌──┬────────────────────┬──────────────────────────────────┬──┐
│≡ │ AIS Anomaly Viewer │                                  │▣ │ ← toggle anomaly layer
│📋│ [Ranked][Filters]  │                                  │⏱ │ ← show timeline
│🔍│────────────────────│         DARK FULL-SCREEN MAP     │📈│ ← show charts
│🗂│ 1. MMSI 2190… 0.92 │   grey = normal track            │  │
│? │ 2. MMSI 2573… 0.87 │   red = gap  orange = loiter     │＋│
│  │ 3. …               │   ▲ = impossible jump            │－│
│  │   (click → zoom)   │                                  │  │
│  │                    │  ┌ legend ┐            20 km ━━  │  │
├──┴────────────────────┴──────────────────────────────────┴──┤
│ TIMELINE (selected vessel): ▬▬gap▬▬     ▬loiter▬     ▲      │ ← collapsible
└──────────────────────────────────────────────────────────────┘
```

## Design rationale
| Element | Inspired by | Why |
|---|---|---|
| Dark full-screen basemap | kepler.gl (`kepler_map.png`) | Bright anomaly colours stand out against a dark, low-detail base; maximises map area |
| Collapsible side panel with tabs | kepler.gl (`kepler_panel.png`) | Ranked list and filters stay one click away but can be hidden to focus on the map |
| Icon rail for navigation | Global Fishing Watch (`gfw_rail.png`) | Thin, always visible, takes almost no space |
| Vertical toolbar with tooltips | kepler.gl (`kepler_toolbar.png`) | Map-view toggles near the map; tooltips explain icons without cluttering |
| Collapsible timeline at bottom | GFW timebar | Time is horizontal by convention; bottom placement keeps the map tall |
| Shape + colour per anomaly type | Visualization guidance (colour-blind safety) | Colour is never the only cue |
| Legend + scale bar on map | kepler.gl | Readers need units and colour meaning without leaving the map |

## Implementation mapping (Streamlit + pydeck)
| Design element | Implementation | Status |
|---|---|---|
| Dark basemap, wide map | `pydeck` `map_style="dark"`, `st.set_page_config(layout="wide")` | Core |
| Collapsible panel with tabs | `st.sidebar` + `st.tabs(["Ranked", "Filters", "Layers"])` | Core |
| Right toolbar toggles | Narrow `st.columns` with `st.toggle` controls beside the map | Core (simplified) |
| Collapsible timeline | `st.expander("Timeline")` with a Plotly chart | Core |
| Legend | Small HTML/markdown block over or beside the map | Core |
| Icon rail | Not native in Streamlit; covered by sidebar tabs | Future work |

## Colour plan (to validate in Week 8)
- Normal track: grey
- AIS gap: red-family, dashed segment
- Loitering: orange-family, circle marker
- Impossible jump: purple-family, triangle marker
- Anomaly score: perceptually uniform scale (viridis/cividis)
- Check all with a colour-blindness simulator (Chrome DevTools → Rendering → Emulate vision deficiencies)
