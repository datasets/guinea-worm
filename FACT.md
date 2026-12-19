# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
w={int(x['year']):x for x in csv.DictReader(open('data/world.csv'))}
c=list(csv.DictReader(open('data/guinea-worm-cases.csv')))
print({y:w[y]['cases'] for y in (1988,1989,2011,2012,2015,2019,2025)}, min(int(w[y]['cases']) for y in range(2015,2026)), max(int(w[y]['cases']) for y in range(2015,2026)))
print(w[1989]['countries_with_cases'], [(x['country'],x['cases']) for x in c if x['year'] in ('1989','2025') and int(x['cases'])>0 and (x['year']=='2025' or int(x['cases'])>100000)])
print(len(c), len({x['country'] for x in c}))
PY
```

Expected: 1988 758,217; 1989 892,055 (Nigeria 640,008, Ghana 179,556); 2011 1,058; 2012 542; 2015 22; 2019 54; 2025 10 (Chad 4, Ethiopia 4, South Sudan 2). 2015-2025 range 10 to 54. 15 countries with cases in 1989. 1,012 country rows, 22 countries.
