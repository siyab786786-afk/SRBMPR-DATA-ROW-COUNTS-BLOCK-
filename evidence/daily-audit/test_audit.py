import unittest
from datetime import date
from urllib.parse import parse_qs, urlparse
from urllib.error import URLError

from audit import BASE, HOUR, STEP, run


class AuditTest(unittest.TestCase):
    def setUp(self):
        self.day = date(2026, 12, 21)
        self.start = 1797811200000
        end = self.start + HOUR
        self.bars = [
            [t, "100", "102", "99", "101", 0, t + STEP - 1]
            for t in range(self.start, end, STEP)
        ]
        self.hourly = [[self.start, "100", "102", "99", "101", 0, end - 1]]
        self.trades = [{"a": 35, "p": "101.0", "T": end - 33}]

    def fetch(self, url):
        self.assertTrue(url.startswith(BASE))
        parsed = urlparse(url)
        q = parse_qs(parsed.query)
        self.assertEqual(q["symbol"], ["BTCUSDT"])
        self.assertEqual(q["endTime"], [str(self.start + HOUR - 1)])
        if parsed.path.endswith("/aggTrades"):
            self.assertEqual(q["startTime"], [str(self.start + HOUR - 5000)])
            return self.trades
        self.assertEqual(q["startTime"], [str(self.start)])
        return self.bars if q["interval"] == ["5m"] else self.hourly

    def test_matched(self):
        code, report = run(self.day, self.fetch)
        self.assertEqual(code, 0)
        self.assertIn("**Result:** Matched", report)
        self.assertIn("ID 35", report)
        self.assertIn("2026-12-21T00:59:59.967+00:00", report)

    def test_price_mismatch(self):
        self.trades[0]["p"] = "100"
        self.assertEqual(run(self.day, self.fetch)[0], 1)

    def test_rollup_mismatch(self):
        self.hourly[0][2] = "103"
        self.assertEqual(run(self.day, self.fetch)[0], 1)

    def test_gap(self):
        self.bars.pop(5)
        self.assertEqual(run(self.day, self.fetch)[0], 1)

    def test_duplicate(self):
        self.bars[5] = self.bars[4]
        self.assertEqual(run(self.day, self.fetch)[0], 1)

    def test_capped_trades(self):
        self.trades *= 1000
        self.assertEqual(run(self.day, self.fetch)[0], 2)

    def test_empty_trades(self):
        self.trades.clear()
        self.assertEqual(run(self.day, self.fetch)[0], 2)

    def test_network_error(self):
        def offline(_):
            raise URLError("DNS")
        self.assertEqual(run(self.day, offline)[0], 2)

    def test_malformed_source(self):
        self.trades = [{"p": "101"}]
        self.assertEqual(run(self.day, self.fetch)[0], 2)


if __name__ == "__main__":
    unittest.main()
