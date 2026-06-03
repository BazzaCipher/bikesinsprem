# Toronto cycling-infrastructure → crash-risk POC

Proof-of-concept for the bridge design in `../report-4-bridge-design.md`: use the
before/after "delta" enabled by the Toronto Cycling Network's `INSTALLED` year
field to measure the local safety effect of protected bike lanes, as the
foundation for an infrastructure-keyed expected-loss / premium relativity.

## Status — scaffold working end-to-end (2026-06-03)

| Step | File | State |
|---|---|---|
| Download | `src/01_download.py` | ✅ Toronto Police `CYCLIST_KSI` (1,986 party-rows) + City `Cycling Network` (1,581 segments) |
| Spatial join + v1 before/after | `src/02_spatial_join.py` | ✅ nearest-segment assignment (numpy, no geopandas) + cohort before/after |
| Exposure adjustment | `src/03_exposure.py` | ✅ TTS city-wide deflator; per-rider KSI trend + exposure-adjusted before/after |
| Powered analysis | `src/04_download_collisions.py`, `src/geo.py`, `src/05_collision_analysis.py` | ✅ all 12,804 cyclist collisions; stratified before/after + severity-share |
| Monetization | `src/06_monetize.py` | ✅ severity shift × KABCO costs → expected-loss-per-collision → severity relativity |
| Empirical Bayes | `src/07_empirical_bayes.py` | ✅ Hauer EB before/after (RTM + trend corrected) — isolates exposure as the residual |

### Data confirmed firsthand
- **Cycling Network:** 1,581 segments. Key fields `INSTALLED` (year), `UPGRADED`,
  `CONVERTED`, `INFRA_HIGHORDER` (type — Cycle Track / Bi-Directional / Bike Lane /
  Buffered / Sharrows / Multi-Use Trail), LineString geometry (WGS84).
  **130 Cycle Track segments installed 2015+** = treatment candidates.
- **Cyclist KSI:** 846 distinct events (date+location key), ~47/yr, 2006–2023,
  45 fatal. `ACCNUM` is an unreliable key (532 nulls) — key on `(DATE,LAT,LON)`.
  Coordinates are intersection-offset (privacy).

### Results
**v1 (raw, naive):** cycle-track cohorts, KSI within 30 m, 4y pre vs post:
**20 → 21 (+5% raw)** — uninformative by design (the Ling & Cherry exposure trap).

**v2 (exposure-adjusted, via TTS city-wide deflator, ~3.2× ridership 2006–22):**
- **(A) City-wide per-rider cyclist-KSI rate fell −62%** (2010–12 → 2018–22) vs
  only −36% in raw counts — the denominator hid half the gain. Robust (~650 events).
  *Caveat: city-wide trend (network + safety-in-numbers + vehicle safety), not a
  cycle-track-only causal estimate.*
- **(B) Cohort before/after flips +5% raw → −13% per-rider** — the Ling mechanism
  reproduced. Driven by 2016/17 cohorts; 2020 cohort flat (COVID confound). Cells
  tiny → indicative, but proves the pipeline works.

**v3 (powered, all 12,804 cyclist collisions, stratified):**
- **Frequency before/after is CONFOUNDED and must not be over-read.** Protected /
  all collisions: raw +47%, city-wide-exposure-adjusted RR **1.32** [1.11,1.57].
  This is NOT "lanes are dangerous" — it is the denominator problem: a new cycle
  track surges local ridership ~2.5× (Ling) while the city-wide TTS deflator only
  removes ~1.2×, leaving a spurious "+32%". The 2020 COVID cohort drives it.
  Lesson: **segment-level frequency needs LOCAL exposure (not open) or a control
  group + EB.** This is the cautionary core finding.
- **Severity mix is the exposure-INDEPENDENT, defensible signal.** Injurious share
  of cyclist collisions after install: **protected 80%→66% (−14 pts, z=3.60)**,
  painted 78%→61% (−17 pts, z=1.96). A ratio within collisions → no denominator
  needed. Matches the separation mechanism (Park: benefit concentrates in
  severity) and is exactly what KABCO costs monetize.

**v4 (monetization → the premium number):**
- Severity shift × KABCO comprehensive costs → **expected cost per cyclist collision
  on protected-lane segments falls ~17%** (severity relativity **0.826**), **robust**
  to the injury-cost assumption (−17% to −18% across C/B/A). Painted lanes ~−20%.
- Fatal-inclusive version is noisy (2 post fatals, both 2020 COVID-surge cohort) →
  swings +54% to −5% → excluded from the robust figure, reported separately.
- **This is the severity component of a territory relativity, computed on real open
  data — the infrastructure→expected-loss→premium step reports 1–4 found nobody had
  assembled.**

**v5 (empirical Bayes — the rigorous frequency verdict):**
- EB (Hauer; SPF on segment length, comparison group = stable-infra segments)
  corrects RTM + background trend. **Protected EB CMF 1.61 [1.33,1.89]; painted
  1.31 [0.84,1.77].** Even with RTM and trend removed, protected-lane collisions
  exceed expected-if-untreated → the residual is **exposure** (local ridership
  surge), which EB cannot fix. **Conclusion: the frequency effect is unrecoverable
  by statistics — the missing input is local cyclist counts, full stop.**

### Defensible takeaways
1. City-wide per-rider serious-injury risk fell ~62% across the buildout decade.
2. At treated segments, collisions became **less severe** (−14 pts injurious share,
   protected, highly significant) — exposure-robust, mechanism-consistent.
3. That severity shift monetizes to a **~17% cut in expected loss per collision**
   (severity relativity 0.83) — a clean, exposure-independent premium-relativity input.
4. Naive segment frequency counts are uninterpretable without local exposure — the
   POC reproduces this trap directly.

## The two binding constraints this build surfaced
1. **Statistical power.** KSI-only ≈ 47 events/yr citywide → cohort cells are
   single-digit. Fix: add the broader Toronto **all-traffic-collisions** cyclist
   subset (property-damage + minor injury → ~10× events), and/or model as a
   city-wide segment-year panel rather than per-cohort cells.
2. **Exposure adjustment.** Raw counts are meaningless without ridership. Fix:
   bring in cycling volume — City **Bicycle/Micromobility Cordon Counts**, DTP
   permanent counters, Strava Metro, or ACS-style commute share — to model KSI
   *per cyclist*, the quantity Ling & Cherry's −38% is built on.

## Next steps
- [x] `src/03_exposure.py` — TTS city-wide deflator; per-rider before/after.
- [x] Broaden crash set for power — all 12,804 cyclist collisions (`04`/`05`).
- [x] Disaggregate by infra type — protected vs painted (`05`).
- [ ] **Control group + empirical Bayes** — difference out the city-wide ridership
      trend & RTM; the right fix for the confounded frequency comparison.
- [ ] **Monetize the SEVERITY shift** with KABCO costs → expected-loss-per-collision
      reduction → territory relativity (report-4). The severity result is the clean
      input; it doesn't need the (missing) local exposure.

## Known limitations (surfaced by building)
- Exposure is a **city-wide** deflator (TTS), so it removes city-wide ridership growth
  but not the *local* ridership surge on new tracks → conservative, understates the gain.
  Toronto doesn't openly publish site-level counts at the treated segments.
- KSI cohort cells are tiny → (B) is indicative; broadening to all cyclist collisions
  is the priority fix for power.
- 2020 cohort is COVID-confounded.

## Run
```
python3 src/01_download.py     # pull open data -> data/
python3 src/02_spatial_join.py # join + v1 before/after
```
Deps: pandas, numpy (no geopandas). Data is open (CC-BY / Open Gov Licence).
