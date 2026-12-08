import csv
from collections import Counter
from pathlib import Path

with (Path(__file__).parent / 'risk-register.csv').open(newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

def priority(score):
    return 'Critical' if score >= 20 else 'High' if score >= 13 else 'Medium' if score >= 5 else 'Low'

ids = set()
for row in rows:
    assert row['id'] not in ids, row['id']
    ids.add(row['id'])
    for prefix in ('', 'residual_'):
        l, i, s = (int(row[prefix + k]) for k in ('likelihood', 'impact', 'score'))
        assert 1 <= l <= 5 and 1 <= i <= 5 and l*i == s, row['id']
    assert priority(int(row['score'])) == row['priority'], row['id']
print(f'Validated {len(rows)} risks')
print('Current:', dict(Counter(r['priority'] for r in rows)))
print('Projected residual:', dict(Counter(priority(int(r['residual_score'])) for r in rows)))
