# Can we actually build it? Data-feasibility audit

*2026-06-03. Three open-data scouting agents. Verdict: **yes — a credible research POC is buildable on fully open data**, via two paths. A production insurer model still needs a proprietary book. The pleasant surprise: a crash-data-direct path bypasses insurer claims entirely and is methodologically cleaner.*

---

## BeMTPL97 — verified

Confirmed from the official CASdatasets reference (`dutangc.github.io/CASdatasets/reference/beMTPL97.html`): **163,212 policies, 18 variables**, including claim **frequency** (`nclaims`, `expo`) **and severity** (`amount`, `average`), and three geographic fields:
- `postcode` — policyholder postal code (Belgian 4-digit system; ~583 distinct in-sample)
- `long`, `lat` — **municipality-centroid coordinates**

So BeMTPL97 carries **postcode / municipality-centroid** geography — fine enough to spatially join to OSM, but **not street-level** (infrastructure varies *within* a postcode). *Caveat:* the cleaned `maidrr` version coarsens `postcode` to a 2-digit prefix (~100 zones) — use the raw CASdatasets version for full resolution. Install (not on CRAN): `install.packages("CASdatasets", repos="https://dutangc.perso.math.cnrs.fr/RRepository/pub/", type="source")` or `devtools::install_github("dutangc/CASdatasets")`. License GPL-2/3; data source "unknown insurer."

---

## Two viable build paths

### Path A — insurance-calibrated (claims × infrastructure)
Demonstrates the **premium translation** on real insurance experience. Limitation: geography is postcode/ZIP (coarse for street-level infra), and **no cyclist-involvement flag** (model total frequency, lean on the CMF anchor for the cyclist interpretation).

Best open datasets (beyond BeMTPL97):

| Dataset | Country | Geo resolution | Claim vars | Open? | POC fit |
|---|---|---|---|---|---|
| **La Mobilière** (Figshare, *Sci Data* 2022) | Switzerland | **Postcode + municipality** (~2,095 units), 2008–2019 | freq + severity | ✅ CC BY 4.0 | **High** — finest genuinely-open European set w/ severity |
| **California DOI Frequency & Severity Bands Manual (4th ed.)** | US (CA) | **5-digit ZIP** | freq + severity, 6 coverages | ✅ public-domain Excel | **High** — but aggregate table, CA only, 2017–22 |
| **BeMTPL97** | Belgium | postcode + muni-centroid | freq + severity | ✅ via R pkg | Medium-High — the Alfonso base |
| **pg17trainpol** (CASdatasets pricinggame) | France | **INSEE commune** (~18k) | freq + severity | ✅ via R pkg | Medium-High |
| **Spanish portfolio** (OpenICPSR 193182) | Spain | likely municipality (unconfirmed) | full claims | ✅ free w/ registration | Medium — verify geo |
| **SERFF filed territory relativities** | US (all states) | ZIP-level per filing | *relativities* (not raw claims) | ◑ filing-by-filing scrape | Alt path — regress filed relativities on infra |
| freMTPL2 (Kaggle/OpenML) | France | Region (21) / Area (6) | freq + severity | ✅ | **Low** — too coarse |

### Path B — crash-data-direct (the smarter POC) ⭐
Skip insurer data entirely: **geocoded crash counts × infrastructure → KABCO crash-cost monetization → expected-loss relativity**, validated by a **before/after natural experiment** on lane installs. Gives **street-level precision, a real cyclist flag, and a clean causal design** — methodologically superior for *demonstrating the infrastructure effect*. (You then borrow Path A only to show the premium-space translation.)

**Toronto = the single best testbed:**
- **Toronto Cyclist KSI** (Toronto Police open data) — lat/long points, already cyclist-only.
- **Toronto Bikeways** (open.toronto.ca CKAN) — the *only* jurisdiction with a confirmed `INSTALLED` **year field** → clean before/after.
- Signal pre-validated: Ling & Cherry's **−38% (IRR 0.62)** is *this city's* cycle tracks. The `CityofToronto/vz_challenge` GitHub repo already links the crash + bikeway layers.

Runner-up testbeds: **NYC** (11+ yrs collisions, automated bike counters solve the denominator, but install dates need scraping from the Transportation Alternatives tracker); **UK STATS19** (national, 1979–2024, ~10 m precision, cyclist-flagged, `stats19` R package).

**Exposure (denominator):** NYC automated counters; ACS table B08006 bike-commute share (control); Strava Metro (academic access, relative volumes).

