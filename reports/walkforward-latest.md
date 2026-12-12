# Walk-forward

Train on 30 sessions, pick the best variant by avg R, trade it on the next 10, roll on. Net of costs.

**Verdict: FAILS the gate: out-of-sample expectancy is -39.58 per trade after costs.**

| test window | picked | train trades | train avg R | test trades | test ₹/trade | test avg R |
|---|---|---|---|---|---|---|
| 2026-10-29 to 2026-11-12 | orb_low_stop | 46 | -0.371 | 19 | -29.91 | -0.154 |
| 2026-11-13 to 2026-11-27 | rs_filter | 39 | -0.233 | 12 | -73.76 | -0.326 |
| 2026-11-30 to 2026-12-11 | rs_filter | 41 | -0.213 | 14 | -23.41 | -0.095 |

All unseen trades: 45, net ₹-1781.22, avg -0.182R.
