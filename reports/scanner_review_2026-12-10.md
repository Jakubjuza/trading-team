# Vyhodnocení skeneru 2026-12-10 08:07 UTC

Náklady: poplatek 0.1 % + skluz 0.05 % na stranu (≈ 0.30 % ceny za celý obchod). Výsledky v R po nákladech.

## Odeslané signály (8)

- BTC/USDT 1h short 2026-10-24T16:00 (stop 0.21 %): T2, +7.93 R za 1 svíček
- ETH/USDT 1d short 2026-10-29T00:00 (stop 8.03 %): stop, -1.04 R za 6 svíček
- SOL/USDT 1d short 2026-10-29T00:00 (stop 8.68 %): time, +2.29 R za 20 svíček
- XRP/USDT 1d short 2026-10-29T00:00 (stop 13.56 %): time, +1.78 R za 20 svíček
- DOGE/USDT 1d short 2026-10-29T00:00 (stop 8.48 %): time, +2.27 R za 20 svíček
- SOL/USDT 1d short 2026-11-05T00:00 (stop 10.49 %): time, +1.99 R za 20 svíček
- LINK/USDT 1d short 2026-11-28T00:00 (stop 7.95 %): open, +2.07 R za 12 svíček
- LINK/USDT 1d short 2026-12-01T00:00 (stop 6.12 %): open, +2.31 R za 9 svíček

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
| BTC/USDT | 114 | 39.5 | -0.014 ± 0.281 | -1.6 | 14.76 | -0.275 | +0.261 |
| ETH/USDT | 114 | 40.4 | +0.116 ± 0.331 | +13.3 | 17.93 | -0.202 | +0.318 |
| SOL/USDT | 143 | 37.8 | +0.135 ± 0.312 | +19.3 | 15.96 | -0.187 | +0.322 |
| XRP/USDT | 116 | 36.2 | +0.001 ± 0.310 | +0.1 | 15.26 | -0.132 | +0.133 |
| ADA/USDT | 113 | 34.5 | +0.004 ± 0.349 | +0.4 | 20.4 | -0.151 | +0.155 |
| LINK/USDT | 102 | 39.2 | +0.151 ± 0.378 | +15.4 | 13.66 | -0.190 | +0.341 |
| AVAX/USDT | 114 | 34.2 | +0.180 ± 0.385 | +20.5 | 23.23 | -0.119 | +0.299 |
| DOGE/USDT | 122 | 28.7 | -0.026 ± 0.350 | -3.1 | 28.8 | -0.136 | +0.110 |
| **celkem** | 938 | 36.2 | +0.069 ± 0.119 | +64.3 | 98.88 | -0.174 | +0.243 |
| in-sample 70 % | 702 | 33.6 | +0.009 ± 0.138 | +6.1 | 93.48 | -0.120 | +0.129 |
| out-of-sample 30 % | 236 | 44.1 | +0.246 ± 0.235 | +58.1 | 20.78 | -0.241 | +0.487 |

## Strategie (celá historie, in-sample 70 % / out-of-sample 30 %)

| Strategie | Obchody | Ø R celkem | IS Ø R | OOS Ø R (95% CI) | Náhodné (OOS) |
|---|---|---|---|---|---|
| donchian_1d | 635 | +0.391 | +0.468 | +0.185 ± 0.205 | +0.073 |
| pullback_1d | 649 | +0.301 | +0.382 | +0.142 ± 0.200 | +0.070 |

## Hypotéza H3 – `skip_weekends: true` (zvlášť pro každou strategii, nic dalšího se nemění)

Stejná metodika jako tabulka „Strategie“: 8 mincí, denní data 2016–2026, IS/OOS 70/30, náhodné vstupy, náklady z configu.

| Strategie | Varianta | IS n | IS Ø R | OOS n | OOS Ø R (95% CI) | Náhodné (OOS) | OOS 1. pol. | OOS 2. pol. | Mince lepší |
|---|---|---|---|---|---|---|---|---|---|
| donchian_1d | nyní (false) | 463 | +0.468 | 172 | +0.185 ± 0.205 | +0.073 | +0.045 | +0.361 | – |
| donchian_1d | skip_weekends | 405 | +0.450 | 150 | +0.285 ± 0.219 | +0.091 | +0.207 | +0.376 | 8/8 |
| pullback_1d | nyní (false) | 430 | +0.382 | 219 | +0.142 ± 0.200 | +0.070 | +0.113 | +0.150 | – |
| pullback_1d | skip_weekends | 388 | +0.360 | 196 | +0.207 ± 0.199 | +0.072 | +0.166 | +0.228 | 7/8 |

Kritérium hypotézy (OOS +≥ 0,05 R, ≥ 100 OOS obchodů, výhoda nad náhodou) splněno u obou (+0,100 / +0,065 R),
obě poloviny OOS i většina mincí lepší. **Pravidlo pro změnu configu ale vyžaduje, aby in-sample nebyl horší** – IS se
zhoršil o −0,018 R (Donchian) a −0,022 R (pullback). Víkendový efekt je tedy jev posledních ~3 let, ne stabilní vlastnost
za 10 let; rozdíl OOS je navíc hluboko uvnitř CI (±0,2 R). **Verdikt: neprošla – config beze změny.**
Případný opakovaný test jen jako nová, předem stanovená hypotéza na nových datech (např. OOS jen od 12/2026).

## Závěr kontroly

- Obě zapnuté strategie mají kladné OOS Ø R a porážejí náhodné vstupy → žádné vypnutí.
- Žádný kandidát nesplnil všechna pravidla pro změnu → `scanner/config.yaml` beze změny.
- Desk: všech 6 uzavřených signálů bylo zamítnuto (C/NO_TRADE) a vyšly Ø +2,54 R; A/B zatím 0 obchodů – vzorek je malý,
  ale zatím desk hodnotu nepřidává (zamítá vydělávající signály).
- Kalibrace scénářů (neutrální střed, používá skener): pod medvědím 11–13 %, nad mediánem 44–46 %, nad býčím 6–7 %,
  v pásmu 80–83 % → v pásmu ~10/50/10 %, mírně širší horní ocas (chyba 0,305 vs. 0,262 minule).
