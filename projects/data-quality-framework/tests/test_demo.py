import unittest,csv,json
from main import BASE,evaluate
class TestQuality(unittest.TestCase):
    def test_rules(self):
        with (BASE/'data/customers.csv').open() as f: rows=list(csv.DictReader(f))
        r=evaluate(rows,json.loads((BASE/'data/rules.json').read_text()));self.assertEqual([x['failed_rows'] for x in r],[[],[3,4],[4],[4]])
    def test_empty(self): self.assertEqual(evaluate([], [{'column':'id','type':'required'}])[0]['status'],'no_data')
