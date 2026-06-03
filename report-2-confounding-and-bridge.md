# Follow-up: does protected infrastructure survive confound control, and is anyone building the actuarial bridge?

*Deep-research pass 2 — 2026-06-02. 5 targeted angles, ~35 sources, 24 source-extractions, 55 adversarial verdicts (51 confirmed high-confidence; 4 refutations, all refining one over-claim about the Caltrans CMF review). The workflow crashed at the final synthesis step; this report is reconstructed from the cached journal, so treat the structure as hand-assembled rather than auto-synthesized.*

> **Read this alongside `report.md`.** This pass directly tests the confound you raised about Osama et al., and chases the four open questions from pass 1.

---

## Headline: your confound instinct is vindicated — with a sharp twist

Two things turned out to be true at once:

1. **When studies control properly for exposure (and sometimes density), protected/separated cycling infrastructure mostly looks protective.** The raw cross-sectional counts that show bike lanes *increasing* crashes are an exposure artifact — the "denominator problem" — and the better-controlled designs reverse it.

2. **Yet the bikeability *index* → crash association does NOT vanish under controls — it replicates.** But that's because the index conflates crash-*increasing* density/destinations with crash-*decreasing* separation. So a raw index is a bad safety proxy *and* a bad pricing variable — without that impugning protected infrastructure itself.

> **Strongest cycling-specific evidence after the full-text pull (now incl. UniMelb/OpenAthens-unlocked full texts):** Ling & Cherry's Toronto **−38% (IRR 0.62)** is the cleanest exposure-adjusted cyclist-motor-vehicle rate. Park & Abdel-Aty's bike-lane CMFs are now pinned to point values from the full text (Table 3): adding a bike lane gives **all-crash CMF 0.68–0.83 and bicycle-crash CMF 0.40–0.44** (all *p*<0.01), i.e. roughly **−17 to −32% total crashes and −56 to −60% bike crashes** — the benefit is far larger for cyclists, and population density is an explicit term in their crash-modification *functions*. The parking-protected-lane study's eye-catching −31% is *total* collisions; its cyclist-specific effect is only **−4.4%**, and the full text confirms density entered as an *interpretive moderator*, not a controlled covariate. Net: the protective signal is real and survives exposure adjustment, the cyclist-specific gains from a plain bike lane are large (Park) while the *marginal* gain from upgrading an existing lane to parking-protected is small (Monzer), and effects are facility/context-dependent.

These resolve the tension in pass 1's section (c). The Osama finding was never evidence against protected lanes; it's evidence against using a composite index as a safety signal.

---

## ANGLE 1 — Does protected infrastructure reduce crashes after confound control?

The decisive case is the **denominator problem**, shown cleanly in one study:

- **Ling, Cherry et al. 2020** (*Accident Analysis & Prevention* 135:105360; Toronto cycle tracks): the **crude** collision rate *doubled* after installation (IRR 2.06) — but that was driven by a **2.57× jump in cycling volume**. After adjusting for exposure, cycle tracks delivered a **38% reduction** in collisions per cyclist-month (IRR 0.62, 95% CI 0.44–0.89), plus a 35% "safety halo" on streets 151–550 m away. *Caveat: controlled only season + exposure, no explicit density covariate; 75% of remaining collisions were at intersections.*

This is the empirical core of your point: naive counts say "lanes are dangerous," exposure adjustment says the opposite, and the gap is pure confounding.

Studies that **did** include density/land-use controls and still found benefit:

- **Park, Abdel-Aty, Lee & Lee 2015** (*AAP* 74:179–191, Florida urban arterials; **full text pulled** via UniMelb→ScienceDirect): adding a bike lane gave a **CMF below 1** (a safety gain) for both total and bicycle crashes, by **two** methods. From their headline Table 3 (SE in parentheses, all *p*<0.01):

  | Method | All crashes (KABCO) | All crashes (KABC) | Bike crashes (KABCO) | Bike (KABC) |
  |---|---|---|---|---|
  | Before–after w/ Empirical Bayes | **0.829** (0.029) | 0.804 (0.039) | **0.439** (0.083) | – |
  | Cross-sectional | **0.680** (0.083) | 0.726 (0.089) | **0.422** (0.096) | 0.398 (0.093) |

  So ≈ **−17% to −32% total crashes, but −56% to −60% bicycle crashes** — the protective effect is *much* larger for cyclists. Crucially, **population density and bike-commuter rate are explicit terms in their crash-modification *functions*** (CMFunctions), e.g. the simple form `CMF = 0.6036·exp(0.0433·ln(PopDensity))` and full multivariate forms combining ln(AADT-per-lane), median width, bike-lane width, bike-commuter rate and construction year. The CMF *rises toward 1* (less protective) on higher-AADT, denser, narrower-bike-lane sites and *falls* (more protective) with wider bike lanes — confirming the benefit is real but site-heterogeneous, and that it holds **with density in the model**, not despite ignoring it.
