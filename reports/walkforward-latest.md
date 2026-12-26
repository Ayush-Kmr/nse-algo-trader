# Walk-forward

Train on 30 sessions, pick the best variant by avg R, trade it on the next 10, roll on. Net of costs.

**Verdict: FAILS the gate: out-of-sample expectancy is -85.99 per trade after costs.**

| test window | picked | train trades | train avg R | test trades | test ₹/trade | test avg R |
|---|---|---|---|---|---|---|
| 2026-11-12 to 2026-11-26 | baseline | 49 | -0.175 | 15 | -105.80 | -0.458 |
| 2026-11-27 to 2026-12-10 | rs_filter | 40 | -0.166 | 14 | -60.47 | -0.269 |
| 2026-12-11 to 2026-12-24 | target_2r | 24 | -0.080 | 2 | -116.00 | -0.589 |

All unseen trades: 31, net ₹-2665.64, avg -0.381R.
