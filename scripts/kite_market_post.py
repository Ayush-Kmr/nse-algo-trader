#!/usr/bin/env python3
"""Post a market snapshot from Zerodha's Kite CLI to the Telegram channel.

  kite_market_post.py            print the snapshot, send nothing
  kite_market_post.py --send     post it, via the telegram-post workflow (which holds the bot token)
  kite_market_post.py --check    Mac notification if Kite needs today's login
  --scheduled                    with --send: skip runs that launchd fires late, after the Mac wakes

MARKET DATA ONLY. The message is visible in this public repo's Actions logs, so never add holdings,
positions, orders, funds or profile data here. The only Kite call is `market quote`.
"""
import datetime as dt
import json
import os
import pathlib
import subprocess
import sys

REPO = "Ayush-Kmr/nse-algo-trader"
ROOT = pathlib.Path(__file__).resolve().parent.parent
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
INDICES = [("NSE:NIFTY 50", "Nifty 50"), ("NSE:NIFTY BANK", "Bank Nifty"), ("NSE:INDIA VIX", "India VIX")]
SLOTS = [(9, 20), (12, 30), (15, 35)]  # keep in step with the launchd plist
MAX_LATE_MIN = 20
os.environ["PATH"] = "%s/.local/bin:/opt/homebrew/bin:/usr/bin:/bin" % pathlib.Path.home()


def notify(text):
    subprocess.run(["osascript", "-e", 'display notification "%s" with title "Kite market post"' % text], check=False)


def fetch(symbols):
    """-> (quotes, None) or (None, error type)."""
    p = subprocess.run(["kite", "--json", "market", "quote"] + symbols, capture_output=True, text=True, timeout=60)
    try:
        data = json.loads(p.stdout)
    except ValueError:
        return None, "no JSON from kite (exit %d)" % p.returncode
    if p.returncode or data.get("ok") is False:
        err = data.get("error", {})
        return None, "%s: %s" % (err.get("type"), err.get("message"))
    return data, None


def change(q):
    prev = (q.get("ohlc") or {}).get("close")
    return (q["last_price"] / prev - 1) * 100 if prev else None


def build(quotes, universe, today):
    """-> message, or None if the quotes are not from today (holiday, stale)."""
    stamp = str((quotes.get(INDICES[0][0]) or {}).get("timestamp") or "")
    if stamp[:10] != today.isoformat():
        return None
    lines = ["📊 Market snapshot, %s IST" % stamp[:16].replace("T", " "), ""]
    for key, name in INDICES:
        q = quotes.get(key)
        if q:
            c = change(q)
            lines.append("%s: %s%s" % (name, "{:,.2f}".format(q["last_price"]), "" if c is None else " (%+.2f%%)" % c))
    rows = [(change(quotes["NSE:" + s]), s, quotes["NSE:" + s]["last_price"]) for s in universe if "NSE:" + s in quotes]
    rows = sorted((r for r in rows if r[0] is not None), reverse=True)
    up, down = [r for r in rows if r[0] > 0], [r for r in rows if r[0] < 0]
    fmt = lambda r: "  %s  ₹%s  %+.2f%%" % (r[1], "{:,.2f}".format(r[2]), r[0])
    lines += ["", "Watchlist: %d up, %d down (of %d)" % (len(up), len(down), len(rows))]
    if up:
        lines += ["", "Top gainers"] + [fmt(r) for r in up[:5]]
    if down:
        lines += ["", "Top losers"] + [fmt(r) for r in down[::-1][:5]]
    lines += ["", "Source: Zerodha Kite. Prices only, not a recommendation."]
    return "\n".join(lines)


def post(text):
    # Name the account explicitly: the active gh account may be the work one.
    token = subprocess.run(["gh", "auth", "token", "-u", "Ayush-Kmr"], capture_output=True, text=True, check=True).stdout.strip()
    subprocess.run(["gh", "workflow", "run", "telegram-post.yml", "-R", REPO, "-f", "message=" + text],
                   env=dict(os.environ, GH_TOKEN=token), check=True, timeout=60)


def main(args):
    now = dt.datetime.now(IST)
    print(now.isoformat(timespec="seconds"), *args)
    cfg = json.loads((ROOT / "config.json").read_text())
    scheduled = "--scheduled" in args
    if scheduled or "--check" in args:
        if now.weekday() >= 5 or now.date().isoformat() in cfg["holidays"]:
            print("market closed today; skipped")
            return 0
    if scheduled:
        mins = now.hour * 60 + now.minute
        if not any(0 <= mins - (h * 60 + m) <= MAX_LATE_MIN for h, m in SLOTS):
            print("not within %d min of a slot; skipped" % MAX_LATE_MIN)
            return 0
    quotes, err = fetch([k for k, _ in INDICES] + ["NSE:" + s for s in cfg["universe"]])
    if err:
        print("kite failed:", err)
        if scheduled or "--check" in args:
            notify("Run: kite auth login" if "MissingSession" in err or "expired" in err.lower() or "TokenException" in err
                   else "Kite quotes failed, see ~/Library/Logs/kite-market-post.log")
        return 1
    if "--check" in args:
        print("session ok")
        return 0
    text = build(quotes, cfg["universe"], now.date())
    if text is None:
        print("quotes are not from today; nothing to post")
        return 0
    print(text)
    if "--send" in args:
        try:
            post(text)
        except (subprocess.SubprocessError, OSError) as e:
            print("post failed:", type(e).__name__)
            notify("Telegram post failed, see ~/Library/Logs/kite-market-post.log")
            return 1
        print("handed to telegram-post workflow")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
