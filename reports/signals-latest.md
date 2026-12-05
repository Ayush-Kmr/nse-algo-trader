# Signal study

Every signal from 2026-09-09 to 2026-12-04, with no position limits or risk blocks, sized as a fresh account.
Out-of-sample from 2026-11-05. R is planned risk. A real edge needs the gross interval above the cost of about 0.28R.

| slice | signals | avg gross R | 95% interval | avg net R | exits |
|---|---|---|---|---|---|
| all | 687 | -0.140 | -0.200 to -0.081 | -0.414 | square-off 222, stop 376, stop (gap) 3, target 85, target (gap) 1 |
| in-sample | 456 | -0.209 | -0.279 to -0.140 | -0.489 | square-off 140, stop 264, stop (gap) 3, target 48, target (gap) 1 |
| out-of-sample | 231 | -0.005 | -0.117 to +0.107 | -0.267 | square-off 82, stop 112, target 37 |
| strategy: orb | 354 | -0.120 | -0.202 to -0.039 | -0.365 | square-off 159, stop 164, stop (gap) 2, target 28, target (gap) 1 |
| strategy: vwap_reclaim | 333 | -0.162 | -0.250 to -0.074 | -0.466 | square-off 63, stop 212, stop (gap) 1, target 57 |
| entry hour: 09 | 144 | -0.019 | -0.164 to +0.126 | -0.257 | square-off 58, stop 71, target 14, target (gap) 1 |
| entry hour: 10 | 309 | -0.159 | -0.252 to -0.067 | -0.445 | square-off 68, stop 192, stop (gap) 1, target 48 |
| entry hour: 11 | 117 | -0.182 | -0.320 to -0.043 | -0.465 | square-off 36, stop 64, stop (gap) 1, target 16 |
| entry hour: 12 | 56 | -0.257 | -0.440 to -0.074 | -0.534 | square-off 20, stop 31, stop (gap) 1, target 4 |
| entry hour: 13 | 32 | -0.122 | -0.341 to +0.096 | -0.405 | square-off 19, stop 10, target 3 |
| entry hour: 14 | 29 | -0.168 | -0.327 to -0.009 | -0.434 | square-off 21, stop 8 |

Hour rows were not pre-registered: read them as leads to retest, never as results.
