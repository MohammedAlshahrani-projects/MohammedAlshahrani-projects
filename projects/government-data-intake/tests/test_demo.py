import unittest
from main import BASE,process
class IntakeTests(unittest.TestCase):
    def test_fixture(self):
        a,r,log=process((BASE/'data').glob('*.csv'))
        self.assertEqual((len(a),len(r),len(log)),(3,2,2))
        self.assertEqual(sum(x['received'] for x in log),5)
        self.assertEqual(r[0]['reason'],'Duplicate submission key')
        self.assertEqual(r[1]['reason'],'Missing or unexpected field')
    def test_empty(self):self.assertEqual(process([]),([],[],[]))
