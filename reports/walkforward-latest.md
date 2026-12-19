# Walk-forward

Train on 30 sessions, pick the best variant by avg R, trade it on the next 10, roll on. Net of costs.

**Verdict: FAILS the gate: out-of-sample expectancy is -72.41 per trade after costs.**

| test window | picked | train trades | train avg R | test trades | test ₹/trade | test avg R |
|---|---|---|---|---|---|---|
| 2026-11-05 to 2026-11-19 | rs_filter | 38 | -0.212 | 12 | -61.56 | -0.252 |
| 2026-11-20 to 2026-12-04 | orb_only | 47 | -0.111 | 13 | -116.64 | -0.524 |
| 2026-12-07 to 2026-12-18 | rs_filter | 39 | -0.100 | 12 | -35.35 | -0.156 |

All unseen trades: 37, net ₹-2679.28, avg -0.316R.
