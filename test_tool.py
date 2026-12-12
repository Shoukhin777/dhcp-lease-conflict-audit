# Created and owned by Shoukhin.
import unittest,copy,json
from tool import run
E=json.loads("{\"as_of\":10,\"leases\":[{\"client\":\"a\",\"address\":\"192.0.2.2\",\"start\":0,\"end\":20}]}")
class Tests(unittest.TestCase):
    def bad(self,d):
        with self.assertRaises((ValueError,TypeError,KeyError)):run(d)
    def test_valid(self):
        self.assertTrue(run(E)["passed"])
    def test_overlap(self):
        d=copy.deepcopy(E);d["leases"].append(dict(d["leases"][0],client="b"));self.assertFalse(run(d)["passed"])
    def test_same_client(self):
        d=copy.deepcopy(E);d["leases"]*=2;self.assertTrue(run(d)["passed"])
    def test_expiry(self):
        d=copy.deepcopy(E);d["as_of"]=20;self.assertEqual(run(d)["active_leases"],0)
    def test_future(self):
        d=copy.deepcopy(E);d["leases"][0]["start"]=11;self.assertEqual(run(d)["active_leases"],0)
    def test_invalid(self):
        d=copy.deepcopy(E);d["leases"][0]["end"]=0;self.bad(d)
