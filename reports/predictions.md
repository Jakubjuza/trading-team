# 🔮 Price Prediction Agent – úspěšnost predikcí

Brierovo skóre (0 = dokonalé, nižší = lepší) proti **historickému základu** (jak často mince při stejné volatilitě rostla / šla do strany / padala). Skill > 0 = lepší než základ. Hodnotí se od 30 vyhodnocených predikcí. Popis, ne signál.

## Celkově

| horizont | n | Brier AI | Brier základ | skill | trefa nejpravděp. | scénáře trefeny | verdikt |
|---|---|---|---|---|---|---|---|
| 7d | 48 | 0.6219 | 0.619 | -0.005 | 60 % | 0 % | ❌ zatím nepřidává |

## Vrstvy

| vrstva | n | Brier | skill vs. základ | verdikt |
|---|---|---|---|---|
| Technika a indikátory | 48 | 0.6569 | -0.061 | ❌ zatím nepřidává |
| Tradeři a deriváty | 48 | 0.632 | -0.021 | ❌ zatím nepřidává |
| Sentiment a vyprávění | 48 | 0.6313 | -0.02 | ❌ zatím nepřidává |
| Makro a ekonomická politika | 48 | 0.621 | -0.003 | ❌ zatím nepřidává |
| Geopolitika a události | 48 | 0.6101 | 0.015 | ❌ zatím nepřidává |
| On-chain a toky | 48 | 0.6151 | 0.006 | ❌ zatím nepřidává |
| Historie (základ) | 48 | 0.619 | 0.0 | ❌ zatím nepřidává |

## Posledních 10 vyhodnocených

| mince | horizont | výsledek | změna | AI (↑/→/↓) |
|---|---|---|---|---|
| DOGE | 7d | down | -7.28 % | 26 %/42 %/32 % |
| AVAX | 7d | down | -5.7 % | 28 %/37 %/35 % |
| ETH | 7d | side | -0.72 % | 32 %/39 %/29 % |
| SOL | 7d | side | -4.39 % | 35 %/35 %/30 % |
| XRP | 7d | down | -10.2 % | 32 %/40 %/28 % |
| BTC | 7d | side | -3.74 % | 35 %/40 %/25 % |
| DOGE | 7d | down | -12.51 % | 26 %/42 %/32 % |
| AVAX | 7d | down | -9.54 % | 29 %/37 %/34 % |
| ADA | 7d | down | -6.64 % | 30 %/37 %/33 % |
| LINK | 7d | down | -9.24 % | 34 %/35 %/31 % |
