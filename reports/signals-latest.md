# Signal study

Every signal from 2026-09-29 to 2026-12-23, with no position limits or risk blocks, sized as a fresh account.
Out-of-sample from 2026-11-25. R is planned risk. A real edge needs the gross interval above the cost of about 0.28R.

| slice | signals | avg gross R | 95% interval | avg net R | exits |
|---|---|---|---|---|---|
| all | 635 | -0.109 | -0.172 to -0.045 | -0.378 | square-off 215, stop 334, stop (gap) 3, target 82, target (gap) 1 |
| in-sample | 432 | -0.144 | -0.220 to -0.068 | -0.418 | square-off 138, stop 241, stop (gap) 1, target 51, target (gap) 1 |
| out-of-sample | 203 | -0.033 | -0.149 to +0.083 | -0.295 | square-off 77, stop 93, stop (gap) 2, target 31 |
| strategy: orb | 320 | -0.093 | -0.180 to -0.007 | -0.332 | square-off 151, stop 143, target 25, target (gap) 1 |
| strategy: vwap_reclaim | 315 | -0.124 | -0.217 to -0.031 | -0.425 | square-off 64, stop 191, stop (gap) 3, target 57 |
| entry hour: 09 | 149 | +0.003 | -0.134 to +0.140 | -0.233 | square-off 68, stop 67, target 13, target (gap) 1 |
| entry hour: 10 | 280 | -0.178 | -0.275 to -0.081 | -0.460 | square-off 63, stop 173, stop (gap) 3, target 41 |
| entry hour: 11 | 105 | -0.141 | -0.297 to +0.014 | -0.422 | square-off 28, stop 60, target 17 |
| entry hour: 12 | 48 | +0.013 | -0.225 to +0.250 | -0.260 | square-off 19, stop 21, target 8 |
| entry hour: 13 | 33 | -0.054 | -0.271 to +0.164 | -0.336 | square-off 21, stop 9, target 3 |
| entry hour: 14 | 20 | -0.181 | -0.382 to +0.020 | -0.445 | square-off 16, stop 4 |

Hour rows were not pre-registered: read them as leads to retest, never as results.
