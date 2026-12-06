import unittest
from cai import metrics, from_csv

class TestCAI(unittest.TestCase):
    def test_equal_volume(self):
        self.assertEqual(metrics(1000,10,365)["cai"],100)
        self.assertEqual(metrics(1000,250,365)["cai"],500)
    def test_zero(self):
        self.assertIsNone(metrics(0,0,365)["intensity"])
        self.assertEqual(metrics(0,0,365)["cai"],0)
    def test_invalid(self):
        for args in [(1,2,3),(1,0,3),(0,0,0),(-1,0,1),(5,4,3)]:
            with self.assertRaises(ValueError):
                metrics(*args)
    def test_csv(self):
        self.assertEqual(from_csv("examples/daily.csv"),metrics(10,2,4))
    def test_normalized(self):
        self.assertAlmostEqual(metrics(20,4,10)["normalized_cai"],metrics(40,8,20)["normalized_cai"])

