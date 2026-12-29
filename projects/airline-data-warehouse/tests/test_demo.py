import unittest, sqlite3, csv
from main import BASE, load, report
class TestWarehouse(unittest.TestCase):
    def test_idempotent_load(self):
        with (BASE/'data/bookings.csv').open() as f: rows=list(csv.DictReader(f))
        with sqlite3.connect(':memory:') as conn:
            load(conn,rows); load(conn,rows)
            self.assertEqual(report(conn), [('JED-RUH',3,880.0),('RUH-DMM',3,750.0)])
    def test_duplicate(self):
        with (BASE/'data/bookings.csv').open() as f: rows=list(csv.DictReader(f))
        with sqlite3.connect(':memory:') as conn:
            with self.assertRaises(ValueError): load(conn,rows+rows)
