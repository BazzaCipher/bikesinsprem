# Does an explicit actuarial model price insurance off cycling/road infrastructure quality?

*Deep-research synthesis — 2026-06-02. 6 search angles, 25 sources fetched, 110 claims extracted, 25 adversarially verified (23 confirmed, 2 killed), 8 findings after synthesis.*

---

## Bottom line

**No.** There is no explicit, published actuarial model that translates cycling/road infrastructure quality (protected lanes, network density, Bikeability/infrastructure indices) into specific insurance premium adjustments — in **any** line (auto/motor, bicycle, or health/life). Your instinct was right; the model you were looking for does not exist in the public record.

But the picture is more interesting than a flat "no," because **every ingredient such a model would need already exists** — just split across two professions that don't talk to each other:

- **Transport-safety engineering** has the infrastructure→crash-outcome link (Crash Modification Factors) and the crash→dollars link (FHWA KABCO cost tables).
- **Actuarial ratemaking** has the loss→premium machinery (GLM/GAM territorial pricing).

Nobody has publicly bolted the two halves together. And there's a genuine reason to doubt it would even help (see the bikeability/safety counter-finding below).

The three-way distinction you asked for holds up cleanly:

| Category | Exists? | What's actually there |
|---|---|---|
| **(a) Explicit published premium-adjustment model** using infrastructure-quality variables | **No** | Closest insurer artifacts are *non-pricing* (Luko's index, CMT's StreetVision) |
| **(b) Indirect capture via geographic rating** | **Yes** | Territorial/ZIP clustering by claims experience; "road configurations" appear only as causal narrative, never as a measured input |
| **(c) Underlying epidemiological/safety evidence** | **Yes, but mixed** | Protected facilities/cycle tracks reduce injuries; plain bike lanes conflicting; bikeability indices *positively* associated with crash risk |

---

## (a) Explicit premium-adjustment models — the negative finding

**No rate filing, CAS GLM monograph, NAIC material, or academic actuarial paper surfaced an infrastructure-quality variable used as a pricing input.** *(confidence: high — synthesized from 5 unanimous sub-claims)*

The two insurance-industry artifacts that come closest are both **not pricing models**:

- **Luko's Global Bicycle Cities Index (2022)** — built by an insurer, but it's a marketing/awareness ranking. No premium figures, no claims-cost figures, no link from index score to rate. *(Note: Luko was since acquired by Getsafe; the original methodology page now redirects, so details rely on cached/secondary reporting.)*
- **Cambridge Mobile Telematics' StreetVision** — intersection-risk analytics built by a telematics insurer-vendor, but positioned **exclusively** for DOTs / MPOs / Vision Zero planners, *explicitly not* for underwriting.

The one UBI/GAM pricing paper that does serious spatial work (Xie & Gan, *Mathematics* 2023, 11(2):334) derives territories from claims experience and driver location with **no infrastructure-quality inputs at all**.

> **Hard limit on this negative finding:** insurer pricing GLMs, rate filings, and internal models are largely confidential. A negative on "published explicit models" cannot rule out undisclosed internal practice. The clean way to probe this would be a targeted search of state DOI rate-filing repositories (SERFF).

---

## (b) Indirect capture via geographic rating

**Auto insurers capture spatial/road risk only indirectly, through territorial rating.** *(confidence: high)*

The mechanism, in the insurers' own words:

- Xie & Gan (2023): *"we conduct territorial clustering based on each location's claim counts and amounts… incorporate these clusters into our predictive model to determine the risk relativity."*
- CAS *Basic Ratemaking* (Werner & Modlin) and the companion *Risks* 2019 paper confirm ZIP-grouping by expected loss cost; CAS calls geography *"one of the primary drivers of claims experience."*
- ProPublica quotes the PCI's Snyder saying territorial ratings capture *"the conditions under which you are driving."*
- Connecticut's OLR report notes urban rates run higher partly because of *"road configurations"* — **but only as a causal story.** Territories are set by garaging-location loss data, not by any infrastructure measurement.

So infrastructure effects, to whatever extent they move losses, are **already baked into territorial relativities** — absorbed implicitly through realized claims, never modeled explicitly.

**Adjacent mechanism (telematics/UBI):** road-context variables *do* enter some telematics pricing — e.g. comparing a driver's speed to other drivers on the *same road segment*, integrating second-by-second GPS plus link traffic volume (Ma, Zhu, Hu & Chiu 2018, *Transportation Research Part A* 113:243-258). But this captures **real-time traffic dynamics, not static cycling-infrastructure quality** — and contains zero bicycle/bike-lane/Bikeability variables.

