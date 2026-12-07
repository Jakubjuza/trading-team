# Vyhodnocení skeneru 2026-12-07 08:09 UTC

Náklady: poplatek 0.1 % + skluz 0.05 % na stranu (≈ 0.30 % ceny za celý obchod). Výsledky v R po nákladech.

## Odeslané signály (8)

- BTC/USDT 1h short 2026-10-24T16:00 (stop 0.21 %): T2, +7.93 R za 1 svíček
- ETH/USDT 1d short 2026-10-29T00:00 (stop 8.03 %): stop, -1.04 R za 6 svíček
- SOL/USDT 1d short 2026-10-29T00:00 (stop 8.68 %): time, +2.29 R za 20 svíček
- XRP/USDT 1d short 2026-10-29T00:00 (stop 13.56 %): time, +1.78 R za 20 svíček
- DOGE/USDT 1d short 2026-10-29T00:00 (stop 8.48 %): time, +2.27 R za 20 svíček
- SOL/USDT 1d short 2026-11-05T00:00 (stop 10.49 %): time, +1.99 R za 20 svíček
- LINK/USDT 1d short 2026-11-28T00:00 (stop 7.95 %): open, +1.94 R za 9 svíček
- LINK/USDT 1d short 2026-12-01T00:00 (stop 6.12 %): open, +2.14 R za 6 svíček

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
| BTC/USDT | 115 | 40.0 | -0.009 ± 0.278 | -1.1 | 14.76 | -0.288 | +0.279 |
| ETH/USDT | 116 | 40.5 | +0.117 ± 0.327 | +13.6 | 17.93 | -0.178 | +0.295 |
| SOL/USDT | 142 | 38.0 | +0.144 ± 0.313 | +20.5 | 15.96 | -0.129 | +0.273 |
| XRP/USDT | 116 | 36.2 | +0.001 ± 0.310 | +0.1 | 15.26 | -0.184 | +0.185 |
| ADA/USDT | 113 | 34.5 | +0.004 ± 0.349 | +0.4 | 20.4 | -0.105 | +0.109 |
| LINK/USDT | 102 | 39.2 | +0.151 ± 0.378 | +15.4 | 13.66 | -0.192 | +0.343 |
| AVAX/USDT | 115 | 34.8 | +0.186 ± 0.382 | +21.4 | 23.23 | -0.180 | +0.366 |
| DOGE/USDT | 123 | 28.5 | -0.035 ± 0.348 | -4.3 | 28.8 | -0.138 | +0.103 |
| **celkem** | 942 | 36.4 | +0.070 ± 0.119 | +66.0 | 98.88 | -0.173 | +0.243 |
| in-sample 70 % | 705 | 33.8 | +0.010 ± 0.137 | +6.7 | 92.28 | -0.144 | +0.154 |
| out-of-sample 30 % | 237 | 44.3 | +0.250 ± 0.234 | +59.3 | 20.78 | -0.165 | +0.415 |

## Strategie (celá historie, in-sample 70 % / out-of-sample 30 %)

| Strategie | Obchody | Ø R celkem | IS Ø R | OOS Ø R (95% CI) | Náhodné (OOS) |
|---|---|---|---|---|---|
| donchian_1d | 635 | +0.393 | +0.470 | +0.182 ± 0.206 | +0.074 |
| pullback_1d | 649 | +0.301 | +0.382 | +0.142 ± 0.200 | +0.056 |


## Hypotéza H3 – `skip_weekends: true` (test 7. 12. 2026, ostatní parametry beze změny)

| Strategie | Varianta | IS n | IS Ø R | OOS n | OOS Ø R (95% CI) | Náhodné (OOS) |
|---|---|---|---|---|---|---|
| pullback_1d | aktuální | 430 | +0.382 | 219 | +0.142 ± 0.200 | +0.056 |
| pullback_1d | skip_weekends | 388 | +0.360 | 196 | +0.207 ± 0.199 | +0.084 |
| donchian_1d | aktuální | 464 | +0.470 | 171 | +0.182 ± 0.206 | +0.074 |
| donchian_1d | skip_weekends | 405 | +0.450 | 149 | +0.284 ± 0.220 | +0.076 |

Výsledek: **neprošla** – OOS se zlepšil o ≥ 0,05 R a porazil náhodu, ale in-sample je u obou strategií horší
(předem daná podmínka „IS není horší“). Config beze změny.

## Rozhodnutí

Beze změny configu: obě zapnuté strategie mají OOS Ø R > 0 a porážejí náhodné vstupy (donchian +0,108, pullback +0,086 R);
žádný kandidát nesplnil všechna kritéria. Nejde o finanční poradenství.
