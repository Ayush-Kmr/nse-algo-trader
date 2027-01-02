# Other intraday tests

₹25,000 a trade, same charges and slippage, out by the close. A pass needs a positive early period and a corrected lower bound above zero on the late one.

## Finer timing, 5-minute bars

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| 5-minute range breakout | long | 7544 | +0.41 | -30.34 | -111.73 | -126.35 | no |
| 5-minute range breakdown | short | 8080 | -22.82 | -79.65 | -77.55 | -91.91 | no |
| 15-minute range breakout | long | 6790 | +2.00 | -34.29 | -100.20 | -115.58 | no |
| 15-minute range breakdown | short | 7177 | -14.46 | -66.09 | -77.87 | -92.37 | no |

## Groww guide rules, 5-minute bars

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| RSI divergence, buy | long | 2813 | -20.11 | -73.61 | -81.37 | -98.75 | no |
| RSI divergence, sell | short | 1916 | -75.69 | -140.40 | -109.06 | -129.81 | no |
| MACD divergence, buy | long | 3603 | -15.99 | -66.09 | -83.11 | -97.04 | no |
| MACD divergence, sell | short | 2489 | -70.13 | -133.14 | -106.96 | -122.88 | no |
| 3% gap up, range break | long | 30 | +0.00 | +0.00 | +0.00 | +0.00 | no |
| 3% gap down, range break | short | 22 | +0.00 | +0.00 | +0.00 | +0.00 | no |

## News proxy: big gaps on heavy volume

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| follow the gap | both | 905 | -32.38 | -75.48 | -111.70 | -158.98 | no |
| fade the gap | both | 905 | -15.72 | -69.56 | -75.77 | -120.91 | no |

## Pairs trading

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| same-industry pairs | both | 2139 | -28.63 | -94.31 | -98.32 | -105.38 | no |
