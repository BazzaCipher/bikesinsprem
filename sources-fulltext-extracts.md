# Full-text source extracts — paywalled papers pulled via UniMelb OpenAthens

*Captured 2026-06-03 via University of Melbourne library (OpenAthens SSO → ScienceDirect / Taylor & Francis). Raw verbatim data behind the claims in `report-2-confounding-and-bridge.md`. Kept separate so the costly retrievals survive outside the chat session.*

---

## 1. Park, Abdel-Aty, Lee & Lee (2015)
**"Developing crash modification functions to assess safety effects of adding bike lanes for urban arterials with different roadway and socio-economic characteristics."**
*Accident Analysis & Prevention* 74:179–191. doi:10.1016/j.aap.2014.10.024. PMID 25463959.
Data: Florida urban arterials, RCI + crash data 2003–2012, EB before-after + cross-sectional.

### Table 3 — headline aggregate CMFs for adding a bike lane (SE in parentheses; *** = p<0.01)

| Calculation method | All crashes (KABCO) | All crashes (KABC) | Bike (KABCO) | Bike (KABC) |
|---|---|---|---|---|
| Before–after with EB | 0.829*** (0.029) | 0.804*** (0.039) | 0.439*** (0.083) | – |
| Cross-sectional      | 0.680*** (0.083) | 0.726*** (0.089) | 0.422*** (0.096) | 0.398*** (0.093) |

→ All CMF<1 (safety gain). Bike-specific reductions (≈56–60%) >> total-crash reductions (≈17–32%). KABCO = all severities; KABC = injury+ (excludes property-damage-only).

### Table 5 — CMFs stratified by AADT per lane (all crashes)
| AADT/lane band | Segments | CMF (KABCO) | CMF (KABC) |
|---|---|---|---|
| 3200–5750   | 47 | 0.753*** (0.069) | 0.695*** (0.093) |
| 6000–7500   | 63 | 0.806*** (0.057) | 0.801*** (0.083) |
| 7625–9300   | 58 | 0.830*** (0.064) | 0.822*** (0.079) |
| 9417–12,750 | 59 | 0.921*  (0.054) | 0.881**  (0.071) |

→ CMF rises toward 1 (less protective) as AADT-per-lane increases.

### Table 6 — CMFs stratified by median width (all crashes)
| Median width | Segments | CMF (KABCO) |
|---|---|---|
| ≥17 ft | 148 | 0.910*** (0.039) |
| ≤16 ft |  79 | 0.722*** (0.048) |

### Crash-modification FUNCTIONS (CMFunctions)

**Simple (single-variable) forms:**
- vs AADT per lane:      `CMF = 0.0948 · exp(0.2427 · ln(AADT per Lane))`
- vs AADT:              `CMF = 0.3233 · exp(0.0911 · ln(AADT))`
- vs median width:       `CMF = 0.8316 − 0.0040·MedianWidth + 0.0001·MedianWidth²`
- vs bike-lane width:     `CMF = 1.1250 − 0.1120·BikeLaneWidth + 0.0092·BikeLaneWidth²`
- vs population density:  `CMF = 0.6036 · exp(0.0433 · ln(Population Density))`
                     (variant: `CMF = 0.5298 · exp(0.0530 · ln(Population Density))`)

**Full (multivariate) forms (selected):**
- `CMF = −0.7373 + 0.1740·ln(AADT per Lane) + 0.0009·MedianWidth − 0.0168·WidthOfBikeLane`
- `CMF = −1.1217 + 0.2130·ln(AADT per Lane) + 0.0014·MedianWidth + 1.3573·BikeCommRate − 0.0160·AvgConstYear`
- `CMF = −1.6928 + 0.2402·ln(AADT) − 0.0427·WidthOfBikeLane (+ severity-specific intercept terms)`

**Key point for the confound question:** population density and bike-commuter rate are *explicit terms* in the CMFunctions — the protective CMF<1 holds with density in the model. Population-density coefficient is positive (denser → CMF closer to 1, i.e. marginally less protective) but does not flip the sign.

---

## 2. Monzer & Hussein (2024)
**"Conventional or parking-protected bike lanes? A Full-Bayesian before-and-after assessment."**
*Traffic Injury Prevention* 25(3). doi:10.1080/15389588.2023.2298682. PMID 38252067. (McMaster.)
*(Pass-2 draft mis-cited as "Mohammadi et al." — corrected.)*

### Design
- **Model:** Poisson-Lognormal Linear Intervention model, Full-Bayesian before-and-after.
- **Sample:** 19 street sections across 3 corridors, Vancouver & Ottawa (Canada).
- **Treatment:** converting conventional bike lanes (CBLs) → parking-protected bike lanes (PPBLs); one-way PPBLs only.
- **Outcomes:** bike-vehicle collisions + collaterally affected total and rear-end collisions; accounts for RTM bias.

### Results (verbatim from abstract)
> "Reductions of 31.2%, 16.5%, and 4.4% were observed for total, rear-end, and bike collisions, respectively, after implementing the PPBLs, but the results varied significantly depending on the corridor characteristics."
> "...their performance is highly sensitive to bike path opening density, intersection density, and intersection treatments."

### Covariate-vs-moderator resolution (the question this pull was meant to settle)
Density variables are **interpretive moderators, NOT pooled-regression covariates.** The intervention model estimates a per-section before/after change; density then enters the *discussion* as the mechanism for effect heterogeneity:
> the gaps (openings) in the PPBL "are needed to provide access to private properties and businesses. These openings create interactions between cyclists [and vehicles]..."
i.e. sections with more openings/intersections show weaker or reversed gains. So this is **not** a density-*controlled* study; effect heterogeneity is *attributed* to opening/intersection density.

### Prior-literature notes captured in the full text
- Lusk et al. 2011 (Montreal): 4 two-way PPBLs, relative collision risk 0.77 vs reference streets with no bike facility.
- Wall et al. 2016 (NYC): case-crossover study of bike lanes.
- Lusk et al. 2013: PPBLs reduce "dooring" since cyclists are not on the driver's side.

*(Per-section "index of effectiveness" table rendered as a figure, not DOM text — not captured.)*