> ⚠️ **One claim killed here (0-3 votes):** the assertion that "where a vehicle is garaged is the single *most* predictive rating variable" did not survive verification. Garaging location is *a* foundational variable, but the "most predictive" superlative was refuted.

---

## (c) The underlying safety evidence — real, but genuinely split

> **⚠️ Corrected in pass 2 (`report-2-confounding-and-bridge.md`).** The Osama counter-finding below is real but was over-weighted here. It shows *composite indices* conflate density with safety — **not** that protected infrastructure is unsafe. In exposure-controlled designs, protected lanes net out protective (Toronto cycle tracks −38% cyclist-MV collisions after exposure adjustment; Florida bike-lane CMF<1 with population density controlled). See pass 2 for the resolution.

This is the part most relevant to whether such a model *should* exist.

**Pro-infrastructure findings:**
- **Cycle tracks / separated facilities** show real injury reductions — cycle tracks ~9× safer than major streets with parked cars and no infrastructure (OR ≈ 0.11; Teschke et al., *AJPH* 2012). *Caveat: very wide CI, 0.02–0.54, few events.*
- **DiGioia et al.** (*J. Safety Research* 2017): *"Only bicycle boulevards and cycle tracks showed a significant decrease in crash risk… bike lanes and roundabouts conflicted."*
- **Marshall & Ferenchak** (*J. Transport & Health* 2019, 12 cities, ~17k fatalities): better safety is associated with *prevalence of bike facilities — particularly protected and separated* — rather than "safety in numbers." *(Authors flag gentrification as a possible confounder.)*

**The counter-finding that undercuts index-based pricing** *(confidence: high)*:
- **Osama, Albitar, Sayed & Bigazzi** (*Transportation Research Record* 2020): in Vancouver, higher **Walk Score and Bike Score were *positively* associated** with pedestrian and cyclist crash risk, **even after controlling for exposure** (parameters 0.015–0.020; 134 TAZs, 5 years of ICBC provincial-insurer data). The PI's blunt summary: bikeability indices *"do not actually include objective measures of safety."*

This is the crux for your hypothetical model: **"bikeable" does not proxy for "safe."** An index like Luko's, used naively as a rating variable, could point the *wrong way*.

> ⚠️ **One claim killed here (1-2):** "higher intersection density → better safety for all road users" did not survive as stated. The related Marshall & Garrick 2011 intersection-density finding *did* survive (2-1) but with a provenance correction (see caveats).

---

## (d) Adjacent quantified inputs — the building blocks of a model nobody assembled

If someone *wanted* to build the model, here's the off-the-shelf toolkit, all from transport/health practice:

1. **Infrastructure → crash outcomes: Crash Modification Factors (CMFs).** Multiplicative per-feature effect sizes from actuarial-style GLM/ZINB crash-frequency models. Example: protected left-turn phase, CMF 0.69 = 31% reduction in vehicle/bicycle crashes (FHWA CMF Clearinghouse facid=10233; Raihan, Alluri, Wu & Gan, *Accident Analysis & Prevention* 123 (2019):303-313, ZINB on 4 yrs of Florida bicycle-crash data). **USDOT's 2022 BCA Guidance prescribes the CMF Clearinghouse as the standard method** to convert infrastructure changes into fatality/injury/property-damage counts.

2. **Crash outcomes → dollars: FHWA KABCO cost tables.** Per-crash economic (human-capital) and comprehensive costs, broken out by KABCO injury severity across 22 crash geometries and two speed-limit categories (FHWA-HRT-05-051). *Caveat: 2001 dollars — needs inflation adjustment.*

3. **Health/life line: mortality + benefit-cost ratios.** Cycling cuts all-cause mortality ~10–11% (Kelly et al. 2014 meta-analysis). Infrastructure HIA studies yield BCRs from 1.7:1 to 17:1 — but driven **overwhelmingly by physical-activity mortality reduction**, with air-pollution and crash-safety effects small (Schepers et al. 2015). Crucially, the Canadian 3-city study (PMC7870067) states outright: *"no specific insurance premiums, crash costs, or injury-related healthcare cost savings were quantified."* These are inputs, not premium models, and **none are conditioned on infrastructure quality** in a way that feeds pricing. *(BCRs lean on the WHO HEAT tool, which has documented overestimation/self-selection concerns.)*

**The gap, stated precisely:** CMFs + KABCO costs + GLM ratemaking machinery = everything you'd need. The bridge — a CAS/SOA/IFoA working paper proposing exactly this assembly — does not appear to have been published.

---

## What this means for you

