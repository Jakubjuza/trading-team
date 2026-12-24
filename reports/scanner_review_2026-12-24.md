# Vyhodnocení skeneru 2026-12-24 08:12 UTC

Náklady: poplatek 0.1 % + skluz 0.05 % na stranu (≈ 0.30 % ceny za celý obchod). Výsledky v R po nákladech.

## Odeslané signály (10)

- BTC/USDT 1h short 2026-10-24T16:00 (stop 0.21 %): T2, +7.93 R za 1 svíček
- ETH/USDT 1d short 2026-10-29T00:00 (stop 8.03 %): stop, -1.04 R za 6 svíček
- SOL/USDT 1d short 2026-10-29T00:00 (stop 8.68 %): time, +2.29 R za 20 svíček
- XRP/USDT 1d short 2026-10-29T00:00 (stop 13.56 %): time, +1.78 R za 20 svíček
- DOGE/USDT 1d short 2026-10-29T00:00 (stop 8.48 %): time, +2.27 R za 20 svíček
- SOL/USDT 1d short 2026-11-05T00:00 (stop 10.49 %): time, +1.99 R za 20 svíček
- LINK/USDT 1d short 2026-11-28T00:00 (stop 7.95 %): time, +1.81 R za 20 svíček
- LINK/USDT 1d short 2026-12-01T00:00 (stop 6.12 %): time, +2.10 R za 20 svíček
- AVAX/USDT 1d short 2026-12-20T00:00 (stop 4.52 %): open, +0.04 R za 4 svíček
- SOL/USDT 1d short 2026-12-21T00:00 (stop 6.56 %): stop, -1.05 R za 1 svíček

Uzavřené: {'n': 9, 'win': 77.8, 'avg_r': 2.01, 'ci': 1.696, 'sum_r': 18.09, 'max_dd_r': 1.05}

## Verdikty desku vs. výsledek

| Skupina | Uzavřené obchody | Win % | Ø R | Σ R |
|---|---|---|---|---|
| schváleno (A/B) | 0 | 0.0 | +0.000 | +0.00 |
| zamítnuto (C/NO_TRADE) | 9 | 77.8 | +2.010 | +18.09 |
| bez verdiktu | 0 | 0.0 | +0.000 | +0.00 |

Desk přidává hodnotu, jen když „schváleno (A/B)“ dlouhodobě vychází lépe než „zamítnuto“.

## Backtest aktuálního nastavení (BTC/USDT 17291 svíček, ETH/USDT 17445 svíček, SOL/USDT 17447 svíček, XRP/USDT 17448 svíček, ADA/USDT 17289 svíček, LINK/USDT 17445 svíček, AVAX/USDT 17291 svíček, DOGE/USDT 17446 svíček)

| | Obchody | Win % | Ø R (95% CI) | Σ R | Max DD (R) | Náhodné Ø R | Výhoda |
|---|---|---|---|---|---|---|---|
| BTC/USDT | 104 | 41.3 | +0.032 ± 0.299 | +3.3 | 12.92 | -0.217 | +0.249 |
| ETH/USDT | 114 | 40.4 | +0.124 ± 0.333 | +14.2 | 17.93 | -0.163 | +0.287 |
| SOL/USDT | 144 | 36.8 | +0.102 ± 0.309 | +14.8 | 15.96 | -0.148 | +0.250 |
| XRP/USDT | 118 | 35.6 | -0.020 ± 0.306 | -2.3 | 15.26 | -0.123 | +0.103 |
| ADA/USDT | 114 | 35.1 | -0.009 ± 0.343 | -1.1 | 19.46 | -0.171 | +0.162 |
| LINK/USDT | 105 | 39.0 | +0.130 ± 0.369 | +13.7 | 13.66 | -0.215 | +0.345 |
| AVAX/USDT | 111 | 34.2 | +0.175 ± 0.390 | +19.5 | 21.46 | -0.066 | +0.241 |
| DOGE/USDT | 124 | 28.2 | -0.042 ± 0.346 | -5.2 | 28.8 | -0.086 | +0.044 |
| **celkem** | 934 | 36.2 | +0.061 ± 0.119 | +56.8 | 91.21 | -0.147 | +0.208 |
| in-sample 70 % | 696 | 33.9 | +0.014 ± 0.138 | +9.9 | 91.21 | -0.180 | +0.194 |
| out-of-sample 30 % | 238 | 42.9 | +0.197 ± 0.233 | +46.9 | 21.99 | -0.199 | +0.396 |

## Strategie (celá historie, in-sample 70 % / out-of-sample 30 %)

| Strategie | Obchody | Ø R celkem | IS Ø R | OOS Ø R (95% CI) | Náhodné (OOS) |
|---|---|---|---|---|---|
| donchian_1d | 635 | +0.395 | +0.473 | +0.181 ± 0.206 | +0.039 |
| pullback_1d | 653 | +0.312 | +0.389 | +0.164 ± 0.199 | +0.060 |

## Mince zvlášť (IS / OOS Ø R)

| Mince | donchian_1d | pullback_1d |
|---|---|---|
| BTC/USDT | +0.49 (n=75) / +0.23 (n=24) | +0.52 (n=66) / -0.21 (n=36) |
| ETH/USDT | +0.49 (n=60) / +0.63 (n=20) | +0.58 (n=59) / +0.42 (n=23) |
| SOL/USDT | +0.64 (n=43) / +0.21 (n=18) | +0.34 (n=46) / -0.10 (n=19) |
| XRP/USDT | +0.37 (n=61) / -0.07 (n=25) | +0.08 (n=50) / +0.50 (n=28) |
| ADA/USDT | +0.56 (n=58) / -0.05 (n=27) | +0.45 (n=61) / +0.11 (n=32) |
| LINK/USDT | +0.42 (n=62) / +0.28 (n=23) | +0.30 (n=62) / +0.15 (n=30) |
| AVAX/USDT | +0.55 (n=41) / +0.45 (n=12) | +0.50 (n=32) / +0.28 (n=24) |
| DOGE/USDT | +0.35 (n=64) / +0.01 (n=22) | +0.32 (n=55) / +0.25 (n=30) |

