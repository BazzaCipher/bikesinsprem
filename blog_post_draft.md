# Can you price a bike lane into car insurance? I tried.

*A weekend rabbit-hole into whether protected cycling infrastructure belongs in an insurance pricing model — and what 800,000 open collision records will and won't tell you.*

---

It started with a simple question: protected bike lanes measurably cut crashes, so does any insurer actually *price* that? If a street gets a separated cycle track and collisions fall, does anyone's premium move?

Two parts to the answer. First I went looking for an existing model. Then, when I couldn't find one, I tried to build the thing myself on open data. Here's how far you get.

## Does the model exist? No.

I triangulated this three ways: a broad literature sweep, full-text reads of the key papers, and a systematic census of Scopus (the largest abstract database). The verdict held everywhere:

- **No published model prices cycling-infrastructure quality into a premium**, not in auto, bicycle, or health/life insurance.
- A Scopus census of the entire infrastructure-and-insurance space returned a *handful* of papers (9, then 12, then 8 under progressively broader queries), and **none of them a pricing model.**
- The closest near-miss (Alfonso-Sánchez et al., 2026) puts road-network density features into a motor claim-frequency model and gets a 19% out-of-sample improvement, then stops one step short of a premium.
- What insurers *actually* do: capture infrastructure **indirectly**, through territorial/postcode rating. They price the postcode's loss history; they never see the bike lane.

So the building blocks all exist (crash-modification factors, crash-cost tables, the actuarial machinery), but nobody has assembled them into the premium step.

## So I tried to build it

Toronto, because its open Cycling Network dataset carries an `INSTALLED` year for every segment, which gives you a natural before/after experiment. Ingredients, all open data:

- 1,581 cycling-network segments (install year + infrastructure type + geometry)
- 12,804 cyclist-involved collisions, all severities, 2014–2026, geocoded
- A city-wide ridership series (Transportation Tomorrow Survey) as an exposure denominator
- US KABCO crash-cost tables to put dollars on severity

The steps: download, spatial-join crashes to segments, exposure-adjust, before/after, monetise, empirical Bayes, and finally test whether any of it survives the postcode. Pandas and numpy, nothing exotic.

## The results

**The robust signals:**

- **City-wide, per-rider serious-injury risk fell ~62%** over the network buildout decade (2010–12 vs 2018–22), while *raw* counts fell only ~36%. The denominator was hiding half the gain: ridership roughly doubled, so per-cyclist risk dropped far more than the headline counts suggest.
- **Collisions became less severe near new infrastructure.** The injurious share of cyclist collisions fell **80% to 66% at protected lanes** (−14 points, highly significant) and 78% to 61% at painted lanes. This is a ratio *within* collisions, so it needs no exposure denominator, and it sidesteps the hardest problem entirely. It matches the engineering literature: separation prevents the *worst* crashes.
- **Put dollars on that shift and you get a real number:** expected cost per cyclist collision falls **~17%** on protected-lane segments (a "severity relativity" of 0.83), and it's robust at −17% to −18% no matter how you cost the injury tier. *Whether that is genuinely new pricing information, though, turned out to be the question worth asking.*

**The cautionary tale (and the most interesting bit):**

- The naive frequency before/after says protected lanes are followed by **+47% more collisions.**
- Adjust for city-wide ridership: still +32%. Run **empirical Bayes** to strip out regression-to-mean and background trend: the effect *grows* to **+61%** (CMF 1.61).
- This is **not** "bike lanes are dangerous." It's the denominator problem in its purest form: a new cycle track surges ridership *on that street* ~2.5×, while a city-wide adjustment only removes ~1.2×. More cyclists means more (minor) collisions, even as each cyclist gets safer.
- The point of running EB was to rule out the statistical explanations, and it did. With regression-to-mean and trend gone, the only thing left is **exposure**. The frequency effect is **unrecoverable by better statistics; it's a data gap, not a method gap.** You need local cyclist counts, which Toronto doesn't openly publish.

**The test that actually answers the question:**

