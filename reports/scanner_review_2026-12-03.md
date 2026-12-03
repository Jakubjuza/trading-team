# Vyhodnocení skeneru 2026-12-03 08:10 UTC

Náklady: poplatek 0.1 % + skluz 0.05 % na stranu (≈ 0.30 % ceny za celý obchod). Výsledky v R po nákladech.

## Odeslané signály (8)

- BTC/USDT 1h short 2026-10-24T16:00 (stop 0.21 %): T2, +7.93 R za 1 svíček
- ETH/USDT 1d short 2026-10-29T00:00 (stop 8.03 %): stop, -1.04 R za 6 svíček
- SOL/USDT 1d short 2026-10-29T00:00 (stop 8.68 %): time, +2.29 R za 20 svíček
- XRP/USDT 1d short 2026-10-29T00:00 (stop 13.56 %): time, +1.78 R za 20 svíček
- DOGE/USDT 1d short 2026-10-29T00:00 (stop 8.48 %): time, +2.27 R za 20 svíček
- SOL/USDT 1d short 2026-11-05T00:00 (stop 10.49 %): time, +1.99 R za 20 svíček
- LINK/USDT 1d short 2026-11-28T00:00 (stop 7.95 %): open, +0.63 R za 5 svíček
- LINK/USDT 1d short 2026-12-01T00:00 (stop 6.12 %): open, +0.65 R za 2 svíček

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
| BTC/USDT | 118 | 39.8 | -0.023 ± 0.273 | -2.7 | 14.76 | -0.314 | +0.291 |
| ETH/USDT | 118 | 39.8 | +0.095 ± 0.323 | +11.2 | 17.93 | -0.205 | +0.300 |
| SOL/USDT | 142 | 38.0 | +0.148 ± 0.314 | +21.0 | 15.96 | -0.161 | +0.309 |
| XRP/USDT | 115 | 36.5 | +0.011 ± 0.312 | +1.3 | 15.26 | -0.225 | +0.236 |
| ADA/USDT | 113 | 34.5 | -0.020 ± 0.340 | -2.3 | 20.4 | -0.161 | +0.141 |
| LINK/USDT | 101 | 38.6 | +0.117 ± 0.376 | +11.8 | 13.66 | -0.141 | +0.258 |
| AVAX/USDT | 115 | 34.8 | +0.187 ± 0.382 | +21.5 | 23.23 | -0.164 | +0.351 |
| DOGE/USDT | 123 | 28.5 | -0.035 ± 0.348 | -4.3 | 28.8 | -0.162 | +0.127 |
| **celkem** | 945 | 36.3 | +0.061 ± 0.118 | +57.5 | 98.88 | -0.192 | +0.253 |
| in-sample 70 % | 709 | 34.0 | +0.015 ± 0.137 | +10.4 | 89.25 | -0.171 | +0.186 |
| out-of-sample 30 % | 237 | 43.0 | +0.194 ± 0.228 | +45.9 | 20.78 | -0.249 | +0.443 |

## Strategie (celá historie, in-sample 70 % / out-of-sample 30 %)

| Strategie | Obchody | Ø R celkem | IS Ø R | OOS Ø R (95% CI) | Náhodné (OOS) |
|---|---|---|---|---|---|
| donchian_1d | 634 | +0.397 | +0.476 | +0.182 ± 0.206 | +0.077 |
| pullback_1d | 649 | +0.301 | +0.382 | +0.142 ± 0.200 | +0.079 |

## Skutečné papírové obchody (research/outcomes.jsonl)

11 uzavřených (všechny short): Σ +28,49 R, Ø +2,59 R, 6 ziskových / 5 ztrát. Denní vstup (donchian/pullback_1d) 5 obchodů Σ +7,28 R; vstup z nižších TF (`+mtf`) 6 obchodů Σ +21,21 R (dva obchody +12,4 a +13,4 R, čtyři stopy ≈ −1,1 R). Vzorek je malý a pochází z jediného výprodeje (konec 10/2026) – nic nedokazuje.

## Hypotéza H3 – `skip_weekends: true` (test 3. 12. 2026)

Předem stanovené: zvlášť pro pullback_1d a donchian_1d jen `skip_weekends: true`, ostatní parametry beze změny; stejná metodika (IS/OOS 70/30, náhodné vstupy, náklady 0,15 % na stranu).

| Strategie | Varianta | IS n / Ø R | OOS n / Ø R (95% CI) | Náhodné OOS | OOS 1. pol. | OOS 2. pol. | Mince OOS lepší |
|---|---|---|---|---|---|---|---|
| donchian_1d | dnes | 463 / +0,476 | 171 / +0,182 ± 0,206 | +0,077 | +0,045 | +0,340 | – |
| donchian_1d | bez víkendů | 405 / +0,459 | 149 / +0,284 ± 0,220 | +0,081 | +0,207 | +0,373 | 8 z 8 |
| pullback_1d | dnes | 430 / +0,382 | 219 / +0,142 ± 0,200 | +0,079 | +0,167 | +0,123 | – |
| pullback_1d | bez víkendů | 388 / +0,360 | 196 / +0,207 ± 0,199 | +0,073 | +0,186 | +0,223 | 7 z 8 (ETH horší) |

Závěr: kritérium H3 splněno u obou (OOS +0,10 R resp. +0,07 R, ≥ 100 OOS obchodů, nad náhodou, drží v obou polovinách OOS a na většině mincí). **Config se nemění**: pravidlo rutiny „in-sample není horší“ splněno není (IS −0,017 R resp. −0,022 R) a hypotéza vznikla 25. 10. 2026 pohledem právě na toto OOS okno, takže OOS není nezávislé ověření (za 10 let rozdíl víkend/všední den nebyl). Rozdíly jsou navíc hluboko uvnitř 95% CI. Další krok: ověřit na nových datech od 26. 10. 2026 (papírově, souběžně).
