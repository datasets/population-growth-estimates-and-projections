"""Update the population estimates and projections from UN World Population Prospects.

Source: UN DESA Population Division, World Population Prospects (WPP), total population
by sex for all variants, published as one CSV. Estimates are the "Medium" rows before the
first projection year; each projection variant starts at the first projection year.

WPP is revised every two years: when a new revision is out, update WPP_REVISION.
"""
import csv
import gzip
import hashlib
import io
import json
import os
import urllib.request

WPP_REVISION = "2024"
SOURCE_URL = (
    "https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/"
    f"WPP{WPP_REVISION}_TotalPopulationBySex.csv.gz"
)
USER_AGENT = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"

# resource name -> WPP variant
VARIANTS = {
    "population-low-fertility": "Low",
    "population-medium-fertility": "Medium",
    "population-high-fertility": "High",
    "population-constant-fertility": "Constant fertility",
    "population-instant-replacement": "Instant replacement",
    "population-momentum": "Momentum",
    "population-zero-migration": "Zero migration",
    "population-constant-mortality": "Constant mortality",
    "population-no-change": "No change",
}
HEADER = ["Region", "Country Code", "Year", "Population"]


def fetch_rows():
    req = urllib.request.Request(SOURCE_URL, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=300) as resp:
        raw = gzip.decompress(resp.read())
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))


def main():
    rows = fetch_rows()
    # Keep the standard WPP locations (World, regions, income groups, countries): those with a SortOrder
    rows = [r for r in rows if r["SortOrder"].strip()]
    rows.sort(key=lambda r: (int(r["SortOrder"]), int(r["Time"])))
    first_projection_year = min(int(r["Time"]) for r in rows if r["Variant"] == "High")

    def out(r):
        region = "WORLD" if r["Location"] == "World" else r["Location"]
        return [region, r["LocID"], r["Time"], r["PopTotal"]]

    tables = {"population-estimates": [out(r) for r in rows
                                       if r["Variant"] == "Medium" and int(r["Time"]) < first_projection_year]}
    for name, variant in VARIANTS.items():
        tables[name] = [out(r) for r in rows
                        if r["Variant"] == variant and int(r["Time"]) >= first_projection_year]

    for name, table in tables.items():
        if len(table) < 5000:
            raise SystemExit(f"{name}: only {len(table)} rows; source format may have changed")

    with open("datapackage.json") as f:
        dp = json.load(f)
    by_name = {res["name"]: res for res in dp["resources"]}
    total_bytes = 0
    for name, table in tables.items():
        path = f"data/{name}.csv"
        with open(path, "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(HEADER)
            w.writerows(table)
        content = open(path, "rb").read()
        res = by_name[name]
        res["bytes"] = len(content)
        res["hash"] = hashlib.md5(content).hexdigest()
        if "dialect" in res:
            res["dialect"]["lineTerminator"] = "\n"
        total_bytes += len(content)
        print(f"{path}: {len(table)} rows")
    dp["bytes"] = total_bytes
    dp["count_of_rows"] = sum(len(t) for t in tables.values())
    dp.pop("hash", None)
    with open("datapackage.json", "w") as f:
        json.dump(dp, f, indent=2, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()
