"""
Spatial join: assign each cyclist-KSI event to its nearest cycling-network
segment, then a first before/after on the protected-lane (cycle-track) cohort.

No geopandas dependency: equirectangular local projection to metres (fine at
city scale, Toronto ~43.7 N) + vectorised point-to-segment distance.

Outputs ../data/ksi_joined.csv and prints the v1 descriptive result.

CAVEATS (v1, deliberately unadjusted):
  * KSI coords are offset to nearest intersection (privacy) -> ~intersection
    spatial precision; we pool by cohort, not per-segment.
  * Counts are NOT yet exposure-adjusted. Ling & Cherry show ridership can rise
    post-install, so raw count drops UNDERSTATE and raw rises may be artefacts.
    Exposure (cordon/counter data) comes in step 03.
"""
import json, os, math, csv
import numpy as np
import pandas as pd

DATA = os.path.join(os.path.dirname(__file__), "..", "data")
LAT0, LON0 = 43.70, -79.40            # Toronto centroid for the local projection
MX = 111320 * math.cos(math.radians(LAT0))   # metres per degree lon
MY = 110540                                    # metres per degree lat


def project(lon, lat):
    return (np.asarray(lon) - LON0) * MX, (np.asarray(lat) - LAT0) * MY


def load_network_edges():
    """Return edge endpoint arrays (metres) + per-edge segment attributes."""
    d = json.load(open(os.path.join(DATA, "cycling_network_raw.json")))
    recs = d["result"]["records"]
    ax, ay, bx, by, segidx = [], [], [], [], []
    attrs = []
    for i, r in enumerate(recs):
        attrs.append({
            "SEGMENT_ID": r["SEGMENT_ID"],
            "INSTALLED": r["INSTALLED"],
            "UPGRADED": r["UPGRADED"],
            "INFRA": r["INFRA_HIGHORDER"].strip(),
            "STREET": r["STREET_NAME"].strip(),
        })
        geom = json.loads(r["geometry"]) if isinstance(r["geometry"], str) else r["geometry"]
        coords = geom["coordinates"]
        if geom["type"] == "MultiLineString":
            lines = coords
        else:
            lines = [coords]
        for line in lines:
            for p, q in zip(line[:-1], line[1:]):
                axx, ayy = project(p[0], p[1]); bxx, byy = project(q[0], q[1])
                ax.append(axx); ay.append(ayy); bx.append(bxx); by.append(byy)
                segidx.append(i)
    return (np.array(ax), np.array(ay), np.array(bx), np.array(by),
            np.array(segidx), attrs)


def point_seg_dist(px, py, ax, ay, bx, by):
    """Vectorised distance from one point to many segments (all in metres)."""
    abx, aby = bx - ax, by - ay
    apx, apy = px - ax, py - ay
    denom = abx * abx + aby * aby
    t = np.where(denom > 0, (apx * abx + apy * aby) / denom, 0.0)
    t = np.clip(t, 0.0, 1.0)
    cx, cy = ax + t * abx, ay + t * aby
    return np.hypot(px - cx, py - cy)


def main():
    ax, ay, bx, by, segidx, attrs = load_network_edges()
    print(f"network: {len(attrs)} segments, {len(ax)} edges")

    df = pd.read_csv(os.path.join(DATA, "cyclist_ksi.csv"))
    ev = df.drop_duplicates(["DATE_ISO", "LATITUDE", "LONGITUDE"]).copy()
    ev = ev[ev["LATITUDE"].notna()].reset_index(drop=True)
    ex, ey = project(ev["LONGITUDE"].values, ev["LATITUDE"].values)

    nearest_seg, nearest_dist = [], []
    for i in range(len(ev)):
        d = point_seg_dist(ex[i], ey[i], ax, ay, bx, by)
        j = int(np.argmin(d))
        nearest_seg.append(segidx[j]); nearest_dist.append(float(d[j]))
    ev["seg_idx"] = nearest_seg
    ev["dist_m"] = np.round(nearest_dist, 1)
    for k in ("INSTALLED", "INFRA", "STREET"):
        ev[f"seg_{k}"] = [attrs[s][k] for s in ev["seg_idx"]]

    ev.to_csv(os.path.join(DATA, "ksi_joined.csv"), index=False)
    print("\ndistance of KSI event to nearest cycling segment (m):")
    for thr in (15, 25, 50, 100):
        print(f"  within {thr:3d} m: {(ev.dist_m <= thr).sum():4d} / {len(ev)}")

    # ---- v1 before/after on the protected-lane cohort ----
    PROT = {"Cycle Track", "Bi-Directional Cycle Track", "Cycle Track - Contraflow"}
    R, W = 30.0, 4            # buffer metres, half-window years
    near = ev[ev.dist_m <= R].copy()
    rows = []
    for yr in range(2016, 2022):                     # need 4y pre & post in 2010-2023
        seg_ids = {a["SEGMENT_ID"] for a in attrs
                   if a["INFRA"] in PROT and a["INSTALLED"] == yr}
        idxs = [i for i, a in enumerate(attrs) if a["SEGMENT_ID"] in seg_ids]
        coh = near[near.seg_idx.isin(idxs)]
        pre = coh[(coh.YEAR >= yr - W) & (coh.YEAR < yr)].shape[0]
        post = coh[(coh.YEAR >= yr) & (coh.YEAR < yr + W)].shape[0]
        rows.append((yr, len(seg_ids), pre, post))
    res = pd.DataFrame(rows, columns=["install_yr", "n_segments", "ksi_pre4y", "ksi_post4y"])
    print("\n=== v1 before/after: cycle-track cohorts, KSI within 30 m, 4y pre vs post ===")
    print(res.to_string(index=False))
    tp, ta = res.ksi_pre4y.sum(), res.ksi_post4y.sum()
    print(f"\nPOOLED: {tp} KSI pre -> {ta} post  (raw change {100*(ta-tp)/max(tp,1):+.0f}%)")
    print("NB: unadjusted for exposure or regression-to-mean. Indicative only.")


if __name__ == "__main__":
    main()
