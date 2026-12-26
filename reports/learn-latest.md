# Learned signal filter

1618 signals over 60 sessions, all strategies, no regime filter. Ridge regression on features known at the signal, fitted on earlier sessions only and scored on unseen ones.

**Verdict: INCONCLUSIVE: 0 out-of-sample trades, need 30+ before any conclusion.**

| unseen signals | count | avg gross R | 95% interval | avg net R |
|---|---|---|---|---|
| all | 767 | -0.145 | -0.198 to -0.093 | -0.416 |
| picked by the model | 0 | | | |

Signals on the same day move together, so these intervals are narrower than they should be.