- **Monzer & Hussein 2024** (*Traffic Injury Prevention* 25(3), doi:10.1080/15389588.2023.2298682; McMaster — **corrected: the pass-2 draft mis-cited this as "Mohammadi et al."**): a genuine **Full-Bayesian before-after** evaluation (Poisson-Lognormal Linear Intervention model) of converting conventional → **parking-protected** bike lanes (PPBLs), 19 street sections across 3 corridors in Vancouver/Ottawa. Reductions: **31.2% total collisions, 16.5% rear-end, but only 4.4% bike-vehicle collisions** — i.e. the headline 31.2% is *total* crashes; the cyclist-specific effect is small. **Caveat now settled from the full text (pulled via UniMelb→Taylor & Francis):** intersection density and bike-path-opening density are **moderators, not pooled-regression covariates**. The intervention model estimates a per-section before/after change; density then enters *interpretively* — the discussion explains that the gaps/openings cut into a PPBL for property and business access create cyclist-vehicle conflict points, so sections with more openings/intersections show weaker (or reversed) gains. The paper itself frames performance as "highly sensitive to" these factors and results as varying "depending on corridor characteristics." So this is confirmed **not** a clean density-*controlled* study; it's a before-after evaluation whose effect heterogeneity is *attributed* to opening/intersection density. The earlier draft's softening was correct.
- **FHWA-HRT-23-078** (Dixon et al. 2023): converting conventional → separated bike lanes yields **CMFs of 0.28–0.60** (flexi-post ≈ 0.50 = 50% reduction), derived from bicycle *exposure* models across Cambridge/SF/Seattle.
- **Teschke et al. 2012** (*AJPH*): the classic **cycle-track OR 0.11** (≈1/9 the risk) — case-crossover design controls rider/trip confounders, though no explicit area-density covariate.

The honest counterweight — **Caltrans CA19-3180 (2019) systematic review**, and the part the adversarial check corrected:

- The headline tally looks damning: of 23 Total (KABCO) vehicle-bicycle CMFs for cycle tracks/protected lanes, **20 show an increase**. But the verification flagged this as **doubly confounded**: (1) KABCO totals include exposure-inflated raw counts (the denominator problem again), and (2) study quality — **none of the 76 CMFs reached 4–5 stars**; most were cross-sectional or simple before-after with "minimal consideration for potential biases."
- **Once quality is controlled, the direction reverses**: of the 10 highest-quality (3-star) separated-lane CMFs, **7 of 10 show a decrease**. And **all 8 injury-severity (ABC) CMFs show a decrease.**
- The review's own verdict is **"there is still a lack of clarity about effectiveness"** — genuinely mixed, not "protected lanes increase crashes." A claim-extraction that read it as the latter was refuted against its own source.

**Verdict on Angle 1:** protected/separated facilities are protective in the better-controlled designs, the benefit is concentrated on **segments** (intersections remain the residual hazard), effect sizes are facility- and context-specific (CMFs ~0.28–0.62), and the literature is honestly *mixed at the total-crash level* mostly because low-quality, exposure-confounded studies dominate the raw tallies.

---

## ANGLE 2 — Does "bikeability index ≠ safety" replicate once density is controlled?

Yes — and this is the twist. The positive sign is **not** an Osama artifact:

