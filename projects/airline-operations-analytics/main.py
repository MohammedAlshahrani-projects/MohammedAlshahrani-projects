import csv,json
from collections import defaultdict
from pathlib import Path
BASE=Path(__file__).resolve().parent

def metrics(rows):
    groups=defaultdict(list);seen=set()
    for r in rows:
        k=(r['flight_id'],r['date'])
        if k in seen: raise ValueError('Duplicate flight')
        seen.add(k)
        if r['status'] not in {'operated','cancelled'}: raise ValueError('Unknown status')
        groups[r['route']].append(r)
    result=[]
    for route, items in sorted(groups.items()):
        operated=[r for r in items if r['status']=='operated']
        ontime=sum(int(r['actual_minutes'])-int(r['scheduled_minutes'])<15 for r in operated)
        seats=sum(int(r['seats']) for r in operated);pax=sum(int(r['passengers']) for r in operated)
        if any(not 0<=int(r['passengers'])<=int(r['seats']) or int(r['seats'])<=0 for r in operated):raise ValueError('Invalid capacity')
        result.append({'route':route,'scheduled':len(items),'operated':len(operated),'cancellation_pct':round((len(items)-len(operated))/len(items)*100,2),'otp_pct':round(ontime/len(operated)*100,2) if operated else None,'load_factor_pct':round(pax/seats*100,2) if seats else None})
    return result

if __name__=='__main__':
    with (BASE/'data/flights.csv').open() as f: result=metrics(csv.DictReader(f))
    out=BASE/'output';out.mkdir(exist_ok=True);(out/'route_metrics.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
