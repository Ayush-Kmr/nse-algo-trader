# Stability test

**Result: PASS**

Every tick reloads state from JSON, as a real run does. Clean replay matches the backtest: **True** (93 and 93 trades).

| run | seed | ticks run | ticks lost | trades | charts | chart errors | worst day % | max open | max entries | left open | rule breaches |
|---|---|---|---|---|---|---|---|---|---|---|---|
| clean, saved and reloaded every tick | - | 4378 | 0 | 93 | 186 | 0 | -1.01 | 2 | 4 | 0 | none |
| mild | 1 | 4152 | 226 | 92 | 184 | 0 | -1.01 | 2 | 3 | 0 | none |
| mild | 2 | 4166 | 212 | 94 | 188 | 0 | -1.01 | 2 | 4 | 0 | none |
| mild | 3 | 4147 | 231 | 93 | 186 | 0 | -1.00 | 2 | 3 | 0 | none |
| mild | 4 | 4148 | 230 | 91 | 182 | 0 | -1.01 | 2 | 3 | 0 | none |
| mild | 5 | 4170 | 208 | 95 | 190 | 0 | -1.00 | 2 | 3 | 0 | none |
| bad | 1 | 3529 | 851 | 91 | 182 | 0 | -1.00 | 2 | 3 | 0 | none |
| bad | 2 | 3530 | 850 | 92 | 184 | 0 | -0.99 | 2 | 3 | 0 | none |
| bad | 3 | 3480 | 899 | 90 | 180 | 0 | -1.02 | 2 | 3 | 0 | none |
| bad | 4 | 3518 | 860 | 93 | 186 | 0 | -1.00 | 2 | 3 | 0 | none |
| bad | 5 | 3531 | 847 | 91 | 182 | 0 | -1.01 | 2 | 3 | 0 | none |
| severe | 1 | 2297 | 2083 | 82 | 164 | 0 | -0.98 | 2 | 3 | 0 | none |
| severe | 2 | 2306 | 2078 | 81 | 161 | 0 | -1.00 | 2 | 3 | 0 | none |
| severe | 3 | 2260 | 2122 | 72 | 144 | 0 | -1.00 | 2 | 3 | 0 | none |
| severe | 4 | 2196 | 2187 | 75 | 150 | 0 | -1.00 | 2 | 3 | 0 | none |
| severe | 5 | 2230 | 2152 | 75 | 148 | 0 | -0.98 | 2 | 4 | 0 | none |

This tests that the software holds up. It says nothing about whether the strategy makes money.
