import argparse,csv,json
from decimal import Decimal, InvalidOperation
from datetime import date
from pathlib import Path
BASE=Path(__file__).resolve().parent
def transform(rows,day):
    date.fromisoformat(day)
    accepted=[];rejected=[];seen=set()
    for r in rows:
        if r.get('date')!=day:continue
        try:
            key=r['event_id'].strip()
            amount=Decimal(r['amount_sar'])
            if not key or key in seen:raise ValueError('Missing or duplicate event ID')
            if not r['source'].strip() or r['status'] not in {'posted','pending'}:raise ValueError('Invalid source or status')
            if not amount.is_finite() or amount<0 or amount*100!=(amount*100).to_integral_value():raise ValueError('Invalid amount')
            seen.add(key)
            accepted.append({'event_id':key,'date':day,'source':r['source'],'status':r['status'],'amount_sar':format(amount,'.2f')})
        except (ValueError,KeyError,InvalidOperation) as exc:rejected.append({'event_id':r.get('event_id'),'reason':str(exc)})
    return {'report_date':day,'accepted':accepted,'rejected':rejected}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--date',default='2026-01-01');args=p.parse_args()
    with (BASE/'data/events.csv').open() as f: result=transform(csv.DictReader(f),args.date)
    out=BASE/'output';out.mkdir(exist_ok=True);(out/'daily_events.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