- **"Redefining Walkability to Capture Safety" 2024** (*Transportation Research Part A*, S0965856424000168): a composite walkability index (mixed land use, intersection density, transit access) is **positively** associated with ped/bike fatality rates — **+4.9% per index unit (95% CI 4.2–5.7%)** — *even after* adjusting for travel exposure, sociodemographics, **and state-level unobserved variation**, and robust across sensitivity analyses. Critically, the same index was **negatively** correlated with *all-mode* fatalities — so the danger is **specific to vulnerable road users**, not a generic "walkable = deadly."
- **Robitaille et al. 2025** (EPA National Walkability Index × FARS): +5 index points → **+29% pedestrian deaths** — but **strongly modified by urbanicity**: positive in urban block groups, **inverse (negative) in rural** ones. So the sign tracks the density gradient.
- **Osama et al. 2020** (re-confirmed): no density covariate; the score was the single non-exposure variable; authors explicitly warn against reading it as protected facilities being unsafe.

**The resolution all three author teams converge on:** the index embeds density, destinations, and connectivity — which raise crashes — *and* separation features, which lower them. The composite nets out positive for vulnerable users. So **the index conflates "desirable to walk/bike" with "safe to walk/bike."** That's the real finding, and it's exactly the failure mode a naive index-based insurance pricing variable would inherit.

---

## ANGLE 3 — The actuarial / economic bridge (closest anyone has come)

The bridge still isn't built for cycling, but pass 2 found the **two nearest abutments**:

