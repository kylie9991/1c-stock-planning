"""Independent reconciliation of every product and horizon, standard library only."""
import csv
from math import ceil
from pathlib import Path

def read(name):
    with Path(__file__).with_name(name).open(encoding="utf-8-sig", newline="") as src:
        return list(csv.reader(src, delimiter=";"))[1:]

rows = read("stock.csv")
inputs = {r[0]:r[1:] for r in rows}
assert rows and len(inputs) == len(rows)
seen = set()
totals = {d:[0,0,0] for d in (7,14,21)}
for code, title, *values in read("plan.csv"):
    d, ta, tb, ab, ba, qa, qb, before, after = map(int,values)
    assert (code,d) not in seen and inputs[code][0] == title
    seen.add((code,d))
    a, ha, b, hb, price, pack = map(int, inputs[code][1:])
    assert (ta,tb) == (ceil(ha*d/30),ceil(hb*d/30))
    assert min(ab,ba,qa,qb)>=0 and not ab*ba
    assert ab+ba == min(max(0,a-ta)+max(0,b-tb),max(0,ta-a)+max(0,tb-b))
    for on_hand, target, order in [(a-ab+ba,ta,qa),(b-ba+ab,tb,qb)]:
        assert on_hand>=0 and on_hand+order>=target
        assert order%pack==0 and (order==0 or on_hand+order-pack<target)
    assert before == price*pack*sum(ceil(max(0,x)/pack) for x in [ta-a,tb-b])
    assert after == (qa+qb)*price <= before
    for j,x in enumerate((ab+ba,before,after)):
        totals[d][j]+=x
assert seen == {(c,d) for c in inputs for d in totals}
for d,(moves,x,y) in totals.items():
    print(d,moves,x,y,x-y)
