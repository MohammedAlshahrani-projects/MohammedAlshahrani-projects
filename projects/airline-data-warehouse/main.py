import csv, sqlite3
from decimal import Decimal
from datetime import date
from pathlib import Path
BASE = Path(__file__).resolve().parent

def load(conn, rows):
    conn.executescript((BASE / 'schema.sql').read_text())
    seen = set()
    with conn:
        for r in rows:
            key = r['booking_id']
            if not key or key in seen: raise ValueError('Duplicate or empty booking ID')
            seen.add(key)
            date.fromisoformat(r['date'])
            if not r['route'] or not r['channel']: raise ValueError('Missing dimension')
            money = Decimal(r['revenue_sar']) * 100
            if money != money.to_integral_value(): raise ValueError('Invalid currency precision')
            conn.execute('INSERT OR IGNORE INTO dim_date VALUES (?)', (r['date'],))
            for table, field in [('dim_route','route'), ('dim_channel','channel')]:
                conn.execute(f'INSERT OR IGNORE INTO {table}({field}) VALUES (?)', (r[field],))
            route = conn.execute('SELECT route_id FROM dim_route WHERE route=?',(r['route'],)).fetchone()[0]
            channel = conn.execute('SELECT channel_id FROM dim_channel WHERE channel=?',(r['channel'],)).fetchone()[0]
            conn.execute('INSERT INTO fact_booking VALUES (?,?,?,?,?,?) ON CONFLICT(booking_id) DO UPDATE SET date_id=excluded.date_id,route_id=excluded.route_id,channel_id=excluded.channel_id,passengers=excluded.passengers,revenue_halalas=excluded.revenue_halalas',(key,r['date'],route,channel,int(r['passengers']),int(money)))

def report(conn):
    return conn.execute('SELECT route, SUM(passengers), SUM(revenue_halalas)/100.0 FROM fact_booking JOIN dim_route USING(route_id) GROUP BY route ORDER BY route').fetchall()

if __name__ == '__main__':
    out = BASE / 'output'; out.mkdir(exist_ok=True)
    with sqlite3.connect(out/'warehouse.db') as conn, (BASE/'data/bookings.csv').open() as f:
        load(conn,csv.DictReader(f))
        with (out/'route_revenue.csv').open('w',newline='') as result:
            w=csv.writer(result); w.writerow(['route','passengers','revenue_sar']); w.writerows(report(conn))
        print(report(conn))
