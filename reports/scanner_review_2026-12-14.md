# Vyhodnocení skeneru 2026-12-14 08:12 UTC

Náklady: poplatek 0.1 % + skluz 0.05 % na stranu (≈ 0.30 % ceny za celý obchod). Výsledky v R po nákladech.

## Odeslané signály (8)

- BTC/USDT 1h short 2026-10-24T16:00 (stop 0.21 %): T2, +7.93 R za 1 svíček
- ETH/USDT 1d short 2026-10-29T00:00 (stop 8.03 %): stop, -1.04 R za 6 svíček
- SOL/USDT 1d short 2026-10-29T00:00 (stop 8.68 %): time, +2.29 R za 20 svíček
- XRP/USDT 1d short 2026-10-29T00:00 (stop 13.56 %): time, +1.78 R za 20 svíček
- DOGE/USDT 1d short 2026-10-29T00:00 (stop 8.48 %): time, +2.27 R za 20 svíček
- SOL/USDT 1d short 2026-11-05T00:00 (stop 10.49 %): time, +1.99 R za 20 svíček
- LINK/USDT 1d short 2026-11-28T00:00 (stop 7.95 %): open, +2.19 R za 16 svíček
- LINK/USDT 1d short 2026-12-01T00:00 (stop 6.12 %): open, +2.47 R za 13 svíček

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
| BTC/USDT | 114 | 40.4 | +0.016 ± 0.283 | +1.8 | 14.76 | -0.280 | +0.296 |
| ETH/USDT | 113 | 40.7 | +0.128 ± 0.333 | +14.5 | 17.93 | -0.169 | +0.297 |
| SOL/USDT | 144 | 37.5 | +0.125 ± 0.310 | +18.1 | 15.96 | -0.172 | +0.297 |
| XRP/USDT | 116 | 36.2 | +0.001 ± 0.310 | +0.1 | 15.26 | -0.151 | +0.152 |
| ADA/USDT | 113 | 35.4 | +0.018 ± 0.349 | +2.1 | 20.4 | -0.102 | +0.120 |
| LINK/USDT | 103 | 38.8 | +0.138 ± 0.375 | +14.3 | 13.66 | -0.132 | +0.270 |
| AVAX/USDT | 114 | 34.2 | +0.180 ± 0.385 | +20.5 | 23.23 | -0.108 | +0.288 |
| DOGE/USDT | 122 | 28.7 | -0.026 ± 0.350 | -3.1 | 28.8 | -0.096 | +0.070 |
| **celkem** | 939 | 36.4 | +0.073 ± 0.119 | +68.2 | 98.88 | -0.152 | +0.225 |
| in-sample 70 % | 705 | 34.0 | +0.021 ± 0.138 | +15.0 | 93.91 | -0.135 | +0.156 |
| out-of-sample 30 % | 234 | 43.6 | +0.227 ± 0.235 | +53.2 | 20.78 | -0.169 | +0.396 |

## Strategie (celá historie, in-sample 70 % / out-of-sample 30 %)

| Strategie | Obchody | Ø R celkem | IS Ø R | OOS Ø R (95% CI) | Náhodné (OOS) |
|---|---|---|---|---|---|
| donchian_1d | 635 | +0.392 | +0.470 | +0.181 ± 0.206 | +0.057 |
| pullback_1d | 648 | +0.303 | +0.385 | +0.142 ± 0.200 | +0.062 |

## Hypotéza H3 – `skip_weekends: true` (zvlášť pro každou strategii, nic dalšího se nemění)

Stejná metodika jako tabulka „Strategie“: 8 mincí, denní data 2016–2026, IS/OOS 70/30, náhodné vstupy, náklady z configu
(0,10 % + 0,05 % na stranu). Ano/ne přepínač → stabilita ověřena v obou polovinách OOS a po mincích (OOS).

| Strategie | Varianta | IS n | IS Ø R | OOS n | OOS Ø R (95% CI) | Náhodné (OOS) | OOS 1. pol. | OOS 2. pol. | Mince lepší |
|---|---|---|---|---|---|---|---|---|---|
| donchian_1d | nyní (false) | 464 | +0.470 | 171 | +0.181 ± 0.206 | +0.057 | +0.022 | +0.384 | – |
| donchian_1d | skip_weekends | 406 | +0.452 | 149 | +0.282 ± 0.220 | +0.062 | +0.194 | +0.381 | 8/8 |
| pullback_1d | nyní (false) | 429 | +0.385 | 219 | +0.142 ± 0.200 | +0.062 | +0.113 | +0.150 | – |
| pullback_1d | skip_weekends | 387 | +0.364 | 196 | +0.207 ± 0.199 | +0.076 | +0.166 | +0.228 | 7/8 |

Kritérium hypotézy (OOS ≥ +0,05 R, ≥ 100 OOS obchodů, výhoda nad náhodou) splněno u obou (+0,101 / +0,065 R).
**Pravidlo změny configu ale vyžaduje, aby in-sample nebyl horší** – IS se zhoršil o −0,018 R (Donchian) a −0,021 R
(pullback); u Donchianu je navíc 2. polovina OOS beze změny (+0,384 → +0,381) a celé zlepšení stojí na 1. polovině.
Rozdíl leží hluboko uvnitř CI (±0,2 R). Výsledek je shodný s kontrolou 10. 12. 2026 (větev nebyla sloučena).
**Verdikt: neprošla – config beze změny.** Opakovat jen jako novou, předem stanovenou hypotézu na datech od 12/2026.

## Závěr kontroly

- Skutečné signály: 6 uzavřených, Ø +2,54 R (Σ +15,22 R, 5/6 v zisku), 2 otevřené LINK shorty (+2,19 / +2,47 R).
  research/outcomes.jsonl (papír vč. MTF vstupů): 11 uzavřených, Σ +28,5 R (donchian +3,2, donchian+mtf +24,6,
  pullback +4,0, pullback+mtf −3,4).
- Obě zapnuté strategie mají kladné OOS Ø R a porážejí náhodné vstupy (+0,12 / +0,08 R) → žádné vypnutí.
  CI OOS (±0,2 R) ale stále zahrnuje nulu.
- Žádný kandidát nesplnil všechna pravidla → `scanner/config.yaml` beze změny.
- Desk: všech 6 uzavřených signálů zamítnuto (C/NO_TRADE), Ø +2,54 R; A/B 0 obchodů → zatím desk hodnotu nepřidává
  (malý vzorek, 1 výprodejová epizoda).
- Kalibrace scénářů (neutrální střed, 2022–2026): pod medvědím 11–13 %, nad mediánem 44–46 %, nad býčím 6–7 %,
  v pásmu 80–83 % → v pásmu ~10/50/10 %, horní ocas mírně užší (chyba 0,311).
