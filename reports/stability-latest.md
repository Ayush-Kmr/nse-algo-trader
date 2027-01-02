# Stability test

**Result: PASS**

Every tick reloads state from JSON, as a real run does. Clean replay matches the backtest: **True** (90 and 90 trades).

| run | seed | ticks run | ticks lost | trades | charts | chart errors | worst day % | max open | max entries | left open | rule breaches |
|---|---|---|---|---|---|---|---|---|---|---|---|
| clean, saved and reloaded every tick | - | 4378 | 0 | 90 | 180 | 0 | -0.99 | 2 | 4 | 0 | none |
| mild | 1 | 4152 | 226 | 90 | 180 | 0 | -1.00 | 2 | 4 | 0 | none |
| mild | 2 | 4166 | 212 | 90 | 180 | 0 | -0.99 | 2 | 4 | 0 | none |
| mild | 3 | 4147 | 231 | 89 | 178 | 0 | -0.99 | 2 | 3 | 0 | none |
| mild | 4 | 4148 | 230 | 90 | 180 | 0 | -0.99 | 2 | 4 | 0 | none |
| mild | 5 | 4170 | 208 | 90 | 180 | 0 | -1.00 | 2 | 4 | 0 | none |
| bad | 1 | 3527 | 851 | 86 | 172 | 0 | -1.02 | 2 | 3 | 0 | none |
| bad | 2 | 3529 | 849 | 89 | 178 | 0 | -1.00 | 2 | 4 | 0 | none |
| bad | 3 | 3479 | 899 | 89 | 178 | 0 | -0.99 | 2 | 4 | 0 | none |
| bad | 4 | 3518 | 860 | 85 | 170 | 0 | -0.99 | 2 | 4 | 0 | none |
| bad | 5 | 3531 | 847 | 87 | 174 | 0 | -0.99 | 2 | 3 | 0 | none |
| severe | 1 | 2298 | 2085 | 78 | 155 | 0 | -0.98 | 2 | 3 | 0 | none |
| severe | 2 | 2259 | 2121 | 74 | 148 | 0 | -1.00 | 2 | 3 | 0 | none |
| severe | 3 | 2260 | 2122 | 74 | 147 | 0 | -1.00 | 2 | 3 | 0 | none |
| severe | 4 | 2209 | 2177 | 73 | 145 | 0 | -0.97 | 2 | 4 | 0 | none |
| severe | 5 | 2280 | 2103 | 67 | 134 | 0 | -1.00 | 2 | 3 | 0 | none |

This tests that the software holds up. It says nothing about whether the strategy makes money.
