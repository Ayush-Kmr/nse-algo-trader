# Other intraday tests

₹25,000 a trade, same charges and slippage, out by the close. A pass needs a positive early period and a corrected lower bound above zero on the late one.

## Finer timing, 5-minute bars

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| 5-minute range breakout | long | 7632 | -4.05 | -48.02 | -84.63 | -101.31 | no |
| 5-minute range breakdown | short | 8029 | -10.64 | -66.70 | -66.72 | -81.10 | no |
| 15-minute range breakout | long | 6870 | -3.12 | -49.93 | -78.84 | -95.81 | no |
| 15-minute range breakdown | short | 7186 | -5.33 | -55.91 | -71.64 | -85.67 | no |

## Groww guide rules, 5-minute bars

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| RSI divergence, buy | long | 2852 | -30.10 | -93.39 | -73.40 | -89.69 | no |
| RSI divergence, sell | short | 1980 | -64.74 | -123.87 | -113.78 | -139.65 | no |
| MACD divergence, buy | long | 3578 | -28.61 | -89.32 | -76.55 | -90.44 | no |
| MACD divergence, sell | short | 2514 | -60.12 | -117.45 | -112.75 | -135.63 | no |
| 3% gap up, range break | long | 27 | +0.00 | +0.00 | +0.00 | +0.00 | no |
| 3% gap down, range break | short | 22 | +0.00 | +0.00 | +0.00 | +0.00 | no |

## News proxy: big gaps on heavy volume

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| follow the gap | both | 914 | -33.74 | -77.82 | -112.72 | -161.23 | no |
| fade the gap | both | 914 | -12.09 | -65.06 | -74.08 | -119.56 | no |

## Pairs trading

| test | side | trades | gross ₹/trade | early net ₹ | late net ₹ | late lower bound | pass |
|---|---|---|---|---|---|---|---|
| same-industry pairs | both | 2273 | -27.65 | -91.39 | -98.87 | -105.89 | no |
