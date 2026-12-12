# Signal study

Every signal from 2026-09-16 to 2026-12-11, with no position limits or risk blocks, sized as a fresh account.
Out-of-sample from 2026-11-13. R is planned risk. A real edge needs the gross interval above the cost of about 0.28R.

| slice | signals | avg gross R | 95% interval | avg net R | exits |
|---|---|---|---|---|---|
| all | 747 | -0.126 | -0.183 to -0.068 | -0.400 | square-off 244, stop 400, stop (gap) 5, target 97, target (gap) 1 |
| in-sample | 492 | -0.185 | -0.254 to -0.115 | -0.463 | square-off 147, stop 285, stop (gap) 3, target 56, target (gap) 1 |
| out-of-sample | 255 | -0.011 | -0.114 to +0.091 | -0.279 | square-off 97, stop 115, stop (gap) 2, target 41 |
| strategy: orb | 375 | -0.109 | -0.188 to -0.030 | -0.354 | square-off 172, stop 170, stop (gap) 2, target 30, target (gap) 1 |
| strategy: vwap_reclaim | 372 | -0.142 | -0.227 to -0.058 | -0.446 | square-off 72, stop 230, stop (gap) 3, target 67 |
| entry hour: 09 | 167 | -0.028 | -0.158 to +0.101 | -0.268 | square-off 71, stop 80, target 15, target (gap) 1 |
| entry hour: 10 | 327 | -0.169 | -0.259 to -0.078 | -0.455 | square-off 69, stop 203, stop (gap) 3, target 52 |
| entry hour: 11 | 129 | -0.148 | -0.286 to -0.009 | -0.434 | square-off 37, stop 71, stop (gap) 1, target 20 |
| entry hour: 12 | 60 | -0.087 | -0.288 to +0.114 | -0.366 | square-off 23, stop 28, stop (gap) 1, target 8 |
| entry hour: 13 | 35 | -0.110 | -0.293 to +0.074 | -0.393 | square-off 23, stop 10, target 2 |
| entry hour: 14 | 29 | -0.196 | -0.358 to -0.034 | -0.463 | square-off 21, stop 8 |

Hour rows were not pre-registered: read them as leads to retest, never as results.
