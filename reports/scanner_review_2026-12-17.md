# Vyhodnocení skeneru 2026-12-17 08:12 UTC

Náklady: poplatek 0.1 % + skluz 0.05 % na stranu (≈ 0.30 % ceny za celý obchod). Výsledky v R po nákladech.

## Odeslané signály (8)

- BTC/USDT 1h short 2026-10-24T16:00 (stop 0.21 %): T2, +7.93 R za 1 svíček
- ETH/USDT 1d short 2026-10-29T00:00 (stop 8.03 %): stop, -1.04 R za 6 svíček
- SOL/USDT 1d short 2026-10-29T00:00 (stop 8.68 %): time, +2.29 R za 20 svíček
- XRP/USDT 1d short 2026-10-29T00:00 (stop 13.56 %): time, +1.78 R za 20 svíček
- DOGE/USDT 1d short 2026-10-29T00:00 (stop 8.48 %): time, +2.27 R za 20 svíček
- SOL/USDT 1d short 2026-11-05T00:00 (stop 10.49 %): time, +1.99 R za 20 svíček
- LINK/USDT 1d short 2026-11-28T00:00 (stop 7.95 %): open, +2.14 R za 19 svíček
- LINK/USDT 1d short 2026-12-01T00:00 (stop 6.12 %): open, +2.41 R za 16 svíček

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
| BTC/USDT | 114 | 39.5 | -0.014 ± 0.281 | -1.6 | 14.76 | -0.305 | +0.291 |
| ETH/USDT | 113 | 40.7 | +0.128 ± 0.333 | +14.5 | 17.93 | -0.249 | +0.377 |
| SOL/USDT | 144 | 36.8 | +0.102 ± 0.309 | +14.8 | 15.96 | -0.169 | +0.271 |
| XRP/USDT | 117 | 35.9 | -0.009 ± 0.308 | -1.1 | 15.26 | -0.143 | +0.134 |
| ADA/USDT | 114 | 35.1 | +0.008 ± 0.346 | +0.9 | 20.4 | -0.155 | +0.163 |
| LINK/USDT | 104 | 39.4 | +0.143 ± 0.372 | +14.9 | 13.66 | -0.173 | +0.316 |
| AVAX/USDT | 114 | 33.3 | +0.136 ± 0.381 | +15.5 | 23.23 | -0.152 | +0.288 |
| DOGE/USDT | 126 | 28.6 | -0.034 ± 0.343 | -4.3 | 28.8 | -0.109 | +0.075 |
| **celkem** | 946 | 36.0 | +0.056 ± 0.118 | +53.4 | 98.88 | -0.181 | +0.237 |
| in-sample 70 % | 706 | 33.6 | +0.003 ± 0.137 | +2.0 | 94.08 | -0.125 | +0.128 |
| out-of-sample 30 % | 240 | 43.3 | +0.214 ± 0.231 | +51.4 | 20.78 | -0.143 | +0.357 |

## Strategie (celá historie, in-sample 70 % / out-of-sample 30 %)

| Strategie | Obchody | Ø R celkem | IS Ø R | OOS Ø R (95% CI) | Náhodné (OOS) |
|---|---|---|---|---|---|
| donchian_1d | 635 | +0.391 | +0.468 | +0.181 ± 0.206 | +0.067 |
| pullback_1d | 649 | +0.307 | +0.392 | +0.142 ± 0.200 | +0.085 |


## Hypotéza H3 – `skip_weekends: true` (test 2026-12-17)

Předem stanoveno v `research/knowledge.md`: jen přepínač `skip_weekends` zvlášť pro každou strategii, jiné parametry beze změny; IS/OOS 70/30, náhodné vstupy, náklady z config. Skript `research/experiments/h3_weekends.py`.

| Strategie | Varianta | IS n / Ø R | OOS n | OOS Ø R (95% CI) | Náhodné (OOS) | OOS 1. pol. | OOS 2. pol. | OOS víkendové vstupy |
|---|---|---|---|---|---|---|---|---|
| donchian_1d | dnes | 464 / +0.468 | 171 | +0.181 ± 0.206 | +0.067 | +0.022 (96) | +0.384 (75) | −0.061 ± 0.44 (39) |
| donchian_1d | skip_weekends | 406 / +0.456 | 149 | +0.282 ± 0.220 | +0.075 | +0.194 (79) | +0.381 (70) | – |
| pullback_1d | dnes | 430 / +0.392 | 219 | +0.142 ± 0.200 | +0.085 | +0.158 (102) | +0.125 (122) | −0.141 ± 0.56 (44) |
| pullback_1d | skip_weekends | 388 / +0.371 | 196 | +0.207 ± 0.199 | +0.073 | +0.200 (92) | +0.205 (109) | – |

Mince lepší v OOS: donchian 8/8, pullback 6/8.

Kritéria (vše musí platit): OOS ≥ 100 ✅ obě · OOS zlepšení ≥ +0,05 R ✅ (donchian +0,10, pullback +0,07) · nad náhodou ✅ · **IS nehorší ❌** (donchian −0,012, pullback −0,021) · obě poloviny OOS: pullback ✅, **donchian ❌** (2. pol. −0,003) · většina mincí ✅.

**Výsledek: neprošla** (IS horší u obou; rozdíl malý, ale pravidlo je předem dané). Zlepšení se objevuje jen v posledních ~3 letech, v 10leté historii ne – spíš efekt období než stálá vlastnost. Config beze změny.
