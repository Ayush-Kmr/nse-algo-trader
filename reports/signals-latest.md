# Signal study

Every signal from 2026-10-06 to 2027-01-01, with no position limits or risk blocks, sized as a fresh account.
Out-of-sample from 2026-12-07. R is planned risk. A real edge needs the gross interval above the cost of about 0.28R.

| slice | signals | avg gross R | 95% interval | avg net R | exits |
|---|---|---|---|---|---|
| all | 663 | -0.097 | -0.159 to -0.036 | -0.368 | square-off 237, stop 338, stop (gap) 3, target 84, target (gap) 1 |
| in-sample | 487 | -0.094 | -0.167 to -0.021 | -0.363 | square-off 165, stop 257, stop (gap) 1, target 63, target (gap) 1 |
| out-of-sample | 176 | -0.106 | -0.221 to +0.008 | -0.380 | square-off 72, stop 81, stop (gap) 2, target 21 |
| strategy: orb | 346 | -0.079 | -0.161 to +0.003 | -0.321 | square-off 168, stop 149, target 28, target (gap) 1 |
| strategy: vwap_reclaim | 317 | -0.117 | -0.209 to -0.025 | -0.419 | square-off 69, stop 189, stop (gap) 3, target 56 |
| entry hour: 09 | 160 | -0.022 | -0.154 to +0.110 | -0.262 | square-off 70, stop 75, target 14, target (gap) 1 |
| entry hour: 10 | 285 | -0.157 | -0.252 to -0.061 | -0.440 | square-off 71, stop 170, stop (gap) 3, target 41 |
| entry hour: 11 | 106 | -0.107 | -0.264 to +0.050 | -0.388 | square-off 30, stop 58, target 18 |
| entry hour: 12 | 49 | +0.036 | -0.195 to +0.267 | -0.237 | square-off 21, stop 20, target 8 |
| entry hour: 13 | 39 | -0.065 | -0.255 to +0.125 | -0.341 | square-off 25, stop 11, target 3 |
| entry hour: 14 | 24 | -0.170 | -0.339 to -0.002 | -0.438 | square-off 20, stop 4 |

Hour rows were not pre-registered: read them as leads to retest, never as results.
