import datetime as dt
import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).resolve().parent.parent / "scripts" / "kite_market_post.py"
spec = importlib.util.spec_from_file_location("kite_market_post", PATH)
kite = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kite)

DAY = dt.date(2026, 12, 23)


def q(price, prev):
    return {"last_price": price, "ohlc": {"close": prev}, "timestamp": "2026-12-23 12:30:01"}


class KitePost(unittest.TestCase):
    quotes = {"NSE:NIFTY 50": q(101, 100), "NSE:RELIANCE": q(1500.5, 1480), "NSE:M&M": q(90, 100), "NSE:TCS": q(5, 5)}

    def test_message(self):
        m = kite.build(self.quotes, ["RELIANCE", "M&M", "TCS", "MISSING"], DAY)
        self.assertIn("Nifty 50: 101.00 (+1.00%)", m)
        self.assertIn("1 up, 1 down (of 3)", m)

    def test_stale_or_empty_quotes_post_nothing(self):
        self.assertIsNone(kite.build(self.quotes, ["TCS"], DAY + dt.timedelta(days=1)))
        self.assertIsNone(kite.build({}, ["TCS"], DAY))


if __name__ == "__main__":
    unittest.main()
