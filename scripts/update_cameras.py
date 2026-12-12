#!/usr/bin/env python3
"""Refresh la.geojson from LADOT's public ArcGIS feed.

Run weekly by .github/workflows/update-cameras.yml. Finds the newest
"ApprovedLocations_*_view" service (LADOT publishes a new one when the list
changes), downloads it, and rewrites la.geojson only if the cameras changed.
Prints a short summary (used as the commit message) and exits non-zero on
any suspicious result so the workflow fails loudly instead of committing junk.
"""
import json, re, sys, urllib.parse, urllib.request

ROOT = "https://services.arcgis.com/G3nmNsarwQblLhip/arcgis/rest/services"
OUT = "la.geojson"
UA = {"User-Agent": "road-watch-updater"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.load(r)


def newest_service():
    names = [s["name"] for s in get(ROOT + "?f=json")["services"]]
    cands = [n for n in names if re.fullmatch(r"ApprovedLocations_\d{8}(_view)?", n)]
    if not cands:
        sys.exit("No ApprovedLocations_* service found")
    # names end in MMDDYYYY; sort by that date
    key = lambda n: (lambda m: (m[2], m[0], m[1]))(re.search(r"_(\d{2})(\d{2})(\d{4})", n).groups())
    cands.sort(key=lambda n: (key(n), n.endswith("_view")))
    return cands[-1]


def fetch(service):
    q = urllib.parse.urlencode({"where": "1=1", "outFields": "*", "outSR": 4326, "f": "geojson"})
    return get(f"{ROOT}/{service}/FeatureServer/0/query?{q}")


def norm(fc):
    """Only what the app uses, in a stable order, so cosmetic feed changes don't count."""
    feats = []
    for f in fc["features"]:
        p = f.get("properties") or {}
        feats.append({"type": "Feature", "geometry": f["geometry"],
                      "properties": {k: p.get(k) for k in ("StreetName", "XStreet1", "XStreet2", "speed_limi") if p.get(k) is not None}})
    feats.sort(key=lambda f: json.dumps(f["geometry"]["coordinates"])[:200])
    return {"type": "FeatureCollection", "features": feats}


def label(f):
    p = f["properties"]
    return f'{p.get("StreetName", "?")} ({p.get("XStreet1", "?")} to {p.get("XStreet2", "?")})'


def main():
    service = newest_service()
    new = norm(fetch(service))
    n = len(new["features"])
    try:
        old = json.load(open(OUT))
    except FileNotFoundError:
        old = {"features": []}
    o = len(old["features"])
    if n < 20 or (o and n < o * 0.5):
        sys.exit(f"Refusing to update: feed has {n} segments, current file has {o}")
    if json.dumps(new, sort_keys=True) == json.dumps(old, sort_keys=True):
        print(f"No change ({n} segments, {service})", file=sys.stderr)
        return
    old_l, new_l = {label(f) for f in old["features"]}, {label(f) for f in new["features"]}
    added, removed = sorted(new_l - old_l), sorted(old_l - new_l)
    with open(OUT, "w") as fh:
        json.dump(new, fh, separators=(",", ":"))
    lines = [f"Update LA cameras: {n} segments (was {o})", "", f"Source: {service}"]
    lines += [f"+ {a}" for a in added[:20]] + [f"- {r}" for r in removed[:20]]
    open("commit-message.txt", "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


main()
