# Other intraday tests

₹25,000 a trade, same charges and slippage, out by the close. A pass needs a positive early period and a corrected lower bound above zero on the late one.

## Finer timing, 5-minute bars

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| 5-minute range breakout | long | 7366 | -5.59 | -41.28 | -109.48 | -126.16 | no |
| 5-minute range breakdown | short | 8218 | -15.87 | -74.37 | -67.68 | -80.83 | no |
| 15-minute range breakout | long | 6604 | -3.03 | -44.91 | -95.13 | -113.07 | no |
| 15-minute range breakdown | short | 7366 | -12.29 | -62.35 | -78.13 | -90.98 | no |

## Groww guide rules, 5-minute bars

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| RSI divergence, buy | long | 2885 | -14.60 | -79.77 | -53.56 | -70.44 | no |
| RSI divergence, sell | short | 1922 | -64.99 | -125.49 | -108.78 | -135.58 | no |
| MACD divergence, buy | long | 3657 | -15.89 | -76.80 | -63.50 | -77.20 | no |
| MACD divergence, sell | short | 2425 | -63.49 | -127.00 | -97.19 | -119.57 | no |
| 3% gap up, range break | long | 29 | +0.00 | +0.00 | +0.00 | +0.00 | no |
| 3% gap down, range break | short | 21 | +0.00 | +0.00 | +0.00 | +0.00 | no |

## News proxy: big gaps on heavy volume

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| follow the gap | both | 904 | -32.41 | -75.04 | -113.01 | -160.79 | no |
| fade the gap | both | 904 | -17.38 | -73.98 | -72.47 | -119.69 | no |

## Pairs trading

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| same-industry pairs | both | 2277 | -29.27 | -93.84 | -99.90 | -106.84 | no |
