"""One-level, same-unit estimate for a finished item. Python 3.10+."""
from decimal import Decimal as D
import csv,sys

def estimate(lines):
    total=D(0)
    for row in lines:
        qty,price,loss=(D(str(row[k])) for k in ('qty','unit_cost','loss_pct'))
        if not all(v.is_finite() for v in (qty,price,loss)) or qty<=0 or price<0 or not 0<=loss<100:
            raise ValueError('Check quantity, price and yield')
        total+=qty*price/(1-loss/100)
    return total

if __name__=='__main__':
    with open(sys.argv[1],encoding='utf-8-sig',newline='') as f:
        print(f'Cost per unit USD {estimate(csv.DictReader(f)):.2f}')
