import csv,sqlite3,unittest
from main import BASE,load,report
class WarehouseTests(unittest.TestCase):
    def test_repeatable(self):
        with (BASE/'data/orders.csv').open() as f: rows=list(csv.DictReader(f))
        with sqlite3.connect(':memory:') as c:
            load(c,rows);load(c,rows)
            self.assertEqual(report(c),[('Online',2,1900.0),('Store',2,1400.0)])
    def test_duplicate(self):
        with (BASE/'data/orders.csv').open() as f: rows=list(csv.DictReader(f))
        with sqlite3.connect(':memory:') as c:
            with self.assertRaises(ValueError):load(c,rows+rows)
