import unittest,csv
from main import BASE,transform
class TestPipeline(unittest.TestCase):
    def test_daily_scope(self):
        with (BASE/'data/flights.csv').open() as f: rows=list(csv.DictReader(f))
        p=transform(rows,'2026-01-01');self.assertEqual(p['flight_count'],3);self.assertEqual(p['rejected'],[])
    def test_duplicate_rejected(self):
        with (BASE/'data/flights.csv').open() as f: rows=list(csv.DictReader(f))
        self.assertEqual(len(transform(rows+rows,'2026-01-01')['rejected']),3)