- **Clemente, Della Corte & Zappa 2024** (*Annals of Operations Research*, doi:10.1007/s10479-024-06049-7; Università Cattolica, Milan — **open access**): a spatial-network crash-risk model (conditional autoregressive + two-stage mixed geographically-weighted Poisson) on OpenStreetMap road features for Milan province — and it **explicitly controls for population density and building density** while using road functional class as exposure. The **earlier conference companion** (Insurance Data Science 2023, presented by Zappa with Cantaluppi, Lin & Savelli — *more authors than the journal version*) is the one that frames it for insurance, and the slides/booklet are freely downloadable. The money quote, verbatim from the conference abstract: *"Results are so far limited to the only frequency component but they demonstrate the possibility of accurately adjusting the premiums for driving a car using the estimated risk map at the street level"* — validated using black-box (telematics) trajectories from real insureds vs. their standard-profile frequency. Pricing improvement is named as **future work**, not implemented. This is the actuarial bridge in embryo: a density-controlled street-infrastructure→crash model authored *with* ratemaking explicitly in mind — but **not cycling, and not yet a deployed pricing model.**
- **Edlin & Karaca-Mandic 2006** (*Journal of Political Economy* 114(5):931–955; **full text confirmed** via a public copy on Gelman's Columbia server, sites.stat.columbia.edu/gelman/stuff_for_blog/edlin.pdf): estimates the **accident externality directly from insurance loss-cost data** (NAIC state-average premiums + Insurance Research Council loss costs, 50-state panel 1987–95). An extra driver raises *other* drivers' insurance costs by **$1,725 ± $817 to $3,239 ± $1,068/yr in California** — and the externality is **strongly conditional on traffic density**: high-density states (CA, NJ, HI) show $1,600–$3,950, while low-density North Dakota shows just **$10 ± $41** (statistically insignificant). Mechanism: drivers pay the *average* not the *marginal* accident cost (≈2× average in a two-vehicle crash), so the tort system never prices the externality. A corrective Pigouvian tax would raise **~$66B/yr in California, ~$220B nationally** (1996). This is genuine insurance-loss-cost monetization of crash risk with density as the key modifier — but it's about traffic volume, not cycling infrastructure.

The dollar inputs are also now pinned to canonical sources:
- **Blincoe et al. 2015** (NHTSA, *Economic and Societal Impact of Motor Vehicle Crashes*): the canonical **KABCO unit-cost** table (~$7.7M per fatal crash down to ~$31,859 per PDO).
- **Nature *Scientific Reports* 2025** (internal/external crash cost): ~$0.130/veh-km internal, ~$0.079 external; notably treats **insurance administration as a crash-cost component (~85% external)** — but offers only a *qualitative* premium link.

**Verdict:** still no published model that converts a cycling-infrastructure CMF into a premium. The Milan group is the most likely team to actually publish it, and they've stated the intent.

---

## ANGLE 4 — Do bicycle / e-bike / micromobility insurers rate on infrastructure?

**No — none of them.** The bicycle line prices almost purely off **asset value**, confirming the negative result extends beyond auto:

| Insurer | Disclosed rating factors | Infrastructure/route? |
|---|---|---|
| **Sundays** (US) | bike value, deductible, add-ons (worldwide/racing), # bikes | None — no location at all |
| **Velosurance** (US) | bike type, material, **value**, usage, coverages, **credit-based insurance score**; location only as **state-level riding-season** proxy | None — coarse geography only |
| **Laka** (UK/EU) | collective/community-claims model | None disclosed |
| **Bikmo** (UK) | insured bike value, storage/lock condition | None |
| **Spoke** (US, Markel) | value, deductible, coverage limits | None |

So even where you'd most expect route-based rating to appear first, it doesn't. Bicycle cover is property/asset insurance with a season proxy and standard credit scoring.

---

## ANGLE 5 — Newest (2019–2026) built-environment → insurance-CLAIMS work

Several teams now feed **street-level imagery / spatial features** into *real* insurance claims models — but **none uses cycling-infrastructure quality**, and the strongest examples are home/property, not auto:

- **Blier-Wong et al. 2024** (*ASTIN Bulletin* 54; arXiv 2309.11404): **street-view imagery embeddings** in a GLM measurably **reduce out-of-sample claim-frequency deviance** for *home-insurance* perils (sewer backup, water) on ~420k Quebec City observations. Peril-specific (no gain for hail/total); embeddings made the building-age variable insignificant → imagery **proxies locational risk** otherwise carried by conventional rating variables. The clearest "built environment → claims frequency in an actuarial model" result — but property, not motor/cycling.
- **"Google Street View predicts car accident risk" 2019** (arXiv 1904.05270): **house-condition features from Street View improve an insurer's existing car-accident risk model** on 20,000 real client addresses. Closest to built-environment→*motor* claims — but it's house appearance, not road infrastructure, and the authors flag it as a **proxy for protected attributes (ethnicity/religion)** → discrimination risk.
- **SurfaceAI 2024** (arXiv 2409.18922): CV pipeline classifying road-surface *quality* from open Mapillary imagery (0.91 accuracy). The kind of infrastructure feature a model would need — but **no insurance link**, and the data is sparse (only 8.6% of German OSM segments tagged).
- **Semantic4Safety 2025** (arXiv 2510.15434): street-view → 11 streetscape indicators → **causal** (GPS-weighted ATE) on ~30k Austin crashes. Drivable area/emergency space reduce risk; visual openness increases it. **Stops at crash outcomes — no claims/pricing.**
- **Telematics claim-frequency models** (MDPI *Risks* 2023 11(3):57; *Insurance: Math & Econ* 2022 S0167668722000695; arXiv 2205.04616): all use **driving behavior + weather**; **none ingests road-infrastructure/street-network features**. Confirms production UBI pricing is behavioral, not infrastructure-based. Trade press (Insurance Thought Leadership, Insurify) frames smart-city/infrastructure data as **aspirational**, with no operational example.

**Verdict:** the methods to put built-environment features into a claims model now exist and are being published (imagery embeddings, spatial embeddings, CV road-quality), but the live applications are property perils and house-condition signals — not cycling-infrastructure quality, and not auto-via-road-network.

---

## What changed vs. pass 1

- **Section (c) correction delivered:** "bikeability is positively associated with crash risk" should be read as **"composite indices conflate density with safety and don't isolate the infrastructure effect"** — *not* as evidence against protected lanes. The positive index sign replicates (Robitaille; Redefining Walkability), but protected infrastructure nets out **protective** in exposure/density-controlled designs (Ling/Cherry −38%; Park bike-CMF 0.40–0.44; Monzer −31.2% *total* / −4.4% *bike*; SBL CMFs 0.28–0.60).
- **The bridge has a named candidate:** the Milan group (Zappa/Clemente et al.) has a density-controlled street-network crash model *and* stated insurance-pricing intent.
- **The bicycle line is also a clean negative** on infrastructure pricing — asset-value rating, no route variables.
- **Built-env→claims is real but elsewhere:** imagery embeddings work for home perils (Blier-Wong) and house-condition predicts motor risk (the 2019 GSV study), with explicit discrimination caveats.

---

## Full-text pull results (2026-06-02)

> **Note on access route:** WRDS is financial data (CRSP/Compustat/Refinitiv) and does **not** host these engineering/medical/econ journals — so it couldn't be used. The retrievals below came from open-access copies, public author/repository PDFs, verbatim abstracts, and — for the two final paywalled papers — the **University of Melbourne library via OpenAthens SSO** (you logged in; I read the full text in-session without touching credentials). That proxy unlocked Park & Abdel-Aty 2015 (Elsevier/ScienceDirect) and Monzer & Hussein 2024 (Taylor & Francis).

| Source | Status | What we got |
|---|---|---|
| **Edlin & Karaca-Mandic 2006** (JPE) | ✅ **Full text** | Public PDF on Gelman's Columbia server. All figures verbatim-confirmed incl. the Table 5 density breakdown (CA $1,725–$3,239; ND $10±$41) and $66B/$220B tax. |
| **Clemente, Della Corte & Zappa 2024** (Annals of OR) | ✅ **Open access** + conference slides | Journal OA at Springer / unicatt repo; IDS-2023 slides + booklet free. Confirmed density controls and the verbatim premium-adjustment quote. Authorship corrected. |
| **Ling & Cherry 2020** (AAP, Toronto) | ◑ Abstract + cached PDF | Ontario ERO cached copy + PubMed: all five figures (−38%/IRR 0.62, crude IRR 2.06 / 2.57× volume, halo −35%, ZIP season+track only, 75% at intersections) confirmed verbatim. Full methods still paywalled. |
| **Park & Abdel-Aty 2015** (AAP) | ✅ **Full text** (UniMelb→ScienceDirect, 2026-06-03) | Table 3 point CMFs confirmed: EB before-after 0.829/0.804/0.439; cross-sectional 0.680/0.726/0.422/0.398 (all *p*<0.01). CMFunction forms extracted — population density + bike-commuter rate are explicit terms. |
| **Monzer & Hussein 2024** (Traffic Injury Prevention) | ✅ **Full text** (UniMelb→Taylor & Francis, 2026-06-03) | Model = Poisson-Lognormal Linear Intervention Full-Bayesian before-after, 19 sections / 3 corridors. **Settled:** intersection/opening density are *interpretive moderators*, NOT pooled covariates — effect heterogeneity attributed to PPBL openings creating conflict points. 31.2%/16.5%/4.4% confirmed. (Author name corrected from "Mohammadi.") |
| **"Redefining Walkability" 2024** (TR Part A) | ✗ Not pulled this round | Still want the full control set behind the +4.9% fatality association. |

**Pulled this round (UniMelb OpenAthens, 2026-06-03):** Park & Abdel-Aty 2015 ✅ and Monzer & Hussein 2024 ✅ — both questions settled (see updated bullets in Angle 1). **Still optional:** "Redefining Walkability" 2024 full control set — but all 7 findings are already extracted from the verbatim abstract + free eScholarship postprint, so this is low-value.

## Full source list (pass 2)

Safety / CMF: Teschke 2012 (AJPH) · Ling-Cherry 2020 (AAP 135:105360) · Park-Abdel-Aty 2015 (AAP, PMID 25463959) · Kang 2018 Philadelphia Bayesian CAR (PMC7380879) · FHWA-HRT-23-078 (highways.dot.gov/media/33856) · Caltrans CA19-3180 (2019) · Monzer & Hussein 2024 (Traffic Injury Prevention 25(3), PMID 38252067).
Index↔safety: Osama 2020 (TRR) · Robitaille 2025 (S2590198225000831) · Redefining Walkability 2024 (S0965856424000168) · Walkability×urbanicity (S0020138322006660).
Actuarial bridge / costs: Edlin & Karaca-Mandic 2006 (JPE) · Zappa/Clemente 2024 (Annals of OR) · Nature Sci Rep 2025 (s41598-025-89058-1) · Blincoe 2015 (NHTSA 813403) · FMCSA crash-cost methodology 2025 · CAS 2008 territory-clustering DPP (casact.org dpp08_08dpp34) · Litman PAYD (vtpi.org/jir_payd).
Bicycle insurers: Velosurance · Sundays · Laka · Bikmo · Spoke.
Built-env→claims: Blier-Wong 2024 (ASTIN; arXiv 2309.11404) · GSV car-risk 2019 (arXiv 1904.05270) · SurfaceAI 2024 (arXiv 2409.18922) · Semantic4Safety 2025 (arXiv 2510.15434) · spatial embeddings 2025 (arXiv 2511.17954) · telematics claim-freq (MDPI Risks 11(3):57; S0167668722000695; arXiv 2205.04616) · trade press (Insurance Thought Leadership; Insurify).
