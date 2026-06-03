"""
Exposure adjustment — turn raw KSI counts into KSI-per-rider.

WHY: step 02's raw +5% before/after is the Ling & Cherry trap — counts can stay
flat/rise because ridership rises after you build a cycle track. We need a
denominator.

EXPOSURE SOURCE: Toronto's open *count* data is too thin/misaligned for the
2016-2021 cohorts (1 permanent counter 2014-15; cordon ends 2014; short-term ATR
= 13 noisy multi-year sites ending 2018). So we use the standard city-wide
deflator: Transportation Tomorrow Survey all-purpose daily cycling trips, City of
Toronto (source: City of Toronto CC23.1a / TTS, 2024). All-trip, city-wide,
spans the window, ~3.2x growth 2006->2022.

HONEST LIMITS:
  * City-wide deflator removes the city-wide ridership-growth confound, NOT the
    *local* ridership surge on a newly built track (Ling & Cherry's 2.57x was ON
    the track). So this is a PARTIAL, conservative correction — it likely still
    understates the true per-rider safety gain.
  * TTS is trip/residence-based, not crash-location exposure.
  * KSI cohort cells are tiny -> the city-wide safety-in-numbers trend below is
    the statistically trustworthy result; the cohort before/after is indicative.
"""
import os
import numpy as np
import pandas as pd

DATA = os.path.join(os.path.dirname(__file__), "..", "data")

# TTS all-purpose daily cycling trips, City of Toronto (CC23.1a, 2024).
# 2006 mildly uncertain (PDF read issue); 2011/2016/2022 verified across sources.
TTS = {2006: 54653, 2011: 95313, 2016: 139057, 2022: 172441}


def exposure_index(base_year=2014):
    """Log-linear interpolate TTS to an annual index, normalised to base_year."""
    yrs = np.array(sorted(TTS))
    logv = np.log([TTS[y] for y in yrs])
    all_years = np.arange(2006, 2024)
    interp = np.exp(np.interp(all_years, yrs, logv))      # log-linear between anchors
    idx = pd.Series(interp, index=all_years)
    return idx / idx.loc[base_year]


def main():
    expo = exposure_index()
    print("=== City-wide cycling exposure index (TTS, 2014=1.00) ===")
    print(expo.loc[2010:2023].round(2).to_string())

    # ---- (A) city-wide safety-in-numbers: KSI per unit ridership over time ----
    df = pd.read_csv(os.path.join(DATA, "cyclist_ksi.csv"))
    ev = df.drop_duplicates(["DATE_ISO", "LATITUDE", "LONGITUDE"])
    ev = ev[ev["YEAR"].between(2010, 2023)]
    ksi_yr = ev.groupby("YEAR").size().reindex(range(2010, 2024), fill_value=0)
    rate = ksi_yr / expo.loc[2010:2023]            # KSI per (2014-equiv) rider-unit
    out = pd.DataFrame({"ksi": ksi_yr, "expo_idx": expo.loc[2010:2023].round(2),
                        "ksi_per_rider_idx": rate.round(1)})
    print("\n=== (A) City-wide cyclist-KSI per unit ridership (the robust result) ===")
    print(out.to_string())
    e0 = rate.loc[2010:2012].mean(); e1 = rate.loc[2018:2022].mean()
    print(f"\nper-rider KSI rate: 2010-12 avg {e0:.1f} -> 2018-22 avg {e1:.1f} "
          f"= {100*(e1-e0)/e0:+.0f}%  (raw KSI count over same spans: "
          f"{ksi_yr.loc[2010:2012].mean():.0f} -> {ksi_yr.loc[2018:2022].mean():.0f})")

    # ---- (B) cohort before/after, exposure-adjusted (indicative; sparse) ----
    j = pd.read_csv(os.path.join(DATA, "ksi_joined.csv"))
    # reproduce step-02 cohort logic with the joined file
    import json
    nd = json.load(open(os.path.join(DATA, "cycling_network_raw.json")))["result"]["records"]
    PROT = {"Cycle Track", "Bi-Directional Cycle Track", "Cycle Track - Contraflow"}
    seg_install = {i: r["INSTALLED"] for i, r in enumerate(nd)}
    seg_prot = {i for i, r in enumerate(nd) if r["INFRA_HIGHORDER"].strip() in PROT}
    R, W = 30.0, 4
    near = j[j.dist_m <= R]
    rows = []
    for yr in range(2016, 2022):
        idxs = {i for i in seg_prot if seg_install[i] == yr}
        coh = near[near.seg_idx.isin(idxs)]
        pre = coh[(coh.YEAR >= yr - W) & (coh.YEAR < yr)].shape[0]
        post = coh[(coh.YEAR >= yr) & (coh.YEAR < yr + W)].shape[0]
        ep = expo.loc[yr - W:yr - 1].mean(); eq = expo.loc[yr:yr + W - 1].mean()
        rows.append((yr, len(idxs), pre, post, round(pre / ep, 1), round(post / eq, 1)))
    res = pd.DataFrame(rows, columns=["yr", "n_seg", "ksi_pre", "ksi_post",
                                      "pre_per_rider", "post_per_rider"])
    print("\n=== (B) Cycle-track cohort before/after, exposure-adjusted (indicative) ===")
    print(res.to_string(index=False))
    rp, rq = res.pre_per_rider.sum(), res.post_per_rider.sum()
    cp, cq = res.ksi_pre.sum(), res.ksi_post.sum()
    print(f"\nPOOLED raw:  {cp} -> {cq}  ({100*(cq-cp)/max(cp,1):+.0f}%)")
    print(f"POOLED per-rider: {rp:.1f} -> {rq:.1f}  ({100*(rq-rp)/max(rp,1e-9):+.0f}%)")
    print("\nNB: (B) cells are tiny -> indicative only. (A) is the trustworthy signal.")
    print("Proper segment-level exposure needs site counts Toronto doesn't openly publish.")


if __name__ == "__main__":
    main()
