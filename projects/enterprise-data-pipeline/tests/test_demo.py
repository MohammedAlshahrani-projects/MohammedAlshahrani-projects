import csv,unittest
from main import BASE,transform
class PipelineTests(unittest.TestCase):
    def test_default_date(self):
        with (BASE/'data/events.csv').open() as f: r=transform(csv.DictReader(f),'2026-01-01')
        self.assertEqual((len(r['accepted']),len(r['rejected'])),(3,1))
    def test_other_date(self):
        with (BASE/'data/events.csv').open() as f: r=transform(csv.DictReader(f),'2026-01-02')
        self.assertEqual(len(r['accepted']),1)
