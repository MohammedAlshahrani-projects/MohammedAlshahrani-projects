import csv,json,re
from decimal import Decimal,InvalidOperation
from pathlib import Path
BASE=Path(__file__).resolve().parent
FIELDS=['entity_id','record_id','period','amount_sar']
def process(paths):
    accepted,rejected,audit=[],[],[]
    seen=set()
    for path in sorted(paths):
        counts={'file':path.name,'received':0,'accepted':0,'rejected':0}
        with path.open(newline='',encoding='utf-8-sig') as stream:
            reader=csv.DictReader(stream)
            if reader.fieldnames!=FIELDS:raise ValueError(f'Unexpected schema: {path.name}')
            for line,row in enumerate(reader,2):
                counts['received']+=1
                source={'source_file':path.name,'source_row':line}
                try:
                    if None in row or any(not row.get(k) or not row[k].strip() for k in FIELDS):raise ValueError('Missing or unexpected field')
                    key=(row['entity_id'].strip(),row['record_id'].strip(),row['period'])
                    if not re.fullmatch(r'\d{4}-(0[1-9]|1[0-2])',key[2]):raise ValueError('Invalid period')
                    amount=Decimal(row['amount_sar'])
                    if not amount.is_finite() or amount<0 or amount*100!=(amount*100).to_integral_value():raise ValueError('Invalid amount')
                    if key in seen:raise ValueError('Duplicate submission key')
                    seen.add(key)
                    accepted.append(dict(zip(FIELDS,[*key,format(amount,'.2f')]))|source)
                    counts['accepted']+=1
                except (ValueError,InvalidOperation) as exc:
                    rejected.append(source|{'record_id':row.get('record_id') or '', 'reason':str(exc) or 'Invalid amount'})
                    counts['rejected']+=1
        audit.append(counts)
    return accepted,rejected,audit
def write_csv(path,rows,fields):
    with path.open('w',newline='',encoding='utf-8') as stream:
        w=csv.DictWriter(stream,fieldnames=fields);w.writeheader();w.writerows(rows)
if __name__=='__main__':
    a,r,log=process((BASE/'data').glob('*.csv'))
    out=BASE/'output';out.mkdir(exist_ok=True)
    write_csv(out/'accepted.csv',a,FIELDS+['source_file','source_row'])
    write_csv(out/'rejected.csv',r,['source_file','source_row','record_id','reason'])
    (out/'audit.json').write_text(json.dumps(log,indent=2))
    print(json.dumps(log,indent=2))
