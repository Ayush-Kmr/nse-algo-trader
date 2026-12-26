# Stability test

**Result: PASS**

Every tick reloads state from JSON, as a real run does. Clean replay matches the backtest: **True** (87 and 87 trades).

| run | seed | ticks run | ticks lost | trades | charts | chart errors | worst day % | max open | max entries | left open | rule breaches |
|---|---|---|---|---|---|---|---|---|---|---|---|
| clean, saved and reloaded every tick | - | 4378 | 0 | 87 | 174 | 0 | -1.00 | 2 | 4 | 0 | none |
| mild | 1 | 4152 | 226 | 87 | 174 | 0 | -1.00 | 2 | 4 | 0 | none |
| mild | 2 | 4166 | 212 | 86 | 172 | 0 | -0.99 | 2 | 4 | 0 | none |
| mild | 3 | 4147 | 231 | 88 | 176 | 0 | -1.00 | 2 | 4 | 0 | none |
| mild | 4 | 4148 | 230 | 88 | 176 | 0 | -1.00 | 2 | 4 | 0 | none |
| mild | 5 | 4170 | 208 | 86 | 172 | 0 | -1.00 | 2 | 4 | 0 | none |
| bad | 1 | 3528 | 851 | 83 | 166 | 0 | -1.00 | 2 | 3 | 0 | none |
| bad | 2 | 3529 | 849 | 84 | 168 | 0 | -1.00 | 2 | 3 | 0 | none |
| bad | 3 | 3480 | 899 | 87 | 174 | 0 | -1.00 | 2 | 4 | 0 | none |
| bad | 4 | 3518 | 860 | 84 | 168 | 0 | -0.99 | 2 | 3 | 0 | none |
| bad | 5 | 3532 | 847 | 85 | 170 | 0 | -1.02 | 2 | 3 | 0 | none |
| severe | 1 | 2281 | 2098 | 74 | 148 | 0 | -1.00 | 2 | 3 | 0 | none |
| severe | 2 | 2290 | 2095 | 69 | 137 | 0 | -1.00 | 2 | 3 | 0 | none |
| severe | 3 | 2294 | 2094 | 66 | 131 | 0 | -1.00 | 2 | 3 | 0 | none |
| severe | 4 | 2198 | 2188 | 73 | 146 | 0 | -1.01 | 2 | 3 | 0 | none |
| severe | 5 | 2242 | 2138 | 74 | 148 | 0 | -1.00 | 2 | 4 | 0 | none |

This tests that the software holds up. It says nothing about whether the strategy makes money.
