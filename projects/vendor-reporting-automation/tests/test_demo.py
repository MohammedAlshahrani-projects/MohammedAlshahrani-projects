import unittest,csv
from main import BASE,reconcile
class TestReconciliation(unittest.TestCase):
    def test_all_statuses(self):
        with (BASE/'data/vendor.csv').open() as a,(BASE/'data/warehouse.csv').open() as b: _,s=reconcile(csv.DictReader(a),csv.DictReader(b))
        self.assertEqual(s,{'matched':2,'amount_mismatch':1,'duplicate':1,'missing_in_warehouse':1,'warehouse_only':1})
    def test_duplicate_warehouse(self):
        r={'transaction_id':'T','amount_sar':'2'}
        with self.assertRaises(ValueError): reconcile([], [r,r])
