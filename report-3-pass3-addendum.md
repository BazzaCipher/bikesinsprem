# Pass 3 — widening the net (health/life, gray lit, citation-chaining, global)

*2026-06-03. Four Sonnet/Haiku fan-out agents over open-web + open-access sources (the paywalled full-text pulls stay in the main thread on the shared OpenAthens session). Goal: stress-test the core negative and find any instance anyone missed. Result: the negative held in every direction — and we found the three closest near-misses to date.*

> **One-line update:** Still no explicit model that prices cycling/road-infrastructure quality into a premium, in any line. But the "nearest abutment" is no longer just the Milan group — a **April-2026 arXiv paper (Alfonso-Sánchez, Bravo & Stankova)** now puts OSM intersection/road-density features into a motor claim-frequency GLM (+19% RMSE), and on the commercial side **Pinnacle × TomTom** ships a "road design" variable. Both stop short of an infrastructure→premium adjustment, but they're closer than anything in passes 1–2.

---

## Ranked "nearest misses" (new, after pass 3)

1. **Alfonso-Sánchez, Bravo & Stankova 2026** — *"Revealing Geography-Driven Signals in Zone-Level Claim Frequency Models"* (arXiv:2604.21893, Apr 2026). OSM structural features — **road length/km², intersection density/km², roundabouts/km², traffic-signals/km²** — plus CORINE land cover + orthoimagery, on the Belgian **BeMTPL97** motor third-party-liability dataset, postcode level. **19.2% RMSE improvement** in regularized GLMs vs. baseline. *Why it's still a miss:* it predicts **claim frequency, not premium**, and treats OSM density as a **spatial proxy**, not an engineered safety quantity (no CMF/iRAP link, no causal claim). But it's the **closest academic work** — infrastructure-derived features measurably improving a real motor-insurance risk model. **Free (arXiv) — worth a full read.**
2. **Pinnacle Actuarial Resources × TomTom — "Precision Scoring"** (2024–25). Operational auto-insurance scoring using TomTom road-level data; public variable labels include **"road design"** (alongside traffic density, speed, enforcement). *Miss:* "road design" = road geometry (slope/curvature/speed zones) per TomTom docs, **not** bike-lane presence or cycling-network quality. Closest **commercial** approach; proprietary, so the exact variable set isn't disclosed.
3. **TNEDICCA Road Risk Intelligence** + **Verisk ISO Risk Analyzer — Environmental Module.** Address/segment-level **crash-hotspot** scores and "road and traffic data" fed into territory rating. *Miss:* loss-experience / crash-count driven (the indirect-capture mechanism from pass 1), **not** a measured infrastructure covariate.
4. **Milan group (Clemente / Della Corte / Zappa)** — unchanged: density-controlled street-network crash-risk model with **stated** premium intent. Forward-citation check (Semantic Scholar) finds only **2 citing papers, both 2026, both traffic-forecasting, neither actuarial**; the group's own 2025 follow-up (Cantaluppi, Lin, Valena & Zappa, IES-2025) is a **graph-neural-net risk-estimation** chapter — still **no premium built**.

**Net:** the bridge from an infrastructure safety effect → a premium adjustment is **still unbuilt as of mid-2026**. The frontier has moved from "nobody uses infrastructure features in motor pricing" to "a few now use infrastructure-*derived spatial proxies* in claim-frequency models, but nobody converts an engineered infrastructure-safety quantity into a price."

---

## Negative confirmed in the under-covered lines

**Health & life (was the thinnest):** as empty as auto/bicycle on infrastructure pricing.
- Every cycling-related life/health price break is keyed to **verified individual behavior**, never infrastructure: **Health IQ** (cyclist life-insurance discounts up to ~41%, company now defunct ~2023), **Vitality / Discovery / John Hancock** (points per tracked km).
- The epidemiology is strong but **un-operationalized**: walkable-neighborhood residence → 4–28% lower cause-specific mortality (NYU WHS, BEH-NWI index, PMC8969891); cycle-commuting → all-cause mortality HR ≈ 0.59 (UK Biobank, BMJ 2017). No SOA/reinsurer mortality-table adjustment uses it.
- Health-plan **SDOH ZIP-level** risk-adjustment ML models exist but use socioeconomic proxies only — **no walkability/Bike Score/protected-lane variable** (PMC7195714).

**Actuarial profession & regulators (gray lit + filings):** uniform negative.
- CAS (Variance, E-Forum, Monograph 16), SOA, IFoA, Actuaries Institute, CIA — all geographic/territory work is **loss-experience / spatial-random-effects**, no road-infrastructure covariate. Strongest single confirmation: **Wang, Schifano & Yan, Variance 13(1) 2020** (spatial random effects on ZIP/county; covariates age/gender/income/location only — full text confirmed).
- **NAIC/SERFF** filing searches (CA, CT, MN, TX, WA): **no** auto rate filing uses bike-lane / road-network-quality variables.

