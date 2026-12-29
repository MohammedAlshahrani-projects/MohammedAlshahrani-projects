PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS dim_date(date_id TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS dim_product(product_id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE IF NOT EXISTS dim_channel(channel_id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE IF NOT EXISTS fact_order(order_id TEXT PRIMARY KEY,date_id TEXT NOT NULL REFERENCES dim_date(date_id),product_id INTEGER NOT NULL REFERENCES dim_product(product_id),channel_id INTEGER NOT NULL REFERENCES dim_channel(channel_id),status TEXT NOT NULL CHECK(status IN ('completed','pending','cancelled')),amount_halalas INTEGER NOT NULL CHECK(amount_halalas>=0));
