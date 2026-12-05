# Other intraday tests

₹25,000 a trade, same charges and slippage, out by the close. A pass needs a positive early period and a corrected lower bound above zero on the late one.

## Finer timing, 5-minute bars

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| 5-minute range breakout | long | 7538 | -0.44 | -60.92 | -47.87 | -65.49 | no |
| 5-minute range breakdown | short | 8123 | -13.24 | -63.52 | -81.33 | -95.59 | no |
| 15-minute range breakout | long | 6830 | +0.21 | -61.23 | -45.14 | -62.98 | no |
| 15-minute range breakdown | short | 7215 | -6.72 | -53.16 | -82.34 | -96.06 | no |

## Groww guide rules, 5-minute bars

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| RSI divergence, buy | long | 2824 | -30.63 | -97.29 | -67.13 | -83.98 | no |
| RSI divergence, sell | short | 2015 | -58.37 | -101.37 | -141.53 | -167.02 | no |
| MACD divergence, buy | long | 3495 | -29.59 | -97.64 | -62.98 | -78.27 | no |
| MACD divergence, sell | short | 2580 | -57.23 | -102.34 | -139.40 | -161.60 | no |
| 3% gap up, range break | long | 27 | +0.00 | +0.00 | +0.00 | +0.00 | no |
| 3% gap down, range break | short | 20 | +0.00 | +0.00 | +0.00 | +0.00 | no |

## News proxy: big gaps on heavy volume

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| follow the gap | both | 931 | -30.35 | -75.05 | -109.17 | -158.28 | no |
| fade the gap | both | 931 | -11.71 | -60.96 | -81.45 | -127.17 | no |

## Pairs trading

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| same-industry pairs | both | 2246 | -28.03 | -90.94 | -100.10 | -107.22 | no |