- **If you were hoping to cite an existing model: there isn't one to cite.** The honest framing is "the components exist in transport-safety practice; the actuarial assembly is an open gap," not "insurers secretly do this."
- **There may be a real research/blog angle here** — the CMF→KABCO→GLM bridge is a genuinely unbuilt thing, and the Osama et al. counter-finding gives it tension (the obvious index-based approach is probably wrong).
- **The proprietary wall is real** — anything insurers do internally is invisible, so frame claims as "no *public* model."

### Open questions worth a follow-up pass
1. Do any rate filings in **SERFF** (state DOI repositories) use built-environment variables beyond raw territorial loss clustering?
2. Has any actuarial body (**CAS / SOA / IFoA**) published a call paper bridging CMFs + KABCO costs into a cycling-infrastructure pricing model?
3. Given bikeability indices point the *wrong way* on crash risk, would an infrastructure variable even improve loss prediction over existing territorial rating — or is the signal already absorbed?
4. Do **bicycle-specific insurers** (Velosurance, Sundays, Laka) or e-bike/micromobility insurers use any route- or infrastructure-based rating? The bicycle line is where explicit infrastructure pricing is most likely to first appear.

---

## Caveats on this synthesis

- **Provenance corrections:** the Marshall & Garrick intersection-density finding traces to the **2011** *AAP* paper (not the 2013 ScienceDirect URL it was attached to); the cycle-track ~9× figure originates in **Teschke et al. 2012** *AJPH* (not the DiGioia 2017 review URL).
- **Effect-size uncertainty:** cycle-track OR has a very wide CI; HIA BCRs depend on the WHO HEAT tool.
- **Literature is genuinely split** — this report deliberately includes both pro-infrastructure and contradicting findings.
- **Fetch failures:** CT OLR and several MDPI/ScienceDirect pages failed direct fetch (TLS/403); verified via search-engine verbatim extraction.
- **FHWA costs in 2001 dollars.**

---

## Key sources

**Insurance / actuarial:**
- Xie & Gan, *Mathematics* 2023, 11(2):334 — UBI/GAM territorial pricing — https://www.mdpi.com/2227-7390/11/2/334
- ProPublica, minority-neighborhoods car-insurance investigation — https://www.propublica.org/article/minority-neighborhoods-higher-car-insurance-premiums-white-areas-same-risk
- CT OLR report 2006-R-0542 — https://www.cga.ct.gov/2006/rpt/2006-R-0542.htm
- CMT StreetVision (insurer-built, sold to planners not underwriting) — https://www.cmtelematics.com/news/cambridge-mobile-telematics-expands-streetvision-with-intersection-safety-insights-and-integrated-crash-data/
- Luko Global Bicycle Cities Index (via WEF) — https://www.weforum.org/stories/2022/08/bicycle-mobility-transport-ranked-world/
- Ma, Zhu, Hu & Chiu 2018, *Transp. Res. A* 113:243-258 — telematics road-context pricing — https://www.sciencedirect.com/science/article/abs/pii/S096585641731128X

**Transport-safety building blocks:**
- FHWA CMF Clearinghouse (study detail) — https://cmfclearinghouse.fhwa.dot.gov/study_detail.php?stid=585
- USDOT BCA Guidance 2022 — https://www.transportation.gov/sites/dot.gov/files/2022-03/Benefit%20Cost%20Analysis%20Guidance%202022%20Update.pdf
- FHWA-HRT-05-051, KABCO crash costs — https://www.fhwa.dot.gov/publications/research/safety/05051/05051.pdf

**Epidemiology / safety evidence:**
- DiGioia et al. 2017, *J. Safety Research* — https://www.sciencedirect.com/science/article/abs/pii/S0022437517301524
- Marshall & Ferenchak 2019, *J. Transport & Health* — https://www.sciencedirect.com/science/article/abs/pii/S2214140518301488
- Osama et al. 2020, *TRR* — bikeability ≠ safety (the counter-finding) — https://civil-reactlab.sites.olt.ubc.ca/files/2022/11/Osama_2020_Determining-If-Walkability-and-Bikeability-Indices-Reflect-Pedestrian-and-Cyclist-Safety.pdf

**Health/life line:**
- Schepers et al. 2015, *J. Transport & Health* — https://www.sciencedirect.com/science/article/abs/pii/S2214140515006842
- PNAS 2025 (citing Kelly et al. 2014) — https://www.pnas.org/doi/10.1073/pnas.2422334122
- Canadian 3-city HIA, PMC7870067 — https://pmc.ncbi.nlm.nih.gov/articles/PMC7870067/
