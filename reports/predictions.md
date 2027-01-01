# 🔮 Price Prediction Agent – úspěšnost predikcí

Brierovo skóre (0 = dokonalé, nižší = lepší) proti **historickému základu** (jak často mince při stejné volatilitě rostla / šla do strany / padala). Skill > 0 = lepší než základ. Hodnotí se od 30 vyhodnocených predikcí. Popis, ne signál.

## Celkově

| horizont | n | Brier AI | Brier základ | skill | trefa nejpravděp. | scénáře trefeny | verdikt |
|---|---|---|---|---|---|---|---|
| 7d | 40 | 0.6147 | 0.6127 | -0.003 | 65 % | 0 % | ❌ zatím nepřidává |

## Vrstvy

| vrstva | n | Brier | skill vs. základ | verdikt |
|---|---|---|---|---|
| Technika a indikátory | 40 | 0.65 | -0.061 | ❌ zatím nepřidává |
| Tradeři a deriváty | 40 | 0.6261 | -0.022 | ❌ zatím nepřidává |
| Sentiment a vyprávění | 40 | 0.619 | -0.01 | ❌ zatím nepřidává |
| Makro a ekonomická politika | 40 | 0.613 | -0.0 | ❌ zatím nepřidává |
| Geopolitika a události | 40 | 0.6039 | 0.014 | ❌ zatím nepřidává |
| On-chain a toky | 40 | 0.6068 | 0.01 | ❌ zatím nepřidává |
| Historie (základ) | 40 | 0.6127 | 0.0 | ❌ zatím nepřidává |

## Posledních 10 vyhodnocených

| mince | horizont | výsledek | změna | AI (↑/→/↓) |
|---|---|---|---|---|
| AVAX | 7d | side | -3.36 % | 28 %/37 %/34 % |
| LINK | 7d | side | -3.3 % | 33 %/35 %/31 % |
| XRP | 7d | down | -4.58 % | 26 %/42 %/32 % |
| ETH | 7d | up | 4.82 % | 31 %/39 %/30 % |
| BTC | 7d | side | 4.95 % | 33 %/40 %/27 % |
| SOL | 7d | side | 1.04 % | 33 %/35 %/32 % |
| ADA | 7d | side | -2.04 % | 29 %/37 %/34 % |
| LINK | 7d | side | -3.97 % | 33 %/35 %/32 % |
| DOGE | 7d | down | -7.28 % | 26 %/42 %/32 % |
| AVAX | 7d | down | -5.7 % | 28 %/37 %/35 % |
