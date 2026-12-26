# Backtest report

Data: 2026-09-28 to 2026-12-24 (60 sessions), 5-minute bars, Yahoo Finance. Out-of-sample from **2026-12-01**.
Strategies: orb, vwap_reclaim. Capital 50000, risk 0.5%/trade, daily limit 1.0%. All figures **net** of Angel One charges and 0.06% per fill (slippage + half spread).

**Verdict: INCONCLUSIVE: 19 out-of-sample trades, need 30+ before any conclusion.**

| slice | trades | win % | net ₹ | gross ₹ | charges ₹ | ₹/trade | avg R | PF | max DD ₹ |
|---|---|---|---|---|---|---|---|---|---|
| all | 87 | 41.4 | -4399.66 | -116.25 | 4283.41 | -50.57 | -0.218 | 0.5 | 4399.66 |
| in-sample | 68 | 38.2 | -4009.68 | -539.55 | 3470.13 | -58.97 | -0.262 | 0.46 | 4156.30 |
| out-of-sample | 19 | 52.6 | -389.98 | 423.30 | 813.28 | -20.53 | -0.063 | 0.72 | 588.61 |
| strategy: orb | 79 | 41.8 | -3975.83 | -65.60 | 3910.23 | -50.33 | -0.214 | 0.51 | 3975.83 |
| strategy: vwap_reclaim | 8 | 37.5 | -423.83 | -50.65 | 373.18 | -52.98 | -0.258 | 0.33 | 483.78 |

Exits: stop 32, square-off 52, target 2, target (gap) 1

Top reasons the risk engine blocked a signal:

- max open positions (N) reached: 351
- size is zero: stop too far for the risk budget: 252
- net reward:risk N below N: 202
- charges are N% of the risk budget (max N%): 151
- position N below the minimum N: 121
- size is zero: no cash or position cap left for one share: 45
- net reward:risk -N below N: 28
- daily loss limit: no room left (lost N, open risk N, limit N): 6

60 days of 5-minute data is a short sample. Treat any result as a hypothesis, not proof.