Here's the thing the severity number above doesn't settle. Territory (postcode) rating *already* absorbs realised infrastructure through average loss experience. So the real question was never "does infrastructure affect severity?" It's "is there infrastructure signal left *after* you condition on the postcode?" If there isn't, a dedicated factor is redundant no matter how real the effect.

- I ran that decomposition directly: injurious-or-not per collision, with and without territory fixed effects, at the FSA scale Ontario auto insurers actually rate on.
- On its own, sitting at a built protected lane lowers the injurious share about **2.8 points** (statistically significant). Add postcode fixed effects and that effect **collapses to roughly zero**, and stays near zero across spatial scales. The signal is almost entirely *between* postcodes (about 10 points of injurious-share per unit of protected-lane share), which is exactly the slice territory rating already prices.
- Why does this sit happily next to the 14-point before/after drop? Because protected lanes get built on busy arterials that start *above* average severity. The lane pulls them down a lot, but only to roughly the city average. So a static map of "where the lanes are" tells the postcode almost nothing it didn't already know.
- The honest reading: a standalone infrastructure *severity* rating factor is largely **redundant** with territory rating. What survives is **temporal, not cross-sectional**. Territory rating only sees the 14-point drop three to five years later, as losses emerge; an infrastructure-keyed model could see it the day the lane opens. Responsiveness and thin-data postcodes are the prize, not a new static signal.

## If you were an insurer

The neat twist: the one thing that blocked my whole open-data build, no local cyclist exposure, is exactly what an insurer *owns*. Their book has the denominator (policy-years by postcode), the cyclist flag (claim narratives), and severity (claim dollars). So:

- **Don't build a standalone "bike-lane" rating factor.** Regulatorily exotic, proxy-discrimination risk, and territory rating already captures it. I tested that last point: condition on the postcode and the static infrastructure severity signal is gone. Build a *better territory model* instead.
- **Lead with responsiveness, not a static map.** The cross-sectional severity level already lives in your territory experience; what that experience can't do is react when a lane opens. Track infrastructure changes and reprice promptly, using the before/after severity drop as the prior.
- **Then do the frequency half I couldn't,** because your policy-count denominator sidesteps the ridership-surge trap. Model frequency *per insured*, controlling for density.
- **Blend it into territory relativities with credibility.** The value over plain loss-experience rating is *responsiveness* (reprice when a lane opens, not 3–5 years later) and *thin-data postcodes.*
- **The bigger payoff might be non-pricing:** advocacy and loss control. If protected lanes cut your cyclist-claim severity ~17%, lobbying a city to build them is cheaper than absorbing the claims.

## Why it stays unbuilt

Here's the real answer to the original question. Territory rating already absorbs realised infrastructure through loss experience, so the marginal value of an explicit model is just *responsiveness* and *thin-data lift* (real but modest) set against a non-trivial regulatory and discrimination cost. And I measured the redundancy rather than just asserting it: once you condition on the postcode, the static infrastructure signal is gone. **That cost-benefit, not a missing method, is why nobody prices the bike lane.**

And the honest scorecard on building it yourself: you *can* compute the severity half on open data (the −17% before/after is real), but condition on the postcode and most of it is already priced. You *cannot* compute the frequency half without proprietary exposure, and that exact gap is *why* insurers fall back on postcodes in the first place.

---

*Code and the full write-up are [link]. Everything runs on open data: Toronto Open Data, Toronto Police collision records, and the Transportation Tomorrow Survey. Numbers are a proof-of-concept, not an insurer-grade model. See the limitations in the repo.*

<!--
DRAFT NOTES (remove before publishing):
- Tags: insurance, cycling, data, actuarial, open data
- Add a chart or two: (1) per-rider KSI trend 2010-2023; (2) injurious-share pre/post bar; (3) the pooled-vs-postcode-FE collapse.
- Decide: keep it this length (~1,000 words) or expand the methods.
- Replace [link] with the repo/report URL.
- Consider a punchier title: "What's a bike lane worth to your insurer?" / "The bike lane your insurer can't see"
-->
