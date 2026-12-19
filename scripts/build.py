"""Build data/*.csv from archive/guinea-worm-cases.csv.
    python3 scripts/build.py        (standard library only)

guinea-worm-cases.csv keeps the countries that reported at least one case in any year, one row per
country and year in the source (the source records 0 both for reported zeros and for years with
no report). world.csv is the world total per year and the
sum of the country rows, and the number of countries reporting cases. The world total is the source's;
before 1989 it is higher than the sum of countries because some early country figures are missing.
Countries with no case in any year are left out. Stops if the header changes, the world total differs
from the sum of countries from 1989 on, or a value is not a whole number.
"""
import collections, csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
with open(ROOT / "archive" / "guinea-worm-cases.csv", newline="") as f:
    r = csv.DictReader(f)
    if r.fieldnames != ["entity", "code", "year", "guinea_worm_reported_cases"]:
        raise SystemExit(f"build: header changed: {r.fieldnames}")
    rows = list(r)
for x in rows:
    v = float(x["guinea_worm_reported_cases"])
    if v != int(v) or v < 0:
        raise SystemExit(f"build: not a count: {x}")
    x["n"] = int(v)
countries = [x for x in rows if len(x["code"]) == 3]
world = {int(x["year"]): x["n"] for x in rows if x["entity"] == "World"}
ever = {x["code"] for x in countries if x["n"] > 0}
by = collections.defaultdict(lambda: [0, 0])
for x in countries:
    by[int(x["year"])][0] += x["n"]
    by[int(x["year"])][1] += x["n"] > 0
for y, (total, _) in by.items():
    if y >= 1989 and world.get(y) != total:
        raise SystemExit(f"build: {y}: world {world.get(y)} != sum of countries {total}")


def write(path, header, out):
    with open(ROOT / "data" / path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(out)
    print(f"data/{path}: {len(out)} rows")


write("guinea-worm-cases.csv", ["country_code", "country", "year", "cases"],
      sorted([[x["code"], x["entity"], int(x["year"]), x["n"]] for x in countries if x["code"] in ever]))
write("world.csv", ["year", "cases", "sum_of_countries", "countries_with_cases"], [[y, world[y], *by[y]] for y in sorted(by)])
