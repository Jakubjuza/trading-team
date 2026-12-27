# 🔮 Price Prediction Agent – úspěšnost predikcí

Brierovo skóre (0 = dokonalé, nižší = lepší) proti **historickému základu** (jak často mince při stejné volatilitě rostla / šla do strany / padala). Skill > 0 = lepší než základ. Hodnotí se od 30 vyhodnocených predikcí. Popis, ne signál.

## Celkově

| horizont | n | Brier AI | Brier základ | skill | trefa nejpravděp. | scénáře trefeny | verdikt |
|---|---|---|---|---|---|---|---|
| 7d | 8 | 0.6232 | 0.6353 | 0.019 | 38 % | 0 % | 🧪 málo dat (8/30) |

## Vrstvy

| vrstva | n | Brier | skill vs. základ | verdikt |
|---|---|---|---|---|
| Technika a indikátory | 8 | 0.7261 | -0.143 | 🧪 málo dat (8/30) |
| Tradeři a deriváty | 8 | 0.6656 | -0.048 | 🧪 málo dat (8/30) |
| Sentiment a vyprávění | 8 | 0.594 | 0.065 | 🧪 málo dat (8/30) |
| Makro a ekonomická politika | 8 | 0.5908 | 0.07 | 🧪 málo dat (8/30) |
| Geopolitika a události | 8 | 0.5815 | 0.085 | 🧪 málo dat (8/30) |
| On-chain a toky | 8 | 0.5821 | 0.084 | 🧪 málo dat (8/30) |
| Historie (základ) | 8 | 0.6353 | 0.0 | 🧪 málo dat (8/30) |

## Posledních 10 vyhodnocených

| mince | horizont | výsledek | změna | AI (↑/→/↓) |
|---|---|---|---|---|
| SOL | 7d | side | 3.87 % | 39 %/33 %/28 % |
| ETH | 7d | side | 4.18 % | 41 %/35 %/24 % |
| BTC | 7d | up | 7.87 % | 43 %/36 %/21 % |
| XRP | 7d | up | 4.4 % | 40 %/36 %/24 % |
| AVAX | 7d | down | -5.0 % | 31 %/37 %/32 % |
| ADA | 7d | side | -3.08 % | 40 %/33 %/27 % |
| DOGE | 7d | side | 1.88 % | 35 %/38 %/27 % |
| LINK | 7d | side | -0.18 % | 37 %/34 %/29 % |
