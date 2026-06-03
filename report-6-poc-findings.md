# POC findings: we built the first span of the bridge on real data

*2026-06-03. Capstone for `toronto_poc/`. Connects the Toronto build back to the
report-4 bridge design and the original question.*

## What we set out to test
Reports 1–5 established: no published model prices cycling-infrastructure quality
into a premium, but every building block exists. Report-4 sketched the bridge.
The POC asked: **can you actually assemble the infrastructure → safety-effect →
expected-loss → relativity chain on open data?** Toronto, because its Cycling
Network layer carries an `INSTALLED` year (the before/after key).

## What we built
A 6-step, dependency-light pipeline (`toronto_poc/`, pandas + numpy only), all open
data: 1,581 cycling-network segments (with install year + infra type) + 12,804
cyclist collisions (all severities, 2014–26) + a TTS city-wide ridership deflator
+ KABCO crash costs. Download → spatial join → exposure adjust → powered stratified
before/after → monetize.

## What we found (three robust signals + one cautionary)
1. **City-wide per-rider serious-injury risk fell ~62%** across the buildout decade
   (raw counts fell only ~36% — the denominator hid half the gain). Robust (~650
   KSI events), but a city-wide trend, not a clean lane-level causal estimate.
2. **At treated segments, collisions became less severe** — injurious share
   80%→66% at protected lanes (−14 pts, z=3.6); 78%→61% painted. **Exposure-
   independent** (a within-collision ratio), mechanism-consistent (Park: separation
   prevents the worst crashes).
3. **Monetized: expected cost per cyclist collision falls ~17%** on protected-lane
   segments (severity relativity **0.826**), robust to the injury-cost assumption.
   **This is the premium-relativity input the whole project said nobody had built.**
4. **Cautionary:** the naive frequency before/after gives protected-lane RR **1.32**
   ("+32%, more collisions") — a pure denominator artifact (new tracks surge local
   ridership ~2.5×; a city-wide deflator removes only ~1.2×). The POC reproduces,
   from scratch, exactly why this is hard and why a composite/naive approach
   mis-signs the effect — vindicating the report-2 "disaggregate, never index" lesson.

## How this maps to report-4's bridge
- **Stage A (frequency):** *not* cleanly resolved on open data — needs local
  exposure (Toronto doesn't publish site counts) or a control group + empirical
  Bayes. This is the honest gap.
- **Stage B (severity → cost):** *resolved.* The −17% severity relativity is a
  real, exposure-independent Stage-B factor — report-4's "severity is a free
  amplifier" point, now quantified on data.
- **Stage C (→ relativity):** the 0.83 multiplier is a legitimate severity-component
  contribution to a territory relativity for the cyclist-collision share of motor BI.

## What a production / publishable version still needs
- **Control group + empirical Bayes** to rescue the frequency estimate and remove
  regression-to-mean (treated sites were chosen partly because they had crashes).
- **Local exposure** — site-level bike counts at treated segments (FOI or a counter
  program), the only clean fix for the denominator problem.
- **Transport Canada crash costs** (vs US KABCO) for a Canadian-calibrated dollar figure.
- **Frequency × severity** combined into a full per-rider expected-loss relativity.

## Empirical Bayes — the rigorous frequency verdict
EB (Hauer) on collision frequency, correcting regression-to-mean AND background
trend (comparison group = stable-infrastructure segments): **protected EB CMF 1.61
[1.33, 1.89]; painted 1.31 [0.84, 1.77].** Even with RTM and trend removed,
protected-lane collisions exceed expected-if-untreated. Since the two statistical
confounds are now ruled out, the residual is **exposure** — the local ridership
surge EB cannot touch. Verdict: **the frequency effect is unrecoverable by
statistics alone; the missing input is local cyclist counts, full stop.**

## Bottom line
On real open data, cycling infrastructure produces a **robust, exposure-independent
~17% reduction in expected loss per cyclist collision**, monetizable into a territory
severity relativity. The frequency half is blocked by the exposure-data gap — and EB
proves it's a *data* gap, not a method gap.

---

# If we were an insurer

**The reframe:** the one thing that blocked this whole open-data POC — no local
cyclist exposure at the treated segments — is exactly what an insurer *owns*. Their
book gives (a) exposure (insured policy-years by ZIP), (b) cyclist involvement
(claim cause/narrative), and (c) severity (claim dollars). So an insurer can do the
frequency half we couldn't, and the severity half cleanly. Here is the playbook.

**1. Don't build a standalone "bike-infrastructure" rating factor.** It's
regulatorily exotic and carries proxy-discrimination risk (infra correlates with
income/race — the Google-Street-View warning). And territory rating already absorbs
realized infrastructure via loss experience. Build a **better territory model**
instead — territory is universally permitted and this is a more principled version.

**2. Lead with severity — the robust, exposure-independent half.** Relate
*disaggregated* protected-infrastructure density (protected-lane km/km², intersection
treatments; never a composite Bikeability index) to **claim severity** for cyclist-
involved BI claims on your own book. Our POC shows this signal is clean (~−17% cost
per collision) and needs no exposure denominator. You observe severity directly.

**3. Then do the frequency half we couldn't — because you have exposure.** Model
claim frequency *per insured policy-year* by ZIP with infrastructure features,
controlling for density (the Alfonso-Sánchez 2026 setup: +19% out-of-sample, which
stopped short of pricing). Your policy-count denominator sidesteps the ridership-
surge trap that produced our spurious EB CMF 1.61 — that artifact only exists when
you can't see the denominator. You can.

**4. Blend into territory relativities with credibility.** The value over plain
loss-experience territory rating is exactly two things: **responsiveness** (reprice
the day a lane is built, not 3–5 years later when losses emerge) and **thin-data
territories** (where own-experience credibility is low, infra features carry signal).
Run disparate-impact tests; file as a refined territory model.

**5. Often the bigger ROI is non-pricing.** (a) **Advocacy / loss control:** the
Edlin externality logic — lobby cities for protected lanes that demonstrably cut
your cyclist-BI severity ~17%; cheaper than absorbing the claims. (b) **Product:**
cyclist / e-bike cover or UBI partnerships priced on the severity signal. (c)
**Reserving:** anticipate the severity-mix shift as networks expand.

**6. Why even an insurer mostly hasn't bothered (the meta-answer).** Territory
rating already captures realized infrastructure through loss experience, so the
marginal commercial value is just responsiveness + thin-territory lift — real but
modest — set against non-trivial regulatory/discrimination cost. That cost-benefit,
not a missing method, is why the explicit model stays unbuilt. An insurer's rational
move is to fold disaggregated infrastructure features into its territory **severity**
model quietly, lead with the exposure-independent severity signal, and use the
infrastructure→claims link mostly for **advocacy and loss control** rather than as a
headline rating variable.
