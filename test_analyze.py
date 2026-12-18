import unittest
from analyze import analyze
def transaction(i, amount="10", account="demo"):
    return dict(id=str(i),account=account,timestamp=f"2026-01-01T10:{i:02d}:00Z",amount_eur=amount)
class Tests(unittest.TestCase):
    def test_invalid_thresholds(self):
        for opts in (dict(amount_threshold="Infinity"), dict(amount_threshold="NaN"),
                     dict(velocity=2.5), dict(window_minutes=True)):
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                analyze([], **opts)

    def test_value(self):
        self.assertEqual(analyze([transaction(1,"1000")])[0]["rule"],"high_value")
    def test_velocity(self):
        self.assertEqual(analyze([transaction(i) for i in range(3)])[0]["rule"],"velocity")
    def test_separate(self):
        self.assertEqual(analyze([transaction(i,account=str(i)) for i in range(3)]),[])
