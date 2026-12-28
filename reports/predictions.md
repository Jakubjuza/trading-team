# 🔮 Price Prediction Agent – úspěšnost predikcí

Brierovo skóre (0 = dokonalé, nižší = lepší) proti **historickému základu** (jak často mince při stejné volatilitě rostla / šla do strany / padala). Skill > 0 = lepší než základ. Hodnotí se od 30 vyhodnocených predikcí. Popis, ne signál.

## Celkově

| horizont | n | Brier AI | Brier základ | skill | trefa nejpravděp. | scénáře trefeny | verdikt |
|---|---|---|---|---|---|---|---|
| 7d | 16 | 0.6128 | 0.6123 | -0.001 | 56 % | 0 % | 🧪 málo dat (16/30) |

## Vrstvy

| vrstva | n | Brier | skill vs. základ | verdikt |
|---|---|---|---|---|
| Technika a indikátory | 16 | 0.6787 | -0.108 | 🧪 málo dat (16/30) |
| Tradeři a deriváty | 16 | 0.6407 | -0.046 | 🧪 málo dat (16/30) |
| Sentiment a vyprávění | 16 | 0.6087 | 0.006 | 🧪 málo dat (16/30) |
| Makro a ekonomická politika | 16 | 0.6035 | 0.014 | 🧪 málo dat (16/30) |
| Geopolitika a události | 16 | 0.5914 | 0.034 | 🧪 málo dat (16/30) |
| On-chain a toky | 16 | 0.5952 | 0.028 | 🧪 málo dat (16/30) |
| Historie (základ) | 16 | 0.6123 | 0.0 | 🧪 málo dat (16/30) |

## Posledních 10 vyhodnocených

| mince | horizont | výsledek | změna | AI (↑/→/↓) |
|---|---|---|---|---|
| DOGE | 7d | side | 1.88 % | 35 %/38 %/27 % |
| LINK | 7d | side | -0.18 % | 37 %/34 %/29 % |
| XRP | 7d | side | -0.55 % | 27 %/42 %/31 % |
| SOL | 7d | side | -0.89 % | 33 %/35 %/32 % |
| BTC | 7d | side | 4.66 % | 35 %/38 %/26 % |
| ETH | 7d | side | 0.91 % | 32 %/39 %/29 % |
| LINK | 7d | side | -2.59 % | 34 %/35 %/31 % |
| ADA | 7d | down | -7.4 % | 30 %/37 %/33 % |
| AVAX | 7d | down | -7.14 % | 29 %/37 %/34 % |
| DOGE | 7d | side | -4.29 % | 32 %/37 %/31 % |
