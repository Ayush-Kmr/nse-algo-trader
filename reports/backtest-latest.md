# Backtest report

Data: 2026-09-22 to 2026-12-18 (60 sessions), 5-minute bars, Yahoo Finance. Out-of-sample from **2026-11-25**.
Strategies: orb, vwap_reclaim. Capital 50000, risk 0.5%/trade, daily limit 1.0%. All figures **net** of Angel One charges and 0.06% per fill (slippage + half spread).

**Verdict: INCONCLUSIVE: 25 out-of-sample trades, need 30+ before any conclusion.**

| slice | trades | win % | net ₹ | gross ₹ | charges ₹ | ₹/trade | avg R | PF | max DD ₹ |
|---|---|---|---|---|---|---|---|---|---|
| all | 90 | 41.1 | -4679.68 | -255.35 | 4424.33 | -52.00 | -0.226 | 0.49 | 5038.98 |
| in-sample | 65 | 38.5 | -3509.71 | -201.35 | 3308.36 | -54.00 | -0.239 | 0.48 | 3570.31 |
| out-of-sample | 25 | 48.0 | -1169.97 | -54.00 | 1115.97 | -46.80 | -0.191 | 0.5 | 1468.67 |
| strategy: orb | 82 | 41.5 | -4268.24 | -211.25 | 4056.99 | -52.05 | -0.222 | 0.5 | 4627.54 |
| strategy: vwap_reclaim | 8 | 37.5 | -411.44 | -44.10 | 367.34 | -51.43 | -0.259 | 0.33 | 469.41 |

Exits: square-off 53, stop 34, target 2, target (gap) 1

Top reasons the risk engine blocked a signal:

- max open positions (N) reached: 373
- size is zero: stop too far for the risk budget: 261
- net reward:risk N below N: 240
- charges are N% of the risk budget (max N%): 170
- position N below the minimum N: 141
- size is zero: no cash or position cap left for one share: 39
- net reward:risk -N below N: 30
- daily loss limit: no room left (lost N, open risk N, limit N): 17

60 days of 5-minute data is a short sample. Treat any result as a hypothesis, not proof.
