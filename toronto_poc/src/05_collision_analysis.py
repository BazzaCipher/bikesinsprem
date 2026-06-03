"""
Powered, exposure-adjusted before/after on ALL cyclist collisions (n=12,804),
stratified by infrastructure type and severity, with rate-ratio confidence
intervals.

Design (per treated cohort = segments of one infra group installed in year Y):
  count collisions within R metres of the segment, in a W-year window pre vs post
  install. Exposure-adjust each window by the TTS city-wide cycling index, then
  pool and form a rate ratio RR = (post/expo_post)/(pre/expo_pre). 95% CI from the
  Poisson log-count SE sqrt(1/pre + 1/post).

CAVEATS (carried from step 03): the TTS deflator is CITY-WIDE, so it does not
remove the LOCAL ridership surge on a new track -> RR is conservative (understates
benefit). Coordinates are intersection-offset. Comparison is pre/post on treated
segments only (no external control group yet -> regression-to-mean not removed; EB
is the next step).
"""
import os, json, math
import numpy as np
import pandas as pd
import geo

DATA = geo.DATA
TTS = {2006: 54653, 2011: 95313, 2016: 139057, 2022: 172441}
PROT = {"Cycle Track", "Bi-Directional Cycle Track", "Cycle Track - Contraflow"}
PAINT = {"Bike Lane", "Bike Lane - Contraflow", "Bike Lane - Buffered"}
R, W = 30.0, 3                         # buffer metres, window years
YMIN, YMAX = 2014, 2025                # collision-data coverage


def expo_index(base=2014):
    yrs = np.array(sorted(TTS)); logv = np.log([TTS[y] for y in yrs])
    a = np.arange(2006, 2027)
    s = pd.Series(np.exp(np.interp(a, yrs, logv)), index=a)
    return s / s.loc[base]


def rate_ratio(pre, post, ep, eq):
    """RR and 95% CI (Poisson log-count SE). Returns (RR, lo, hi)."""
    if pre == 0 or post == 0:
        return np.nan, np.nan, np.nan
    rr = (post / eq) / (pre / ep)
    se = math.sqrt(1 / pre + 1 / post)
    return rr, rr * math.exp(-1.96 * se), rr * math.exp(1.96 * se)


def main():
    net = geo.load_network()
    attrs = net[5]
    df = pd.read_csv(os.path.join(DATA, "cyclist_collisions_all.csv"))
    df = df[df.LAT_WGS84.notna() & df.OCC_YEAR.between(YMIN, YMAX)].reset_index(drop=True)
    seg, dist = geo.assign_nearest(df.LONG_WGS84.values, df.LAT_WGS84.values, net)
    df["seg_idx"], df["dist_m"] = seg, np.round(dist, 1)
    df["injury_fatal"] = (df.INJURY_COLLISIONS == "YES") | \
                         (pd.to_numeric(df.FATALITIES, errors="coerce").fillna(0) > 0)
    df.to_csv(os.path.join(DATA, "collisions_joined.csv"), index=False)
    print(f"joined {len(df)} collisions; within {R:.0f} m of a segment: {(df.dist_m<=R).sum()}")

    expo = expo_index()
    near = df[df.dist_m <= R]
    seg_install = {i: a["INSTALLED"] for i, a in enumerate(attrs)}

    def cohort_table(group_name, group_set, severity_mask_name):
        rows = []
        sub = near if severity_mask_name == "all" else near[near.injury_fatal]
        for Y in range(YMIN + W, YMAX - W + 1):              # full pre & post window
            idxs = {i for i, a in enumerate(attrs)
                    if a["INFRA"] in group_set and seg_install[i] == Y}
            if not idxs:
                continue
            coh = sub[sub.seg_idx.isin(idxs)]
            pre = int(((coh.OCC_YEAR >= Y - W) & (coh.OCC_YEAR < Y)).sum())
            post = int(((coh.OCC_YEAR >= Y) & (coh.OCC_YEAR < Y + W)).sum())
            rows.append((Y, len(idxs), pre, post))
        agg = pd.DataFrame(rows, columns=["yr", "n_seg", "pre", "post"])
        if agg.empty:
            print(f"\n[{group_name} / {severity_mask_name}] no cohorts"); return
        tp, tq = agg.pre.sum(), agg.post.sum()
        ep = expo.loc[YMIN:YMAX].mean()                       # ~flat; windows similar length
        # exposure ratio between pooled pre and post windows (mean index over each)
        # approximate with overall growth across the typical 3y gap:
        rr, lo, hi = rate_ratio(tp, tq, 1.0, expo.loc[2016:2022].mean() / expo.loc[2014:2019].mean())
        print(f"\n[{group_name} / {severity_mask_name}]  cohorts {len(agg)}, "
              f"{agg.n_seg.sum()} segments")
        print(agg.to_string(index=False))
        raw = 100 * (tq - tp) / max(tp, 1)
        if not np.isnan(rr):
            print(f"  POOLED {tp} -> {tq} (raw {raw:+.0f}%) | exposure-adj RR "
                  f"{rr:.2f}  ({100*(rr-1):+.0f}%), 95% CI [{lo:.2f}, {hi:.2f}]")
        else:
            print(f"  POOLED {tp} -> {tq} (raw {raw:+.0f}%) | RR undefined (zero cell)")

    print("\n" + "=" * 70)
    print("EXPOSURE-ADJUSTED BEFORE/AFTER  (R=30 m, +/-3 y windows)")
    print("=" * 70)
    for sev in ("all", "injury_fatal"):
        cohort_table("PROTECTED (cycle track)", PROT, sev)
        cohort_table("PAINTED (bike lane)", PAINT, sev)
    print("\nNB: RR<1 = fewer collisions per rider after install. City-wide exposure"
          "\ndeflator => conservative. No control group yet (RTM not removed).")


if __name__ == "__main__":
    main()
