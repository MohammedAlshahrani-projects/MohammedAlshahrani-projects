import csv,json
from collections import Counter
from pathlib import Path
BASE=Path(__file__).resolve().parent

def evaluate(rows,rules):
    rows=list(rows);result=[]
    for rule in rules:
        c=rule['column'];kind=rule['type']
        vals=[r.get(c,'').strip() for r in rows];counts=Counter(vals)
        if kind=='required': failed=[i+2 for i,v in enumerate(vals) if not v]
        elif kind=='unique': failed=[i+2 for i,v in enumerate(vals) if counts[v]>1]
        elif kind=='allowed': failed=[i+2 for i,v in enumerate(vals) if v not in rule['values']]
        else: raise ValueError(f'Unknown rule: {kind}')
        result.append({'column':c,'rule':kind,'failed_rows':failed,'pass_rate_pct':round((len(rows)-len(failed))/len(rows)*100,2) if rows else None,'status':'no_data' if not rows else 'fail' if failed else 'pass'})
    return result

if __name__=='__main__':
    with (BASE/'data/customers.csv').open() as f: rows=list(csv.DictReader(f))
    result=evaluate(rows,json.loads((BASE/'data/rules.json').read_text()));out=BASE/'output';out.mkdir(exist_ok=True);(out/'quality_report.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
