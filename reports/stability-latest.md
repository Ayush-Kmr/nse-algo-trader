# Stability test

**Result: PASS**

Every tick reloads state from JSON, as a real run does. Clean replay matches the backtest: **True** (85 and 85 trades).

| run | seed | ticks run | ticks lost | trades | charts | chart errors | worst day % | max open | max entries | left open | rule breaches |
|---|---|---|---|---|---|---|---|---|---|---|---|
| clean, saved and reloaded every tick | - | 4378 | 0 | 85 | 170 | 0 | -1.02 | 2 | 3 | 0 | none |
| mild | 1 | 4152 | 226 | 85 | 170 | 0 | -1.02 | 2 | 3 | 0 | none |
| mild | 2 | 4139 | 239 | 86 | 172 | 0 | -1.02 | 2 | 3 | 0 | none |
| mild | 3 | 4147 | 231 | 85 | 170 | 0 | -1.02 | 2 | 3 | 0 | none |
| mild | 4 | 4148 | 230 | 88 | 176 | 0 | -1.02 | 2 | 3 | 0 | none |
| mild | 5 | 4170 | 208 | 85 | 170 | 0 | -1.01 | 2 | 3 | 0 | none |
| bad | 1 | 3528 | 851 | 89 | 178 | 0 | -1.02 | 2 | 3 | 0 | none |
| bad | 2 | 3529 | 849 | 85 | 170 | 0 | -1.02 | 2 | 4 | 0 | none |
| bad | 3 | 3479 | 899 | 82 | 164 | 0 | -1.02 | 2 | 3 | 0 | none |
| bad | 4 | 3484 | 894 | 81 | 162 | 0 | -1.02 | 2 | 3 | 0 | none |
| bad | 5 | 3531 | 847 | 85 | 169 | 0 | -1.01 | 2 | 3 | 0 | none |
| severe | 1 | 2299 | 2085 | 73 | 146 | 0 | -1.02 | 2 | 3 | 0 | none |
| severe | 2 | 2259 | 2121 | 73 | 145 | 0 | -1.02 | 2 | 3 | 0 | none |
| severe | 3 | 2235 | 2147 | 75 | 149 | 0 | -0.99 | 2 | 3 | 0 | none |
| severe | 4 | 2195 | 2188 | 72 | 144 | 0 | -1.00 | 2 | 4 | 0 | none |
| severe | 5 | 2231 | 2148 | 69 | 138 | 0 | -1.00 | 2 | 3 | 0 | none |

This tests that the software holds up. It says nothing about whether the strategy makes money.
