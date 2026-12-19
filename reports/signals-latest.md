# Signal study

Every signal from 2026-09-22 to 2026-12-18, with no position limits or risk blocks, sized as a fresh account.
Out-of-sample from 2026-11-19. R is planned risk. A real edge needs the gross interval above the cost of about 0.28R.

| slice | signals | avg gross R | 95% interval | avg net R | exits |
|---|---|---|---|---|---|
| all | 690 | -0.106 | -0.167 to -0.045 | -0.378 | square-off 228, stop 363, stop (gap) 5, target 93, target (gap) 1 |
| in-sample | 463 | -0.175 | -0.247 to -0.103 | -0.451 | square-off 140, stop 265, stop (gap) 3, target 54, target (gap) 1 |
| out-of-sample | 227 | +0.034 | -0.077 to +0.146 | -0.229 | square-off 88, stop 98, stop (gap) 2, target 39 |
| strategy: orb | 344 | -0.101 | -0.184 to -0.018 | -0.344 | square-off 158, stop 156, stop (gap) 2, target 27, target (gap) 1 |
| strategy: vwap_reclaim | 346 | -0.110 | -0.200 to -0.021 | -0.412 | square-off 70, stop 207, stop (gap) 3, target 66 |
| entry hour: 09 | 153 | -0.009 | -0.144 to +0.126 | -0.247 | square-off 68, stop 71, target 13, target (gap) 1 |
| entry hour: 10 | 312 | -0.145 | -0.239 to -0.051 | -0.430 | square-off 68, stop 189, stop (gap) 3, target 52 |
| entry hour: 11 | 117 | -0.162 | -0.306 to -0.018 | -0.444 | square-off 33, stop 66, stop (gap) 1, target 17 |
| entry hour: 12 | 51 | -0.034 | -0.262 to +0.194 | -0.311 | square-off 19, stop 23, stop (gap) 1, target 8 |
| entry hour: 13 | 33 | -0.054 | -0.271 to +0.164 | -0.336 | square-off 21, stop 9, target 3 |
| entry hour: 14 | 24 | -0.164 | -0.339 to +0.011 | -0.429 | square-off 19, stop 5 |

Hour rows were not pre-registered: read them as leads to retest, never as results.
