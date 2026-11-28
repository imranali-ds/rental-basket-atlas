"""Calculate all directed pair rules and independently check the counts in SQLite."""
import csv
import json
import sqlite3
from itertools import permutations
from collections import Counter
from pathlib import Path

root = Path(__file__).parent
singles = Counter()
pairs = Counter()
db = sqlite3.connect(':memory:')
db.execute('CREATE TABLE lines(basket INTEGER, item TEXT, PRIMARY KEY(basket,item))')
seen = set()
with (root/'baskets.csv').open() as stream:
    for row in csv.DictReader(stream):
        key = int(row['basket_id'])
        assert key not in seen
        seen.add(key)
        items = row['items'].split('|')
        assert len(set(items)) == len(items) and all(items)
        singles.update(items)
        pairs.update(permutations(items, 2))
        db.executemany('INSERT INTO lines VALUES(?,?)', [(key,i) for i in items])

total = len(seen)
sql_counts = dict(db.execute('SELECT item, COUNT(*) FROM lines GROUP BY item'))
assert sql_counts == singles
sql_pairs = {(a,b): n for a,b,n in db.execute("""
    SELECT a.item, b.item, COUNT(*) FROM lines a JOIN lines b USING(basket)
    WHERE a.item != b.item GROUP BY a.item,b.item""")}
assert total == db.execute('SELECT COUNT(DISTINCT basket) FROM lines').fetchone()[0]
rules = []
for a,b in permutations(sorted(singles), 2):
    count = pairs[a,b]
    assert count == sql_pairs.get((a,b),0)
    rules.append(dict(anchor=a, companion=b, count=count, support=count/total,
                      confidence=count/singles[a], lift=count*total/(singles[a]*singles[b])))
result = dict(baskets=total, counts=singles, rules=rules)
(root/'results.json').write_text(json.dumps(result,indent=2)+'\n')
print('Checked',len(rules),'directed pairs across',total,'baskets.')
for rule in rules:
    if rule['anchor']=='Audio recorder':
        print(rule['companion'],rule['count'],round(rule['confidence'],3),round(rule['lift'],3))
print(singles)
