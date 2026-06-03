"""Shared geometry helpers: local equirectangular projection (metres) + fast
nearest-segment assignment with a bounding-box prefilter."""
import json, os, math
import numpy as np

LAT0, LON0 = 43.70, -79.40
MX = 111320 * math.cos(math.radians(LAT0))
MY = 110540
DATA = os.path.join(os.path.dirname(__file__), "..", "data")


def project(lon, lat):
    return (np.asarray(lon, float) - LON0) * MX, (np.asarray(lat, float) - LAT0) * MY


def load_network():
    """Edge endpoint arrays (m), per-edge segment index, and per-segment attrs."""
    d = json.load(open(os.path.join(DATA, "cycling_network_raw.json")))
    recs = d["result"]["records"]
    ax, ay, bx, by, segidx, attrs = [], [], [], [], [], []
    for i, r in enumerate(recs):
        attrs.append({"SEGMENT_ID": r["SEGMENT_ID"], "INSTALLED": r["INSTALLED"],
                      "INFRA": r["INFRA_HIGHORDER"].strip(), "STREET": r["STREET_NAME"].strip()})
        g = json.loads(r["geometry"]) if isinstance(r["geometry"], str) else r["geometry"]
        lines = g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]
        for line in lines:
            for p, q in zip(line[:-1], line[1:]):
                px, py = project(p[0], p[1]); qx, qy = project(q[0], q[1])
                ax.append(px); ay.append(py); bx.append(qx); by.append(qy); segidx.append(i)
    return (np.array(ax), np.array(ay), np.array(bx), np.array(by),
            np.array(segidx), attrs)


def assign_nearest(lon, lat, net, prefilter_m=250.0):
    """For each point return (nearest segment index, distance m). BBox-prefiltered."""
    ax, ay, bx, by, segidx, _ = net
    mx, my = (ax + bx) / 2, (ay + by) / 2          # edge midpoints for prefilter
    px, py = project(lon, lat)
    seg_out = np.full(len(px), -1, int)
    dist_out = np.full(len(px), np.inf)
    for i in range(len(px)):
        m = (np.abs(mx - px[i]) < prefilter_m) & (np.abs(my - py[i]) < prefilter_m)
        if not m.any():
            m = np.ones(len(ax), bool)              # fallback: test all
        abx, aby = bx[m] - ax[m], by[m] - ay[m]
        apx, apy = px[i] - ax[m], py[i] - ay[m]
        den = abx * abx + aby * aby
        t = np.clip(np.where(den > 0, (apx * abx + apy * aby) / den, 0), 0, 1)
        cx, cy = ax[m] + t * abx, ay[m] + t * aby
        d = np.hypot(px[i] - cx, py[i] - cy)
        k = int(np.argmin(d))
        seg_out[i] = segidx[m][k]; dist_out[i] = d[k]
    return seg_out, dist_out
