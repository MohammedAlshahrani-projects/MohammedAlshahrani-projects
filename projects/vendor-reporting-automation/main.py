import csv,json
from collections import Counter
from decimal import Decimal
from pathlib import Path
BASE=Path(__file__).resolve().parent

def reconcile(vendor, warehouse):
    source={}
    for r in warehouse:
        k=r['transaction_id']
        if not k or k in source: raise ValueError('Missing or duplicate warehouse key')
        source[k]=Decimal(r['amount_sar'])
    results=[];seen=set()
    for r in vendor:
        k=r['transaction_id']; amount=Decimal(r['amount_sar']); expected=source.get(k)
        status='duplicate' if k in seen else 'missing_in_warehouse' if expected is None else 'amount_mismatch' if amount!=expected else 'matched'
        if not k: raise ValueError('Missing vendor key')
        seen.add(k);results.append({'transaction_id':k,'vendor_amount':str(amount),'warehouse_amount':str(expected) if expected is not None else '', 'status':status})
    for k in sorted(source.keys()-seen): results.append({'transaction_id':k,'vendor_amount':'','warehouse_amount':str(source[k]),'status':'warehouse_only'})
    return results,dict(Counter(r['status'] for r in results))

if __name__=='__main__':
    with (BASE/'data/vendor.csv').open() as a,(BASE/'data/warehouse.csv').open() as b: results,summary=reconcile(csv.DictReader(a),csv.DictReader(b))
    out=BASE/'output';out.mkdir(exist_ok=True)
    with (out/'reconciliation.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['transaction_id','vendor_amount','warehouse_amount','status']);w.writeheader();w.writerows(results)
    (out/'summary.json').write_text(json.dumps(summary,indent=2));print(summary)
