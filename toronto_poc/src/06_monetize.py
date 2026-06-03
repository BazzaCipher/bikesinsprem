"""
Monetize the severity shift -> expected-loss-per-collision reduction -> a
territory-relativity contribution. This is the report-4 bridge, using the clean
(exposure-independent) severity result rather than the confounded frequency one.

LOGIC: a protected lane shifts the severity MIX of cyclist collisions toward
less-severe outcomes (step 05: injurious share 80%->66%). Weight each severity
tier by its KABCO comprehensive unit cost -> expected cost PER collision falls.
That fall is a multiplicative factor on the severity component of pure premium,
and it needs NO exposure denominator (it is a within-collision ratio).

COSTS: FHWA "Crash Costs for Highway Safety Analysis" KABCO comprehensive unit
costs, ~2016 USD (FHWA-SA-17-071); fatal anchored to Blincoe 2023 (DOT HS 813403,
2019 USD ~$11.3M). Toronto's open ASR has only 3 tiers (fatal / injury / non-
injury), so injury is a blend -> we run SENSITIVITY over the injury cost.

HONEST LIMITS: fatal crashes are rare (whole-cohort single digits) and cost ~1000x
a PDO, so the dollar-weighted figure is fatal-sensitive -> we report WITH and
WITHOUT the fatal term. Costs are US (Transport Canada values could substitute;
the relativity is a ratio so level partly cancels). This prices the SEVERITY
component only; the frequency component needs local exposure / control+EB.
"""
import os, json
import numpy as np
import pandas as pd
import geo

DATA = geo.DATA
# KABCO comprehensive unit costs (USD). Injury = blend of A/B/C -> sensitivity.
COST = {"fatal": 11_300_000, "pdo": 11_900}
INJURY_CENTRAL = 198_500          # FHWA "B" non-incapacitating as central
INJURY_RANGE = {"low (C, possible)": 125_600, "central (B, minor)": 198_500,
                "high (A, serious)": 655_000}
PROT = {"Cycle Track", "Bi-Directional Cycle Track", "Cycle Track - Contraflow"}
PAINT = {"Bike Lane", "Bike Lane - Contraflow", "Bike Lane - Buffered"}
R, W = 30.0, 3


def severity_counts(near, attrs, group, lo=2017, hi=2022):
    """Pooled pre/post counts by tier (fatal / injury / noninjury) for a group."""
    seg = {i: (a["INFRA"], a["INSTALLED"]) for i, a in enumerate(attrs)}
    pre = {"fatal": 0, "injury": 0, "noninjury": 0}
    post = {"fatal": 0, "injury": 0, "noninjury": 0}
    for Y in range(lo, hi + 1):
        idxs = {i for i, (inf, ins) in seg.items() if inf in group and ins == Y}
        c = near[near.seg_idx.isin(idxs)]
        for label, sub in (("pre", c[(c.OCC_YEAR >= Y - W) & (c.OCC_YEAR < Y)]),
                           ("post", c[(c.OCC_YEAR >= Y) & (c.OCC_YEAR < Y + W)])):
            d = pre if label == "pre" else post
            fat = (pd.to_numeric(sub.FATALITIES, errors="coerce").fillna(0) > 0)
            inj = (sub.INJURY_COLLISIONS == "YES") & ~fat
            d["fatal"] += int(fat.sum())
            d["injury"] += int(inj.sum())
            d["noninjury"] += int((~fat & ~inj).sum())
    return pre, post


def exp_cost(dist, injury_cost, include_fatal=True):
    """Expected cost per collision given a tier-count dict."""
    n = sum(dist.values())
    if n == 0:
        return np.nan
    c = dist["injury"] * injury_cost + dist["noninjury"] * COST["pdo"]
    if include_fatal:
        c += dist["fatal"] * COST["fatal"]
    return c / n


def main():
    net = geo.load_network(); attrs = net[5]
    df = pd.read_csv(os.path.join(DATA, "collisions_joined.csv"))
    near = df[df.dist_m <= R]

    for gname, group in (("PROTECTED (cycle track)", PROT), ("PAINTED (bike lane)", PAINT)):
        pre, post = severity_counts(near, attrs, group)
        print("=" * 66)
        print(f"{gname}")
        print(f"  pre  (n={sum(pre.values())}):  {pre}")
        print(f"  post (n={sum(post.values())}):  {post}")
        print(f"  injurious share: {100*(pre['fatal']+pre['injury'])/max(sum(pre.values()),1):.0f}%"
              f" -> {100*(post['fatal']+post['injury'])/max(sum(post.values()),1):.0f}%")
        print("  expected cost PER COLLISION (severity relativity = post/pre):")
        for inc_fatal in (False, True):
            tag = "incl. fatal" if inc_fatal else "excl. fatal (robust)"
            print(f"    [{tag}]")
            for label, ic in INJURY_RANGE.items():
                cp = exp_cost(pre, ic, inc_fatal); cq = exp_cost(post, ic, inc_fatal)
                rel = cq / cp
                print(f"      injury={label:<20} ${cp:>12,.0f} -> ${cq:>12,.0f}"
                      f"   severity relativity {rel:.3f} ({100*(rel-1):+.0f}%)")
        print()

    # ---- combine with the defensible frequency signal for a per-rider relativity ----
    print("=" * 66)
    print("ILLUSTRATIVE territory-relativity contribution (PROTECTED, central injury cost)")
    pre, post = severity_counts(near, attrs, PROT)
    sev_rel = exp_cost(post, INJURY_CENTRAL, False) / exp_cost(pre, INJURY_CENTRAL, False)
    freq_rel = 0.38         # city-wide per-rider serious-injury fell ~62% over the decade (step 03A)
    print(f"  severity relativity (excl. fatal, central): {sev_rel:.3f}  ({100*(sev_rel-1):+.0f}% cost/collision)")
    print(f"  [context] city-wide per-rider frequency factor (step 03A, decade): {freq_rel:.2f} (-62%)")
    print(f"  pure-premium severity component multiplier on the treated territory: x{sev_rel:.3f}")
    print("\n  Reading: holding frequency aside (it needs local exposure), the severity")
    print("  mix shift alone cuts expected COST PER cyclist collision by"
          f" ~{100*(1-sev_rel):.0f}% on protected-lane segments — a clean, exposure-")
    print("  independent input to a territory severity relativity (report-4).")
    print("\n  CAVEAT: fatal-term version is noisier (rare fatals); see incl./excl. above.")


if __name__ == "__main__":
    main()
