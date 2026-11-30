# Vyhodnocení skeneru 2026-11-30 08:09 UTC

Náklady: poplatek 0.1 % + skluz 0.05 % na stranu (≈ 0.30 % ceny za celý obchod). Výsledky v R po nákladech.

## Odeslané signály (7)

- BTC/USDT 1h short 2026-10-24T16:00 (stop 0.21 %): T2, +7.93 R za 1 svíček
- ETH/USDT 1d short 2026-10-29T00:00 (stop 8.03 %): stop, -1.04 R za 6 svíček
- SOL/USDT 1d short 2026-10-29T00:00 (stop 8.68 %): time, +2.29 R za 20 svíček
- XRP/USDT 1d short 2026-10-29T00:00 (stop 13.56 %): time, +1.78 R za 20 svíček
- DOGE/USDT 1d short 2026-10-29T00:00 (stop 8.48 %): time, +2.27 R za 20 svíček
- SOL/USDT 1d short 2026-11-05T00:00 (stop 10.49 %): time, +1.99 R za 20 svíček
- LINK/USDT 1d short 2026-11-28T00:00 (stop 7.95 %): open, -0.10 R za 2 svíček

Uzavřené: {'n': 6, 'win': 83.3, 'avg_r': 2.536, 'ci': 2.343, 'sum_r': 15.22, 'max_dd_r': 1.04}

## Verdikty desku vs. výsledek

| Skupina | Uzavřené obchody | Win % | Ø R | Σ R |
|---|---|---|---|---|
| schváleno (A/B) | 0 | 0.0 | +0.000 | +0.00 |
| zamítnuto (C/NO_TRADE) | 6 | 83.3 | +2.536 | +15.22 |
| bez verdiktu | 0 | 0.0 | +0.000 | +0.00 |

Desk přidává hodnotu, jen když „schváleno (A/B)“ dlouhodobě vychází lépe než „zamítnuto“.

## Backtest aktuálního nastavení (BTC/USDT 17448 svíček, ETH/USDT 17445 svíček, SOL/USDT 17447 svíček, XRP/USDT 17448 svíček, ADA/USDT 17445 svíček, LINK/USDT 17445 svíček, AVAX/USDT 17445 svíček, DOGE/USDT 17446 svíček)

| | Obchody | Win % | Ø R (95% CI) | Σ R | Max DD (R) | Náhodné Ø R | Výhoda |
|---|---|---|---|---|---|---|---|
| BTC/USDT | 119 | 39.5 | -0.033 ± 0.271 | -3.9 | 14.76 | -0.297 | +0.264 |
| ETH/USDT | 117 | 40.2 | +0.106 ± 0.325 | +12.4 | 17.93 | -0.231 | +0.337 |
| SOL/USDT | 140 | 37.9 | +0.137 ± 0.315 | +19.2 | 15.96 | -0.170 | +0.307 |
| XRP/USDT | 114 | 36.8 | +0.022 ± 0.314 | +2.5 | 15.26 | -0.182 | +0.204 |
| ADA/USDT | 113 | 34.5 | -0.020 ± 0.340 | -2.3 | 20.4 | -0.111 | +0.091 |
| LINK/USDT | 100 | 39.0 | +0.131 ± 0.379 | +13.1 | 13.66 | -0.146 | +0.277 |
| AVAX/USDT | 114 | 35.1 | +0.199 ± 0.385 | +22.7 | 23.23 | -0.125 | +0.324 |
| DOGE/USDT | 125 | 28.0 | -0.053 ± 0.343 | -6.6 | 28.8 | -0.076 | +0.023 |
| **celkem** | 942 | 36.3 | +0.060 ± 0.118 | +57.0 | 98.88 | -0.167 | +0.227 |
| in-sample 70 % | 705 | 33.9 | +0.013 ± 0.138 | +9.4 | 87.38 | -0.120 | +0.133 |
| out-of-sample 30 % | 237 | 43.5 | +0.201 ± 0.227 | +47.6 | 20.78 | -0.220 | +0.421 |

## Strategie (celá historie, in-sample 70 % / out-of-sample 30 %)

| Strategie | Obchody | Ø R celkem | IS Ø R | OOS Ø R (95% CI) | Náhodné (OOS) |
|---|---|---|---|---|---|
| donchian_1d | 635 | +0.395 | +0.473 | +0.182 ± 0.206 | +0.066 |
| pullback_1d | 648 | +0.296 | +0.382 | +0.134 ± 0.199 | +0.077 |

## Hypotéza H3 – `skip_weekends: true` (research/knowledge.md)

Test přesně podle předem stanovené hypotézy: jen přepínač `skip_weekends` zvlášť pro každou strategii, ostatní parametry
beze změny, IS/OOS 70/30, náhodné vstupy, náklady z configu (0,15 % na stranu). Ø R po nákladech.

| Strategie | Varianta | IS n | IS Ø R | OOS n | OOS Ø R (95% CI) | Náhodné (OOS) | OOS 1. pol. | OOS 2. pol. | Mince lepší |
|---|---|---|---|---|---|---|---|---|---|
| donchian_1d | dnes (false) | 464 | +0.473 | 171 | +0.182 ± 0.206 | +0.066 | +0.045 (96) | +0.340 (76) | |
| donchian_1d | skip_weekends | 406 | +0.456 | 148 | +0.270 ± 0.220 | +0.086 | +0.207 (80) | +0.345 (68) | 8 / 8 |
| pullback_1d | dnes (false) | 430 | +0.382 | 219 | +0.134 ± 0.199 | +0.077 | +0.181 (94) | +0.089 (126) | |
| pullback_1d | skip_weekends | 388 | +0.360 | 195 | +0.191 ± 0.198 | +0.075 | +0.186 (85) | +0.195 (110) | 7 / 8 |

Výsledek: **neprošla**. Vlastní prahy hypotézy OOS splňuje (≥ 100 OOS obchodů, +0,088 / +0,057 R, nad náhodou),
ale pravidlo pro změnu configu ne – **in-sample je u obou strategií horší** (−0,017 / −0,022 R: víkendové vstupy byly
v IS nadprůměrné). Navíc hypotéza vznikla 25. 10. 2026 právě pohledem na tento OOS úsek, takže OOS není nezávislé
ověření; zlepšení je hluboko uvnitř 95% CI. Druhá polovina OOS u Donchianu bez rozdílu (+0,005), u pullbacku
první polovina bez rozdílu (+0,005). Config beze změny; znovu otevřít jen na datech od 30. 11. 2026.

## Závěr kontroly

- Obě zapnuté strategie mají OOS Ø R > 0 a porážejí náhodné vstupy → bez návrhu na vypnutí.
- Žádný kandidát nesplnil všechny podmínky pro změnu (H3 selhala na in-sample) → **config beze změny**.
- Desk: 0 uzavřených obchodů se stupněm A/B; všech 6 uzavřených denních/1H signálů dostalo C/NO_TRADE a skončilo
  +2,54 R průměrně (5 ze 6 v zisku) – vzorek je malý, ale zatím desk hodnotu nepřidává (H12 čeká na ≥ 50 obchodů).
- Kalibrace scénářů (reports/scenarios.md, neutrální střed 2022–2026): pod medvědím 11–12 %, nad mediánem 44–46 %,
  nad býčím 6–7 % – v pásmu ~10/50/10, horní ocas mírně podhodnocený.
