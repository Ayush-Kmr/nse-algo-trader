# Backtest report

Data: 2026-09-07 to 2026-12-04 (60 sessions), 5-minute bars, Yahoo Finance. Out-of-sample from **2026-11-09**.
Strategies: orb, vwap_reclaim. Capital 50000, risk 0.5%/trade, daily limit 1.0%. All figures **net** of Angel One charges and 0.06% per fill (slippage + half spread).

**Verdict: INCONCLUSIVE: 23 out-of-sample trades, need 30+ before any conclusion.**

| slice | trades | win % | net ₹ | gross ₹ | charges ₹ | ₹/trade | avg R | PF | max DD ₹ |
|---|---|---|---|---|---|---|---|---|---|
| all | 85 | 36.5 | -6096.60 | -1917.90 | 4178.70 | -71.72 | -0.319 | 0.34 | 6429.38 |
| in-sample | 62 | 35.5 | -4266.77 | -1123.85 | 3142.92 | -68.82 | -0.296 | 0.37 | 4727.66 |
| out-of-sample | 23 | 39.1 | -1829.83 | -794.05 | 1035.78 | -79.56 | -0.381 | 0.27 | 2162.61 |
| strategy: orb | 79 | 35.4 | -5911.12 | -1986.80 | 3924.32 | -74.82 | -0.333 | 0.33 | 6134.33 |
| strategy: vwap_reclaim | 6 | 50.0 | -185.48 | 68.90 | 254.38 | -30.91 | -0.139 | 0.52 | 299.69 |

Exits: stop 35, square-off 48, target 2

Top reasons the risk engine blocked a signal:

- max open positions (N) reached: 345
- size is zero: stop too far for the risk budget: 308
- net reward:risk N below N: 234
- charges are N% of the risk budget (max N%): 143
- position N below the minimum N: 121
- size is zero: no cash or position cap left for one share: 25
- net reward:risk -N below N: 17
- daily loss limit: no room left (lost N, open risk N, limit N): 10

60 days of 5-minute data is a short sample. Treat any result as a hypothesis, not proof.
