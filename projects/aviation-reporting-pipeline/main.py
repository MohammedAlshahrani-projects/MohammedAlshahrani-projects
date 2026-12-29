import csv, json
from pathlib import Path
from datetime import date
BASE=Path(__file__).resolve().parent

def transform(rows, report_date):
    date.fromisoformat(report_date)
    accepted, rejected, seen = [], [], set()
    for r in rows:
        if r['date'] != report_date: continue
        try:
            flight=r['flight_id']; status=r['status']; seats=int(r['seats']); pax=int(r['passengers'])
            if not flight or flight in seen: raise ValueError('missing or duplicate flight ID')
            if status not in {'operated','cancelled'} or not 0 <= pax <= seats or seats <= 0 or (status=='cancelled' and pax!=0): raise ValueError('invalid flight state')
            seen.add(flight)
            accepted.append({'flight_id':flight,'route':r['route'],'date':report_date,'status':status,'passengers':pax})
        except (ValueError,KeyError) as e: rejected.append({'flight_id':r.get('flight_id'),'reason':str(e)})
    return {'report_date':report_date,'flight_count':len(accepted),'flights':accepted,'rejected':rejected}

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--date',default='2026-01-01');args=p.parse_args()
    with (BASE/'data/flights.csv').open() as f: payload=transform(csv.DictReader(f),args.date)
    out=BASE/'output';out.mkdir(exist_ok=True)
    (out/'daily_report.json').write_text(json.dumps(payload,indent=2));print(json.dumps(payload,indent=2))
