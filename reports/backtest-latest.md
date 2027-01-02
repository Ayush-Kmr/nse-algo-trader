# Backtest report

Data: 2026-10-06 to 2027-01-01 (60 sessions), 5-minute bars, Yahoo Finance. Out-of-sample from **2026-12-08**.
Strategies: orb, vwap_reclaim. Capital 50000, risk 0.5%/trade, daily limit 1.0%. All figures **net** of Angel One charges and 0.06% per fill (slippage + half spread).

**Verdict: INCONCLUSIVE: 23 out-of-sample trades, need 30+ before any conclusion.**

| slice | trades | win % | net ₹ | gross ₹ | charges ₹ | ₹/trade | avg R | PF | max DD ₹ |
|---|---|---|---|---|---|---|---|---|---|
| all | 90 | 38.9 | -4762.26 | -202.70 | 4559.56 | -52.91 | -0.234 | 0.49 | 5263.13 |
| in-sample | 67 | 43.3 | -2738.97 | 667.05 | 3406.02 | -40.88 | -0.183 | 0.57 | 3594.89 |
| out-of-sample | 23 | 26.1 | -2023.29 | -869.75 | 1153.54 | -87.97 | -0.383 | 0.29 | 2023.29 |
| strategy: orb | 82 | 39.0 | -4344.72 | -166.40 | 4178.32 | -52.98 | -0.231 | 0.5 | 4818.47 |
| strategy: vwap_reclaim | 8 | 37.5 | -417.54 | -36.30 | 381.24 | -52.19 | -0.260 | 0.35 | 444.66 |

Exits: square-off 55, stop 32, target 2, target (gap) 1

Top reasons the risk engine blocked a signal:

- max open positions (N) reached: 363
- size is zero: stop too far for the risk budget: 324
- net reward:risk N below N: 182
- charges are N% of the risk budget (max N%): 113
- position N below the minimum N: 97
- size is zero: no cash or position cap left for one share: 37
- net reward:risk -N below N: 13
- daily loss limit: no room left (lost N, open risk N, limit N): 6

60 days of 5-minute data is a short sample. Treat any result as a hypothesis, not proof.
