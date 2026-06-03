"""
Empirical-Bayes before/after (Hauer method) for the cyclist-collision frequency
effect of protected vs painted lanes.

EB fixes the two flaws of the naive before/after:
  * regression-to-mean (RTM) — treated sites often chosen BECAUSE they had crashes;
  * background time trend — via a comparison group of stable-infrastructure segments.

It does NOT fix the exposure (local ridership surge) problem — EB corrects RTM and
trend, not the denominator. So this run's purpose is precisely to ISOLATE those:
if protected-lane CMF stays >1 after EB, the "increase" is neither RTM nor trend —
it is exposure, the missing local-count data. That is the rigorous version of the
step-05 cautionary finding.

SPF: expected collisions per segment-year proportional to segment length (the only
exposure proxy in open data; crude but first-order). Dispersion k by NB method of
moments. Comparison group = segments installed <=2013 (stable infra) -> temporal
ratio r between each cohort's before & after windows.
"""
import os, json, math
import numpy as np
import pandas as pd
import geo

DATA = geo.DATA
PROT = {"Cycle Track", "Bi-Directional Cycle Track", "Cycle Track - Contraflow"}
PAINT = {"Bike Lane", "Bike Lane - Contraflow", "Bike Lane - Buffered"}
R, W = 30.0, 3
YMIN, YMAX = 2014, 2025


def seg_lengths_m():
    d = json.load(open(os.path.join(DATA, "cycling_network_raw.json")))["result"]["records"]
    L = {}
    for i, r in enumerate(d):
        g = json.loads(r["geometry"]) if isinstance(r["geometry"], str) else r["geometry"]
        lines = g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]
        tot = 0.0
        for line in lines:
            for p, q in zip(line[:-1], line[1:]):
                px, py = geo.project(p[0], p[1]); qx, qy = geo.project(q[0], q[1])
                tot += math.hypot(px - qx, py - qy)
        L[i] = tot
    return L


def main():
    net = geo.load_network(); attrs = net[5]
    length = seg_lengths_m()
    df = pd.read_csv(os.path.join(DATA, "collisions_joined.csv"))
    df = df[(df.dist_m <= R) & df.OCC_YEAR.between(YMIN, YMAX)]
    # per-segment per-year counts
    cnt = df.groupby(["seg_idx", "OCC_YEAR"]).size()

    def seg_count(i, y0, y1):
        return int(sum(cnt.get((i, y), 0) for y in range(y0, y1)))

    install = {i: attrs[i]["INSTALLED"] for i in range(len(attrs))}
    infra = {i: attrs[i]["INFRA"] for i in range(len(attrs))}
    ref = [i for i in range(len(attrs)) if install[i] and install[i] <= 2013]

    # ---- SPF rate c (collisions per metre per year) on reference segments ----
    ref_coll = sum(seg_count(i, YMIN, YMAX + 1) for i in ref)
    ref_expo = sum(length[i] * (YMAX - YMIN + 1) for i in ref)
    c = ref_coll / ref_expo
    # dispersion k via NB method of moments on reference segment-year counts
    vals = [cnt.get((i, y), 0) for i in ref for y in range(YMIN, YMAX + 1)]
    mu, var = np.mean(vals), np.var(vals)
    k = mu * mu / (var - mu) if var > mu else 10.0
    print(f"SPF: {c*1000:.3f} collisions / km / yr (ref n={len(ref)} segs, "
          f"{ref_coll} coll); NB dispersion k={k:.2f}")

    # reference collisions by calendar year -> comparison temporal trend
    ref_by_yr = {y: sum(cnt.get((i, y), 0) for i in ref) for y in range(YMIN, YMAX + 1)}

    def eb_cmf(group, label):
        lam = 0.0; Pi = 0.0; varPi = 0.0; raw_pre = 0; raw_post = 0
        for i in range(len(attrs)):
            if infra[i] not in group or not (2017 <= install[i] <= 2022):
                continue
            Y = install[i]
            xb = seg_count(i, Y - W, Y); xa = seg_count(i, Y, Y + W)
            raw_pre += xb; raw_post += xa
            P = c * length[i] * W                      # SPF predicted before-period count
            w = 1.0 / (1.0 + P / k)                     # EB weight
            m = w * P + (1 - w) * xb                    # EB-adjusted before
            rb = sum(ref_by_yr[y] for y in range(Y - W, Y))
            ra = sum(ref_by_yr[y] for y in range(Y, Y + W))
            r = ra / rb if rb else 1.0                  # comparison-group temporal ratio
            pi = m * r                                  # predicted after-if-untreated
            lam += xa; Pi += pi; varPi += (r ** 2) * m * (1 - w)
        theta = lam / Pi
        cmf = theta / (1 + varPi / Pi ** 2)
        var_cmf = cmf ** 2 * (1 / lam + varPi / Pi ** 2) / (1 + varPi / Pi ** 2) ** 2
        se = math.sqrt(var_cmf)
        print(f"\n[{label}]  raw {raw_pre}->{raw_post} ({100*(raw_post-raw_pre)/max(raw_pre,1):+.0f}%)")
        print(f"  EB predicted after-if-untreated = {Pi:.1f}; observed after = {lam:.0f}")
        print(f"  EB CMF = {cmf:.2f}  ({100*(cmf-1):+.0f}%)  95% CI [{cmf-1.96*se:.2f}, {cmf+1.96*se:.2f}]")
        return cmf

    print("\n" + "=" * 64)
    print("EB before/after — cyclist-collision FREQUENCY (RTM + trend corrected)")
    print("=" * 64)
    eb_cmf(PROT, "PROTECTED (cycle track)")
    eb_cmf(PAINT, "PAINTED (bike lane)")
    print("\nNB: CMF<1 = fewer collisions than expected-if-untreated. EB removes RTM &")
    print("background trend but NOT the local ridership surge -> a residual CMF>1 on")
    print("protected lanes is the EXPOSURE artifact, now with RTM/trend ruled out.")


if __name__ == "__main__":
    main()