**Crash unit costs (monetization):** Blincoe et al. 2023 (NHTSA **DOT HS 813 403**, 2019 USD — \$11.3M comprehensive per fatality; KABCO unit costs in Appendix D / Table D-1); FHWA *Crash Costs for Highway Safety Analysis* + the **Oct-2025 fact sheet update**.

---

## Recommended build

**Core = Path B in Toronto.** Cleanest causal design, street-level, cyclist-flagged, signal already validated, infra-timeline confirmed. Pipeline:
1. Spatial-join Cyclist KSI points to road segments; tag each segment's protected-lane status + `INSTALLED` year (+ OSM disaggregated features, density controls).
2. Poisson/NB (or EB before-after) frequency model with a treatment indicator for protected-lane installation; CMF (0.44 / IRR 0.62) as informative prior.
3. Weight outcomes by KABCO comprehensive costs → expected-loss reduction per segment.
4. **Backtest:** does predicted relativity change match the *realized* before/after loss change at installed segments? (This is the step that turns prediction into defensible pricing.)
5. Convert to a territory relativity (§ report-4).

**Cross-check = Path A on La Mobilière or California ZIP** — show the premium-space translation lands on real insurance experience at postcode/ZIP grain.

## Melbourne / Victoria as a testbed (Barry's backyard)

Checked against the live portals. Verdict: **two of three legs are excellent; the install-date timeline is the one gap — but it's recoverable.**

| Leg | Status | Detail |
|---|---|---|
| **Crash data** | ✅ **Excellent (matches/beats Toronto)** | *Victoria Road Crash Data* (DataVic / DTP, CC BY 4.0): Node table has `LATITUDE`/`LONGITUDE`; Accident table has a **`BICYCLIST`** count field + `SEVERITY`; 2012–present, monthly. ~18,425 cyclist crashes 2012–25. |
| **Exposure** | ✅ Good | DTP *Bicycle Volume and Speed* — 50+ permanent counters 2015–2025 (caveat: "currently not being updated"); *Super Tuesday* annual commuter count (geocoded); Strava Metro (Melbourne coverage). |
| **Bikeways install dates** | ❌ **The gap** | **No** Victorian bikeways layer has a temporal field. DTP *Bicycle Infrastructure Network* (8 fields: `OsmID`, `InfraType`, `Name`, `HwyType`, `Width`, `AdjFeatures`, `DirRelToWay`, `DirCardinal`) is current-state only; City of Melbourne layers and the Principal Bicycle Network likewise. This is exactly what Toronto's `INSTALLED` field gives and Melbourne doesn't. |

**Recovering the "tracking" (two workarounds):**
1. **The COVID pop-up→protected rollout (2020–2022)** — a *sharp, dated* natural experiment, arguably cleaner than a slow rollout. ~16 km across ~8–10 named corridors with month-level install dates in City of Melbourne / Bicycle Network records: Drummond St (Jul 2020), Exhibition St (Oct 2020), William St, La Trobe St, Peel St, Rathdowne St, Abbotsford St (by Dec 2021), Albert St (FY22-23), etc. Small-N but clean treatment timing.
2. **OSM history via the ohsome API** — the DTP dataset carries `OsmID`, so you can query when each way first got its `cycleway`/`protected_lane` tag → approximate install date. Noisy (mapping lag) but workable for the 2020+ cohort; unreliable for pre-2020 bulk imports.

**Melbourne verdict:** feasible — but as a **small-N quasi-experiment on the 2020–22 protected-lane cohort** (build the install timeline from documented dates ± OSM history), not the full-city continuous-treatment design Toronto's native `INSTALLED` field permits. Crash + exposure data are genuinely first-rate. Cleanest plan: **Toronto as the primary testbed** (turnkey), **Melbourne as the local replication / blog angle** on the pop-up cohort.

## Honest limits (unchanged)
- Insurance datasets are postcode/ZIP-level → ecological join; no cyclist flag → CMF-anchor reliance.
- Crash-direct path solves both but is "expected loss," not realized premiums — hence the Path-A cross-check.
- Cyclist exposure denominator stays imperfect (counts sparse) — control density, use counters/ACS where available.
- Still a **research demonstrator**, not a deployable insurer model (needs a real book + cyclist claim narratives).

**Bottom line:** every input for a credible POC is open and in hand. Toronto gives a clean natural experiment to prove the infrastructure→expected-loss link; La Mobilière/California give the premium-space translation. Nobody has assembled these into the premium step — which is exactly the gap reports 1–4 documented.
