"""Build data/*.csv from the US Census Bureau International Database (IDB).
Download first (85 MB, not kept in the repo): curl -o idbzip.zip https://www.census.gov/data-tools/demo/data/idb/dataset/idbzip.zip
Also needs archive/country-names.csv (GENC code -> name). Run: python3 scripts/build.py path/to/idbzip.zip"""
import csv, io, sys, zipfile
from collections import defaultdict

names = {r["code"]: r["name"] for r in csv.DictReader(open("archive/country-names.csv", encoding="utf-8"))}
KEEP = {"POP": "population", "GR": "growth_rate_pct", "BIRTHS": "births", "DEATHS": "deaths",
        "NIM": "net_migrants", "TFR": "fertility_rate", "E0": "life_expectancy", "MEDAGE": "median_age"}

rows = []
with zipfile.ZipFile(sys.argv[1] if len(sys.argv) > 1 else "idbzip.zip") as z, z.open("idb5yr.txt") as f:
    text = io.TextIOWrapper(f, encoding="utf-8")
    header = next(text).lstrip("#").rstrip("\n").split("|")
    ix = {k: header.index(k) for k in ["YR", "GEO_ID", *KEEP]}
    for line in text:
        v = line.rstrip("\n").split("|")
        geo = v[ix["GEO_ID"]]
        if not geo.startswith("W140000WO"):  # country level only; other prefixes are subnational
            continue
        code = geo[len("W140000WO"):]
        rows.append({"year": int(v[ix["YR"]]), "country_code": code, "country": names[code],
                     **{out: v[ix[k]] for k, out in KEEP.items()}})

rows.sort(key=lambda r: (r["year"], r["country"]))
cols = ["year", "country_code", "country", *KEEP.values()]
with open("data/countries.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, cols, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)

world = defaultdict(int)
count = defaultdict(int)
for r in rows:
    world[r["year"]] += int(r["population"])
    count[r["year"]] += 1
with open("data/world.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "population", "population_billions", "change", "change_pct", "countries"])
    for y in sorted(world):
        p0 = world.get(y - 1)
        w.writerow([y, world[y], f"{world[y] / 1e9:.3f}", world[y] - p0 if p0 else "", f"{100 * (world[y] / p0 - 1):.3f}" if p0 else "", count[y]])
print(len(rows), "country rows;", min(world), "to", max(world))
