"""
Download ALL cyclist-involved collisions (all severities) from the Toronto Police
ASR Traffic Collisions dataset -> ~15x the KSI events, for statistical power.

Occurrence-level (already deduped), geocoded (intersection-offset), with severity
flags (FATALITIES / INJURY_COLLISIONS / PD_COLLISIONS) and a BICYCLE involvement
flag. CKAN datastore, filtered to BICYCLE=YES, paginated.
"""
import json, os, urllib.parse, urllib.request, time, csv

DATA = os.path.join(os.path.dirname(__file__), "..", "data")
RID = "4ad77de0-a9e0-4725-95d9-dbce6776d6cf"
BASE = "https://ckan0.cf.opendata.inter.prod-toronto.ca/api/3/action/datastore_search"
FIELDS = ["_id", "OCC_DATE", "OCC_YEAR", "LAT_WGS84", "LONG_WGS84",
          "FATALITIES", "INJURY_COLLISIONS", "FTR_COLLISIONS", "PD_COLLISIONS",
          "BICYCLE", "AUTOMOBILE"]


def main():
    out, offset, page = [], 0, 5000
    while True:
        params = {
            "resource_id": RID,
            "filters": json.dumps({"BICYCLE": "YES"}),
            "fields": ",".join(FIELDS),
            "limit": page, "offset": offset,
        }
        url = f"{BASE}?{urllib.parse.urlencode(params)}"
        with urllib.request.urlopen(url, timeout=90) as r:
            res = json.load(r)["result"]
        recs = res["records"]
        out.extend(recs)
        if len(recs) < page:
            break
        offset += len(recs)
        time.sleep(0.2)
    # parse year from epoch-ms OCC_DATE if OCC_YEAR missing
    for r in out:
        if not r.get("OCC_YEAR") and r.get("OCC_DATE"):
            r["OCC_YEAR"] = time.gmtime(r["OCC_DATE"] / 1000).tm_year
    cols = FIELDS
    with open(os.path.join(DATA, "cyclist_collisions_all.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader(); w.writerows(out)
    print(f"wrote {len(out)} cyclist collisions -> cyclist_collisions_all.csv")


if __name__ == "__main__":
    main()
