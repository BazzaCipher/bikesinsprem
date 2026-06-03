"""
Toronto cycling-infrastructure POC — data acquisition.

Pulls the two open datasets the before/after design needs:
  1. Toronto Police CYCLIST_KSI  (cyclist killed-or-seriously-injured collisions)
  2. City of Toronto Cycling Network (segments with INSTALLED year + infra type)

Both are open data. Outputs flat CSV/JSON into ../data/.
Re-runnable; overwrites.
"""
import json, time, urllib.parse, urllib.request, os, csv

DATA = os.path.join(os.path.dirname(__file__), "..", "data")
os.makedirs(DATA, exist_ok=True)

KSI_URL = ("https://services.arcgis.com/S9th0jAJ7bqgIRjw/arcgis/rest/services/"
           "CYCLIST_KSI/FeatureServer/0/query")
KSI_FIELDS = ["ACCNUM", "DATE", "LATITUDE", "LONGITUDE", "ACCLASS", "IMPACTYPE",
              "INVTYPE", "INJURY", "ROAD_CLASS", "ACCLOC"]


def _get(url, params):
    q = urllib.parse.urlencode(params)
    with urllib.request.urlopen(f"{url}?{q}", timeout=60) as r:
        return json.load(r)


def download_ksi():
    """Paginate the KSI feature service into a flat CSV."""
    out, offset, page = [], 0, 2000
    while True:
        d = _get(KSI_URL, {
            "where": "1=1",
            "outFields": ",".join(KSI_FIELDS),
            "returnGeometry": "false",
            "resultOffset": offset,
            "resultRecordCount": page,
            "f": "json",
        })
        feats = d.get("features", [])
        out.extend(f["attributes"] for f in feats)
        if not d.get("exceededTransferLimit") or not feats:
            break
        offset += len(feats)
        time.sleep(0.2)
    # epoch-ms DATE -> ISO date + year
    for r in out:
        ms = r.get("DATE")
        if ms is not None:
            t = time.gmtime(ms / 1000)
            r["DATE_ISO"] = time.strftime("%Y-%m-%d", t)
            r["YEAR"] = t.tm_year
        else:
            r["DATE_ISO"], r["YEAR"] = "", None
    cols = KSI_FIELDS + ["DATE_ISO", "YEAR"]
    with open(os.path.join(DATA, "cyclist_ksi.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(out)
    print(f"KSI: wrote {len(out)} party-rows -> cyclist_ksi.csv")
    return out


if __name__ == "__main__":
    download_ksi()
