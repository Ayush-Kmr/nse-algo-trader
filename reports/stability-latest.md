# Stability test

**Result: PASS**

Every tick reloads state from JSON, as a real run does. Clean replay matches the backtest: **True** (90 and 90 trades).

| run | seed | ticks run | ticks lost | trades | charts | chart errors | worst day % | max open | max entries | left open | rule breaches |
|---|---|---|---|---|---|---|---|---|---|---|---|
| clean, saved and reloaded every tick | - | 4378 | 0 | 90 | 180 | 0 | -1.00 | 2 | 4 | 0 | none |
| mild | 1 | 4152 | 226 | 91 | 182 | 0 | -1.00 | 2 | 4 | 0 | none |
| mild | 2 | 4166 | 212 | 90 | 180 | 0 | -0.99 | 2 | 4 | 0 | none |
| mild | 3 | 4147 | 231 | 91 | 182 | 0 | -1.00 | 2 | 4 | 0 | none |
| mild | 4 | 4148 | 230 | 90 | 180 | 0 | -1.00 | 2 | 4 | 0 | none |
| mild | 5 | 4170 | 208 | 92 | 184 | 0 | -1.00 | 2 | 4 | 0 | none |
| bad | 1 | 3527 | 851 | 87 | 174 | 0 | -1.00 | 2 | 4 | 0 | none |
| bad | 2 | 3529 | 849 | 84 | 168 | 0 | -1.02 | 2 | 4 | 0 | none |
| bad | 3 | 3480 | 899 | 86 | 172 | 0 | -1.00 | 2 | 3 | 0 | none |
| bad | 4 | 3518 | 860 | 87 | 174 | 0 | -0.99 | 2 | 4 | 0 | none |
| bad | 5 | 3531 | 847 | 89 | 178 | 0 | -0.99 | 2 | 4 | 0 | none |
| severe | 1 | 2284 | 2098 | 70 | 140 | 0 | -0.97 | 2 | 3 | 0 | none |
| severe | 2 | 2259 | 2120 | 74 | 148 | 0 | -0.99 | 2 | 3 | 0 | none |
| severe | 3 | 2262 | 2122 | 79 | 158 | 0 | -0.99 | 2 | 4 | 0 | none |
| severe | 4 | 2195 | 2187 | 78 | 156 | 0 | -1.01 | 2 | 4 | 0 | none |
| severe | 5 | 2229 | 2153 | 76 | 151 | 0 | -1.01 | 2 | 4 | 0 | none |

This tests that the software holds up. It says nothing about whether the strategy makes money.