Žádná mince není ztrátová v IS i OOS → žádný ticker se neodebírá.

## Hypotézy (test 24. 12. 2026)

H3 má stav „k testu v rutině“. H11, H13, H14 a H20 mají jen „k testu“, ale jsou ve frontě této rutiny a stačí na ně denní data, proto jsou otestované také.
Skripty: `research/experiments/h3_weekends.py`, `h14_shorts_after_drop.py`, `h11_h13_h20_ensemble.py`.

**H3 `skip_weekends` – neprošla** (IS horší u obou)

| Strategie | Varianta | IS Ø R (n) | OOS Ø R (n) | Náhodné OOS | OOS 1. / 2. pol. |
|---|---|---|---|---|---|
| donchian_1d | dnes | +0,473 (464) | +0,181 ± 0,206 (171) | +0,039 | +0,036 / +0,351 |
| donchian_1d | skip_weekends | +0,465 (405) | +0,282 ± 0,220 (149) | +0,046 | +0,192 / +0,368 |
| pullback_1d | dnes | +0,389 (431) | +0,164 ± 0,199 (222) | +0,060 | +0,181 / +0,136 |
| pullback_1d | skip_weekends | +0,366 (389) | +0,231 ± 0,198 (199) | +0,055 | +0,224 / +0,220 |

Rozdíly jsou menší než nejistota. H3 testovalo i všech 16 předchozích kontrol s dochovanou větví na téměř stejných datech, výsledek nikdy nebyl sloučen do main, a proto se test pořád opakuje.
Hypotéza navíc vznikla pohledem na stejný OOS úsek, takže OOS tu není nezávislý důkaz.

**H14 shorty po propadu BTC ≥ 15 % / 20 dní – neprošla**

| Strategie | IS po propadu / ostatní | OOS po propadu / ostatní | OOS celé strategie dnes → bez nich |
|---|---|---|---|
| donchian_1d | +0,13 (38) / +0,16 (182) | +0,72 (6) / +0,21 (98) | +0,181 → +0,154 |
| pullback_1d | −0,42 (25) / +0,24 (200) | +0,41 (10) / +0,19 (140) | +0,164 → +0,155 |

Prahy −10 a −20 % OOS o ≥ 0,05 R nezlepšily (donchian +0,199 / +0,178, pullback +0,161 / +0,165). Vzorek v OOS je malý.

**Ensemble – H11, H13, H20** (Sharpe; H13 a H20 přepočtené na stejnou Ø expozici 16,9 %)

| Varianta | Celé období | IS | OOS (propad) | Odložený rok (výnos) |
|---|---|---|---|---|
| dnešní ensemble | 1,20 | 1,41 | 1,47 (−15 %) | −1,01 (−10,7 %) |
| H13 pevná váha 1/8 | 1,34 | 1,58 | 1,31 (−18 %) | −1,10 (−9,0 %) |
| H20 škálované držení bez signálu | 0,74 | 0,95 | 1,46 (−9 %) | −1,38 (−18,1 %) |
| H11 kanály 5–360 dní | 1,23 | 1,51 | 1,46 (−15 %) | −1,29 (−12,4 %) |

- H11 neprošla (potřeba OOS ≥ 1,57; bez jednoho kanálu 1,40–1,53). Kanály: dnešních pět + 5 a 360 dní (zadání je nevyjmenovává).
- H13 prošla podle předem daného OOS kritéria (+0,16), ale v IS i celém období je pevná váha lepší → přínos škálování není stálý. Ensemble už škáluje, nic se nemění.
- H20 neprošla podle OOS kritéria; v IS a celém období ale signál přidává hodně.

Netestováno: H15, H16, H17, H18, H21 (chtějí jiná data nebo samostatný výzkum), H22 (sběr order booku neběží).

## Závěr

- **Config beze změny.** Obě zapnuté strategie mají OOS nad nulou i nad náhodou (donchian +0,142 R, pullback +0,104 R), 95% CI obou ale zahrnuje nulu.
- brh_1h zůstává vypnutá: OOS +0,197 ± 0,233 R, ale IS jen +0,014 R, takže zlepšení není průkazné.
- Hodinová data BTC, ADA a AVAX z yfinance měla dnes o ~155 svíček méně než u ostatních mincí; denních strategií se to netýká.
- **Skutečné signály:** denní uzavřené 8, Σ +10,17 R, Ø +1,27 R, 6 v zisku (`research/outcomes.jsonl`). Vstupy +mtf 9, Σ +27,61 R, jen 3 v zisku; zisk nesou tři obchody.
  Tabulka nahoře má 9 uzavřených (+18,09 R), protože počítá i starý signál BTC 1h (+7,93 R), který desk přeskočil jako zastaralý.
- **Desk:** žádný verdikt A/B, takže se A/B a C/NO_TRADE nedají porovnat. Zamítnuté: Ø +1,27 R (n=8, bez BTC 1h); všechno jsou shorty z jednoho poklesu trhu, tedy navzájem závislé.
- **Kalibrace scénářů** (neutrální střed; cíl 10 / 50 / 10 %): 4 týdny 13 / 45 / 7, 13 týdnů 13 / 44 / 6, 26 týdnů 11 / 45 / 6 %. Zhruba v pásmu, s mírným posunem dolů; chyba 0,328 (25. 10.: 0,262).

Nejde o finanční poradenství.
