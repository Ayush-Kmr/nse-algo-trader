# Walk-forward

Train on 30 sessions, pick the best variant by avg R, trade it on the next 10, roll on. Net of costs.

**Verdict: FAILS the gate: out-of-sample expectancy is -69.84 per trade after costs.**

| test window | picked | train trades | train avg R | test trades | test ₹/trade | test avg R |
|---|---|---|---|---|---|---|
| 2026-10-22 to 2026-11-04 | target_2r | 15 | -0.410 | 10 | -83.97 | -0.380 |
| 2026-11-05 to 2026-11-19 | orb_low_stop | 49 | -0.275 | 16 | -43.47 | -0.209 |
| 2026-11-20 to 2026-12-04 | baseline | 48 | -0.110 | 12 | -93.21 | -0.449 |

All unseen trades: 38, net ₹-2653.78, avg -0.330R.
