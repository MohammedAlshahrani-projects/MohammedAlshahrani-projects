import csv,unittest
from main import BASE,metrics
class AnalyticsTests(unittest.TestCase):
    def test_fixture(self):
        with (BASE/'data/orders.csv').open() as f:r=metrics(csv.DictReader(f))
        self.assertEqual(r['overall']['revenue_sar'],'3300.00')
        self.assertEqual(r['overall']['completion_pct'],66.67)
        self.assertEqual(r['channels']['Online']['cancellation_pct'],33.33)
    def test_empty(self):self.assertIsNone(metrics([])['overall']['completion_pct'])
