# Walk-forward

Train on 30 sessions, pick the best variant by avg R, trade it on the next 10, roll on. Net of costs.

**Verdict: INCONCLUSIVE: 28 out-of-sample trades, need 30+ before any conclusion.**

| test window | picked | train trades | train avg R | test trades | test ₹/trade | test avg R |
|---|---|---|---|---|---|---|
| 2026-11-19 to 2026-12-03 | baseline | 50 | -0.143 | 13 | -96.87 | -0.421 |
| 2026-12-04 to 2026-12-17 | rs_filter | 38 | -0.141 | 14 | -35.91 | -0.182 |
| 2026-12-18 to 2027-01-01 | target_2r | 20 | -0.062 | 1 | -68.90 | -0.287 |

All unseen trades: 28, net ₹-1830.98, avg -0.297R.
