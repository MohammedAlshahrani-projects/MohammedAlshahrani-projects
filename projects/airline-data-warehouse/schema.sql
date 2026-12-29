PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS dim_route(route_id INTEGER PRIMARY KEY, route TEXT UNIQUE NOT NULL);
CREATE TABLE IF NOT EXISTS dim_channel(channel_id INTEGER PRIMARY KEY, channel TEXT UNIQUE NOT NULL);
CREATE TABLE IF NOT EXISTS dim_date(date_id TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS fact_booking(booking_id TEXT PRIMARY KEY, date_id TEXT NOT NULL REFERENCES dim_date(date_id), route_id INTEGER NOT NULL REFERENCES dim_route(route_id), channel_id INTEGER NOT NULL REFERENCES dim_channel(channel_id), passengers INTEGER NOT NULL CHECK(passengers > 0), revenue_halalas INTEGER NOT NULL CHECK(revenue_halalas >= 0));
