# Backtest report

Data: 2026-09-15 to 2026-12-11 (60 sessions), 5-minute bars, Yahoo Finance. Out-of-sample from **2026-11-17**.
Strategies: orb, vwap_reclaim. Capital 50000, risk 0.5%/trade, daily limit 1.0%. All figures **net** of Angel One charges and 0.06% per fill (slippage + half spread).

**Verdict: INCONCLUSIVE: 28 out-of-sample trades, need 30+ before any conclusion.**

| slice | trades | win % | net ₹ | gross ₹ | charges ₹ | ₹/trade | avg R | PF | max DD ₹ |
|---|---|---|---|---|---|---|---|---|---|
| all | 93 | 37.6 | -6147.81 | -1658.95 | 4488.86 | -66.11 | -0.295 | 0.37 | 6267.07 |
| in-sample | 65 | 33.8 | -4774.16 | -1467.35 | 3306.81 | -73.45 | -0.328 | 0.34 | 4778.76 |
| out-of-sample | 28 | 46.4 | -1373.65 | -191.60 | 1182.05 | -49.06 | -0.218 | 0.45 | 1798.68 |
| strategy: orb | 85 | 37.6 | -5744.43 | -1620.65 | 4123.78 | -67.58 | -0.299 | 0.37 | 5863.69 |
| strategy: vwap_reclaim | 8 | 37.5 | -403.38 | -38.30 | 365.08 | -50.42 | -0.259 | 0.33 | 461.35 |

Exits: stop 38, square-off 53, target 2

Top reasons the risk engine blocked a signal:

- max open positions (N) reached: 392
- size is zero: stop too far for the risk budget: 300
- net reward:risk N below N: 255
- charges are N% of the risk budget (max N%): 193
- position N below the minimum N: 152
- size is zero: no cash or position cap left for one share: 36
- net reward:risk -N below N: 33
- daily loss limit: no room left (lost N, open risk N, limit N): 4

60 days of 5-minute data is a short sample. Treat any result as a hypothesis, not proof.
