# Building the bridge: a design sketch for pricing cycling-infrastructure quality into a premium

*2026-06-03. The first three reports establish that no such model exists. This one asks the constructive question: **if you were to build it, how — concretely?** It assembles only the pieces we've actually pinned down (Park & Abdel-Aty CMFs, KABCO crash costs, Edlin's loss-cost logic, the Alfonso-Sánchez out-of-sample evidence) into an explicit pipeline, with a worked numerical example and the design constraints our own research forced. Numbers are illustrative and labelled as such; the structure is the deliverable.*

---

## 0. Scope decision — pick the line where the signal is cleanest

| Line | Verdict | Why |
|---|---|---|
| **Motor bodily-injury (BI) / third-party liability** | ✅ **Build here** | Loss-cost data exists at territory granularity; cyclist-motor-vehicle (cyclist-MV) collisions map directly to BI claims; CMFs are estimated for exactly these crashes; Edlin gives the loss-cost→premium logic. |
| Cyclist's own accident/health cover | ◑ Secondary variant | Same machinery, but the bicycle line is asset-priced today and individual cyclist exposure is hard to observe. Usable as a rider on a bike policy. |
| Health/life | ✗ Not yet | Effect is real but diffuse and slow; no territory-level claims tie-in. Pass-3 confirmed the line is empty. |

**Target quantity:** a *territory relativity* for motor BI — the multiplicative factor on the base rate for a rating territory — with the infrastructure-explained portion isolated. This is the least regulatorily-exotic place to put the variable: it's a **more principled territory model**, not a new individual rating factor.

---

## 1. The one design choice our research forces: disaggregate, don't index

The pass-2 finding is load-bearing here. A **composite Bikeability index is positively associated with crash risk** (Wali & Frank +4.9%; Robitaille +29%) because it conflates **crash-*increasing* density/destinations** with **crash-*decreasing* separation**. So:

> **Never feed a composite index into the model.** Feed *disaggregated, signed* features so the model can learn separation as protective and density as hazardous independently.