**Reinsurers / parametric / non-US:** global negative holds.
- Swiss Re, Munich Re, Lloyd's: cycling/new-mobility commentary and telematics, **no infrastructure-keyed pricing**. Lloyd's CEO merely *suggested* cyclists consider insurance (2019).
- **No parametric / index product** anywhere ties bike-lane or road-quality data to a live premium.
- High-cycling markets (Netherlands, Denmark, Germany) price bicycle cover on **value + theft-ZIP only** — no route/infrastructure variable. Hong Kong YAS BYKE = per-trip microinsurance, no infrastructure trigger. Micromobility-operator insurers cite infrastructure data as **future** competitive advantage, not deployed.

---

## What this does to the headline answer

Unchanged in direction, **hardened in confidence, sharper at the frontier**:
- **(a) Explicit infrastructure→premium model: still none**, now confirmed across health/life, the actuarial profession, regulators' filings, reinsurers, parametric, and non-US markets — not just auto/bicycle.
- **(b) Indirect capture via geography: reaffirmed** as the only live mechanism, and we can now name the modern refinements (TNEDICCA crash-hotspot scores, Verisk Environmental Module, spatial-random-effect GLMs).
- **(c) Building blocks: the frontier advanced** — OSM-derived infrastructure features now demonstrably lift a real motor claim-frequency GLM (Alfonso-Sánchez 2026), which is the missing-link methodology maturing, even though no one has yet wired it to a CMF/iRAP safety quantity or to a premium.

---

## Scopus definitive sweep (2026-06-03, UniMelb OpenAthens)

Ran three boolean searches against Scopus (world's largest abstract/citation index, 100M+ records) to put a hard floor under the negative. **Every sweep returned zero explicit infrastructure→premium pricing models.**

| Query (TITLE-ABS-KEY) | Hits | Relevant pricing model? |
|---|---|---|
| (bike lane / cycling infrastructure / bikeability / bicycle network / protected bike lane) AND (insurance / premium / actuarial / underwriting / ratemaking) | **9** | None — bicycle-manufacturing, neighbourhood-PA, urban renewal, cycling-safety monitoring, helmet use, commuter-accident cohort, bikesharing review, lane retrofit |
| (road infrastructure / street network / road network / bike lane / cycling infrastructure / built environment) AND ("insurance premium" / "premium adjustment" / ratemaking / actuarial / "claim frequency" / motor insurance / auto insurance) | **12** | None — map-matching, flood resilience, long-term-care housing (Bogataj cluster ×4), telematics review, fire-insurance history |
| (road/cycling infra terms) AND (insurance OR actuarial OR ratemaking), refined within results by (actuarial/premium/"claim frequency"/pricing/underwriting/ratemaking) | 96 → **8** | None — closest are *Nanni et al. 2022* "City indicators for crash prediction" (GeoInformatica) and *Erramaline, Côté, Duchesne et al. 2022* intersection-type CNN (Laval **actuarial** group) — both infrastructure-feature engineering that **stops at crash/feature step, no premium** |

**Reading:** across the largest index there are only a handful of papers in the road/cycling-infrastructure × insurance space at all, and **not one** prices an infrastructure quality into a premium. The nearest items are exactly the "methodology maturing, bridge unbuilt" cluster — crash prediction and feature extraction by people adjacent to actuarial science (Laval's Côté/Duchesne; Alfonso-Sánchez/Bravo; the Milan group), none crossing to a price. This is now triangulated three ways: open-web agents, the two paywalled full-text pulls, and a systematic Scopus census.

## New sources (pass 3)

Health/life: Health IQ (cyclist life, defunct) · Discovery/John Hancock Vitality · NYU WHS walkability-mortality (PMC8969891) · UK Biobank cycle-commute mortality (BMJ 2017, PMID 28424154) · health-plan SDOH ML (PMC7195714).
Actuarial gray lit / filings: CAS Monograph 16 (2026) · CAS E-Forum 2018 (Dai) · Wang/Schifano/Yan, Variance 13(1) 2020 · CIA "Territory Pricing Considerations" · NAIC/SERFF filing search · Verisk ISO Risk Analyzer Environmental Module · Pinnacle × TomTom "Precision Scoring" · TNEDICCA Road Risk Intelligence · Milliman geocoding.
Citation-chain / preprints: **Alfonso-Sánchez, Bravo & Stankova 2026 (arXiv:2604.21893)** · Holvoet/Blier-Wong/Antonio 2025 (arXiv:2511.17954) · Tadayon & Ghanbarzadeh, IME vol.119 2024 · Cantaluppi/Lin/Valena/Zappa (IES-2025 GNN) · "Pay-As-You-Move" (ScienceDirect S2590198224002690, 403 — paywalled) · Economics Letters "vehicle value externality" 2025.
Reinsurer/global: Swiss Re Mobility Ecosystems · Munich Re e-bikes/mobility · Lloyd's CEO 2019 · Dutch/Danish/German bike-insurance market pages · YAS BYKE (HK) · Better Bike Share micromobility-insurance op-ed.
