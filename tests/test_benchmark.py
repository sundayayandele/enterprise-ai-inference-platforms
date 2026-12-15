import unittest
from benchmarks.load import percentile, validate_url, parse_response, NoRedirect

class BenchmarkTests(unittest.TestCase):
    def test_percentile(self):
        self.assertEqual(percentile([3,1,2,4],.5),2)
        self.assertEqual(percentile([3,1,2,4],.95),4)
        self.assertIsNone(percentile([], .95))
    def test_url(self):
        for url in ["https://example.org/v1", "http://127.0.0.1:8000/v1"]:
            validate_url(url)
        for url in ["http://example.org", "https://user:pass@example.org", "file:///tmp/x"]:
            with self.assertRaises(ValueError):
                validate_url(url)
    def test_usage(self):
        self.assertEqual(parse_response({"choices":[{}],"usage":{"completion_tokens":12}}),12)
        for response in [{"choices":[]}, {"choices":[{}],"usage":{"completion_tokens":-1}}, {"choices":[{}],"usage":{"completion_tokens":True}}]:
            with self.assertRaises(ValueError):
                parse_response(response)
    def test_redirect(self):
        self.assertIsNone(NoRedirect().redirect_request(None,None,None,None,None,None))
