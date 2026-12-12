# Fact check: uk-frequency-allocations

```sh
python3 scripts/build.py
python3 -c "import csv,collections;a=list(csv.DictReader(open('data/allocations.csv')));c=collections.Counter((r['lower_hz'],r['upper_hz']) for r in a if r['status']=='primary');print(len(c),sum(v>=2 for v in c.values()),max(c.values()))"   # 578 386 6
```
