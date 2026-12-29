import unittest,csv
from main import BASE,metrics
class TestAnalytics(unittest.TestCase):
    def test_metrics(self):
        with (BASE/'data/flights.csv').open() as f: rows=list(csv.DictReader(f))
        m=metrics(rows);self.assertEqual(m[0]['otp_pct'],100);self.assertEqual(m[0]['cancellation_pct'],33.33);self.assertEqual(m[0]['load_factor_pct'],91.67);self.assertEqual(m[1]['otp_pct'],0)
    def test_empty(self): self.assertEqual(metrics([]),[])
