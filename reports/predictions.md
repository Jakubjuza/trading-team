# 🔮 Price Prediction Agent – úspěšnost predikcí

Brierovo skóre (0 = dokonalé, nižší = lepší) proti **historickému základu** (jak často mince při stejné volatilitě rostla / šla do strany / padala). Skill > 0 = lepší než základ. Hodnotí se od 30 vyhodnocených predikcí. Popis, ne signál.

## Celkově

| horizont | n | Brier AI | Brier základ | skill | trefa nejpravděp. | scénáře trefeny | verdikt |
|---|---|---|---|---|---|---|---|
| 7d | 32 | 0.6073 | 0.6036 | -0.006 | 69 % | 0 % | ❌ zatím nepřidává |

## Vrstvy

| vrstva | n | Brier | skill vs. základ | verdikt |
|---|---|---|---|---|
| Technika a indikátory | 32 | 0.6532 | -0.082 | ❌ zatím nepřidává |
| Tradeři a deriváty | 32 | 0.6265 | -0.038 | ❌ zatím nepřidává |
| Sentiment a vyprávění | 32 | 0.609 | -0.009 | ❌ zatím nepřidává |
| Makro a ekonomická politika | 32 | 0.6049 | -0.002 | ❌ zatím nepřidává |
| Geopolitika a události | 32 | 0.5942 | 0.015 | ❌ zatím nepřidává |
| On-chain a toky | 32 | 0.5974 | 0.01 | ❌ zatím nepřidává |
| Historie (základ) | 32 | 0.6036 | 0.0 | ❌ zatím nepřidává |

## Posledních 10 vyhodnocených

| mince | horizont | výsledek | změna | AI (↑/→/↓) |
|---|---|---|---|---|
| LINK | 7d | side | -3.71 % | 34 %/35 %/31 % |
| ADA | 7d | side | -2.81 % | 28 %/37 %/35 % |
| ETH | 7d | side | 3.21 % | 32 %/38 %/29 % |
| SOL | 7d | side | -0.07 % | 34 %/35 %/31 % |
| BTC | 7d | side | 4.07 % | 35 %/39 %/26 % |
| XRP | 7d | side | -2.89 % | 26 %/42 %/32 % |
| DOGE | 7d | down | -8.07 % | 28 %/41 %/31 % |
| ADA | 7d | side | -2.81 % | 29 %/37 %/34 % |
| AVAX | 7d | side | -3.36 % | 28 %/37 %/34 % |
| LINK | 7d | side | -3.3 % | 33 %/35 %/31 % |
