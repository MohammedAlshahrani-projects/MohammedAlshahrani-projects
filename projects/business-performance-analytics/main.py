import csv,json
from decimal import Decimal
from collections import defaultdict
from pathlib import Path
BASE=Path(__file__).resolve().parent
def metrics(rows):
    rows=list(rows);seen=set()
    for r in rows:
        k=r['order_id'];a=Decimal(r['amount_sar'])
        if not k or k in seen or r['status'] not in {'completed','pending','cancelled'} or not a.is_finite() or a<0:raise ValueError('Invalid order')
        seen.add(k)
    def summarize(group):
        n=len(group);done=[r for r in group if r['status']=='completed'];cancel=sum(r['status']=='cancelled' for r in group);pending=n-len(done)-cancel
        revenue=sum((Decimal(r['amount_sar']) for r in done),Decimal(0))
        return {'orders':n,'revenue_sar':format(revenue,'.2f'),'completion_pct':round(len(done)*100/n,2) if n else None,'cancellation_pct':round(cancel*100/n,2) if n else None,'pending_pct':round(pending*100/n,2) if n else None}
    by=defaultdict(list)
    for r in rows:by[r['channel']].append(r)
    return {'overall':summarize(rows),'channels':{k:summarize(v) for k,v in sorted(by.items())}}
if __name__=='__main__':
    with (BASE/'data/orders.csv').open() as f: result=metrics(csv.DictReader(f))
    out=BASE/'output';out.mkdir(exist_ok=True);(out/'performance.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
