import csv, sqlite3
from datetime import date
from decimal import Decimal
from pathlib import Path
BASE=Path(__file__).resolve().parent

def load(conn, rows):
    conn.executescript((BASE/'schema.sql').read_text())
    seen=set()
    with conn:
        for r in rows:
            key=r['order_id'].strip()
            if not key or key in seen: raise ValueError('Missing or duplicate order ID')
            seen.add(key)
            day=date.fromisoformat(r['date']).isoformat()
            amount=Decimal(r['amount_sar'])*100
            if not amount.is_finite() or amount<0 or amount!=amount.to_integral_value(): raise ValueError('Invalid amount')
            conn.execute('INSERT OR IGNORE INTO dim_date VALUES (?)',(day,))
            ids=[]
            for table, field in [('dim_product','product'),('dim_channel','channel')]:
                name=r[field].strip()
                if not name: raise ValueError('Missing dimension')
                conn.execute(f'INSERT OR IGNORE INTO {table}(name) VALUES (?)',(name,))
                ids.append(conn.execute(f'SELECT rowid FROM {table} WHERE name=?',(name,)).fetchone()[0])
            conn.execute('INSERT INTO fact_order VALUES (?,?,?,?,?,?) ON CONFLICT(order_id) DO UPDATE SET date_id=excluded.date_id,product_id=excluded.product_id,channel_id=excluded.channel_id,status=excluded.status,amount_halalas=excluded.amount_halalas',(key,day,*ids,r['status'],int(amount)))

def report(conn):
    return conn.execute("SELECT c.name, COUNT(*), SUM(amount_halalas)/100.0 FROM fact_order f JOIN dim_channel c USING(channel_id) WHERE status='completed' GROUP BY c.name ORDER BY c.name").fetchall()

if __name__=='__main__':
    out=BASE/'output';out.mkdir(exist_ok=True)
    with sqlite3.connect(out/'sales.db') as conn, (BASE/'data/orders.csv').open() as f:
        load(conn,csv.DictReader(f))
        with (out/'channel_sales.csv').open('w',newline='') as g:
            w=csv.writer(g);w.writerow(['channel','completed_orders','revenue_sar']);w.writerows(report(conn))
        print(report(conn))
