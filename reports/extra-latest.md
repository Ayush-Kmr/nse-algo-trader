# Other intraday tests

₹25,000 a trade, same charges and slippage, out by the close. A pass needs a positive early period and a corrected lower bound above zero on the late one.

## Finer timing, 5-minute bars

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| 5-minute range breakout | long | 7537 | -6.24 | -50.10 | -89.19 | -106.23 | no |
| 5-minute range breakdown | short | 8157 | -17.91 | -73.58 | -74.71 | -88.67 | no |
| 15-minute range breakout | long | 6778 | -4.57 | -52.23 | -80.01 | -97.45 | no |
| 15-minute range breakdown | short | 7305 | -13.48 | -59.44 | -86.97 | -100.48 | no |

## Groww guide rules, 5-minute bars

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| RSI divergence, buy | long | 2854 | -21.44 | -81.74 | -68.99 | -86.36 | no |
| RSI divergence, sell | short | 1957 | -62.80 | -122.84 | -109.98 | -135.74 | no |
| MACD divergence, buy | long | 3564 | -19.15 | -73.72 | -78.06 | -92.89 | no |
| MACD divergence, sell | short | 2497 | -59.39 | -121.07 | -100.69 | -123.45 | no |
| 3% gap up, range break | long | 29 | +0.00 | +0.00 | +0.00 | +0.00 | no |
| 3% gap down, range break | short | 23 | +0.00 | +0.00 | +0.00 | +0.00 | no |

## News proxy: big gaps on heavy volume

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| follow the gap | both | 905 | -32.01 | -76.29 | -110.28 | -159.02 | no |
| fade the gap | both | 905 | -15.46 | -69.14 | -76.02 | -121.69 | no |

## Pairs trading

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| same-industry pairs | both | 2302 | -28.68 | -91.51 | -100.68 | -107.57 | no |
