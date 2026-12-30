# 🔮 Price Prediction Agent – úspěšnost predikcí

Brierovo skóre (0 = dokonalé, nižší = lepší) proti **historickému základu** (jak často mince při stejné volatilitě rostla / šla do strany / padala). Skill > 0 = lepší než základ. Hodnotí se od 30 vyhodnocených predikcí. Popis, ne signál.

## Celkově

| horizont | n | Brier AI | Brier základ | skill | trefa nejpravděp. | scénáře trefeny | verdikt |
|---|---|---|---|---|---|---|---|
| 7d | 24 | 0.6091 | 0.6064 | -0.005 | 62 % | 0 % | 🧪 málo dat (24/30) |

## Vrstvy

| vrstva | n | Brier | skill vs. základ | verdikt |
|---|---|---|---|---|
| Technika a indikátory | 24 | 0.6542 | -0.079 | 🧪 málo dat (24/30) |
| Tradeři a deriváty | 24 | 0.6346 | -0.047 | 🧪 málo dat (24/30) |
| Sentiment a vyprávění | 24 | 0.6077 | -0.002 | 🧪 málo dat (24/30) |
| Makro a ekonomická politika | 24 | 0.6068 | -0.001 | 🧪 málo dat (24/30) |
| Geopolitika a události | 24 | 0.5963 | 0.017 | 🧪 málo dat (24/30) |
| On-chain a toky | 24 | 0.5982 | 0.014 | 🧪 málo dat (24/30) |
| Historie (základ) | 24 | 0.6064 | 0.0 | 🧪 málo dat (24/30) |

## Posledních 10 vyhodnocených

| mince | horizont | výsledek | změna | AI (↑/→/↓) |
|---|---|---|---|---|
| AVAX | 7d | down | -7.14 % | 29 %/37 %/34 % |
| DOGE | 7d | side | -4.29 % | 32 %/37 %/31 % |
| BTC | 7d | up | 6.78 % | 32 %/38 %/30 % |
| ETH | 7d | side | 3.4 % | 30 %/38 %/32 % |
| SOL | 7d | side | 2.19 % | 32 %/35 %/32 % |
| XRP | 7d | side | -0.57 % | 26 %/42 %/33 % |
| DOGE | 7d | side | -3.14 % | 26 %/40 %/34 % |
| AVAX | 7d | down | -4.11 % | 28 %/37 %/35 % |
| LINK | 7d | side | -3.71 % | 34 %/35 %/31 % |
| ADA | 7d | side | -2.81 % | 28 %/37 %/35 % |
