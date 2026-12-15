import unittest
from benchmarks.load import percentile

class BenchmarkTests(unittest.TestCase):
    def test_percentile(self):
        self.assertEqual(percentile([3,1,2,4],.5),2)
        self.assertEqual(percentile([3,1,2,4],.95),4)
        self.assertIsNone(percentile([], .95))