Feature set (objective, updateable, causally interpretable):
- **Separation (protective):** protected-lane km per km², cycle-track presence, physical-buffer width, parking-protected vs. painted, intersection protection (protected signal phases, bike boxes).
- **Network:** connectivity / low-stress-network continuity, gap/opening density along protected lanes *(Monzer & Hussein's mechanism — openings re-introduce conflict points)*.
- **Density / exposure (hazard, must be controlled):** intersection density, AADT, population density, destination density.

iRAP/CycleRAP star-ratings and OSM-derived features (the Alfonso-Sánchez 2026 set: intersection/road/signal density per km²) are the ready-made data layers.

---

## 2. The pipeline

```
 infra features (location)
   │  [CMF anchor: causal direction + magnitude]
   ▼
 expected CYCLIST-MV crash FREQUENCY  ──► calibrated to local claims via GLM/GWR-Poisson
   │  [KABCO severity shift: separation cuts the WORST crashes most]
   ▼
 expected LOSS  =  frequency × severity × unit cost
   │  [Δ vs. base = infrastructure's loss-cost contribution]
   ▼
 territory RELATIVITY  ──► credibility-blended with the territory's own loss experience
   │  [disparate-impact test; regulatory framing]
   ▼
 filed premium factor
```

**Stage A — Frequency, with a causal anchor.** Fit a frequency model (two-part GLM, or the Milan group's geographically-weighted Poisson) on claims at postcode level with the disaggregated infra features + density controls + exposure offset. *Inject the CMF as an informative Bayesian prior / offset on the separation coefficients* so the model can't accidentally relearn the composite-index sign error — the engineering CMF supplies the causal direction, the claims data supplies local calibration.
- Anchor values (confirmed full-text): adding a bike lane → cyclist-crash **CMF 0.40–0.44** (Park & Abdel-Aty, EB & cross-sectional); separated lanes **0.28–0.60** (FHWA-HRT-23-078); cycle tracks exposure-adjusted **IRR 0.62 / −38%** (Ling & Cherry). Use the *CMFunction* form so the effect varies with AADT/density/lane width rather than a flat constant.

**Stage B — Severity mix (a free amplifier).** Separation cuts **bike crashes more than total crashes** (Park: 0.44 vs 0.83) *and* preferentially prevents the high-severity ones. So a −45% count reduction in cyclist-MV collisions is a **>−45% cost reduction** once weighted by KABCO comprehensive unit costs (illustrative FHWA 2016 USD: K ≈ \$11.3M, A ≈ \$655k, B ≈ \$199k, C ≈ \$126k, O ≈ \$11.9k). The severity-mix shift toward lower KABCO is a second-order benefit most back-of-envelope versions miss.

**Stage C — Loss → relativity.** Expected loss = Σ(freq × severity × cost). Compute the **Δ** attributable to infra features, express as a territory relativity, then **credibility-blend** with the territory's realized loss experience (relativity = Z·own-experience + (1−Z)·infra-model).

---

## 3. Worked example (illustrative — assumptions stated)

Urban rating territory; a protected bike-lane network is built out.

| Quantity | Value | Source / assumption |
|---|---|---|
| Base annual BI pure premium (territory) | **\$300** | illustrative |
| Share of BI losses from cyclist-MV collisions | **10%** → \$30 | urban; plausibly 5–15% |
| Cyclist-MV injury reduction from protected network | **−45%** | central of Park CMF 0.44 (−56%) & Ling IRR 0.62 (−38%) |
| Severity-mix amplifier (prevented crashes skew serious) | **×1.15** | Stage B; illustrative |
| → Cyclist-VRU loss reduction | 0.45 × 1.15 × \$30 ≈ **\$15.5** | |
| Optional traffic-calming spillover on non-VRU crashes | −5% × \$270 ≈ **\$13.5** | weak evidence; flag as upside |

- **VRU-only (defensible core):** −\$15.5 on \$300 → **territory BI relativity ×0.948** (≈ −5%).
- **With spillover (upside, more uncertain):** −\$29 → **×0.90** (≈ −10%).

On a household's \$300 BI premium that's **\$15–30/yr** — modest individually, but it's a *responsive, mechanistic* relativity rather than one that waits 3–5 years for loss experience to emerge.

---

## 4. Where the lift actually comes from (the commercial case)

A skeptic rightly says: *territory loss experience already captures built infrastructure.* True — so the infra model must beat a territory-only baseline on two specific fronts:

1. **Responsiveness.** It reprices the **day a lane is built**, not after years of loss emergence. New/changing infrastructure is exactly where the loss-experience prior is stale.
2. **Thin-data territories.** Where own-experience credibility Z is low, the infra features carry the signal. **This is empirically demonstrated:** Alfonso-Sánchez, Bravo & Stankova 2026 get a **19.2% out-of-sample RMSE gain on *unseen* postcodes** by adding exactly these OSM density features to an MTPL frequency GLM. That's the proof the marginal signal is non-trivial — they just stopped one step short of converting it to a premium. **This design is that missing step.**

---

## 5. Why nobody has filed it — and how to make it filable

| Barrier | Mitigation |
|---|---|
| **Proxy discrimination** — infra correlates with income/race; the 2019 Google-Street-View car-risk paper flagged exactly this | Mandatory **disparate-impact test**; prefer *engineered* infra features (protected-lane km) over *imagery embeddings* that absorb protected attributes; document the causal CMF basis. |
| **Endogeneity / confound** — infra ↔ density ↔ crashes | The Stage-1 density controls + disaggregated signed features (the pass-2 lesson) are precisely the fix. |
| **Regulatory novelty** — "infrastructure" isn't a recognised rating variable | Don't file it as one. File a **better territory model**; territory is universally permitted, and this is a more actuarially-justified territory relativity with an explicit causal anchor. |
| **Data freshness** — lanes change | Pipe from municipal GIS / OSM / iRAP on a refresh cadence; this is the *feature*, not a bug (see Responsiveness). |

---

## 6. Minimal viable build (actionable)

1. **Data:** postcode-level motor BI claims (freq + severity); OSM/iRAP disaggregated infra features; exposure (VKT, cyclist counts); density/sociodemographic controls. *(All reachable now via Barry's UniMelb access + open municipal GIS.)*
2. **Model:** frequency–severity two-part GLM (or GWR-Poisson à la Milan/Zappa) with infra features; **CMF as Bayesian prior** on separation coefficients.
3. **Validation:**
   - **Out-of-sample on held-out postcodes** (Alfonso-Sánchez protocol) — does infra beat territory-only on deviance/RMSE?
   - **Natural-experiment backtest** — in postcodes where a protected lane was actually installed, does the model's *predicted* relativity change match the *realized* before/after loss change (EB-adjusted, à la Park/Ling)? This is the killer validation that turns a prediction model into a defensible pricing model.
4. **Output:** infra-driven territory relativity, credibility-blended.

---

## Bottom line

Every component exists and is now quantified: the **causal safety effect** (CMFs 0.28–0.62), the **severity/cost weights** (KABCO), the **frequency-model evidence that infra features add real out-of-sample signal** (Alfonso-Sánchez +19%), and the **loss-cost→premium logic** (Edlin). The bridge is unbuilt not because a piece is missing but because (a) territory rating already captures it indirectly, blunting the commercial urgency, and (b) the regulatory/discrimination surface is delicate. The design above is the smallest defensible span across the gap — and its single most important rule comes straight from this project's own detour: **disaggregate the infrastructure features; never price off a composite Bikeability index.**
