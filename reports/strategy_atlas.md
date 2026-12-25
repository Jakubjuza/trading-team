# Atlas strategií – 15 rodin, 7 timeframů, poplatky MEXC (27. 10. 2026)

Otázka: je mezi běžnými pravidlovými strategiemi na kterémkoli timeframu něco, co po poplatcích MEXC vydělává spolehlivěji než náhoda? Metoda stanovená předem je v hlavičce `research/experiments/strategy_atlas.py`.

- **42 048 kombinací** (15 rodin, 248 variant × 7 timeframů × 3 filtry × 4 výstupy × long/short), 8 mincí.
- 12h: 5952 kombinací, 1038 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- 15m: 5952 kombinací, 4066 s, data od BTC 01/2022, ETH 01/2022, SOL 01/2022, XRP 01/2022, ADA 01/2022, LINK 01/2022, AVAX 01/2022, DOGE 01/2022
- 1d: 5952 kombinací, 777 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- 1h: 5952 kombinací, 1209 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- 2h: 5952 kombinací, 915 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- 4h: 5952 kombinací, 796 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- 6h: 5952 kombinací, 1098 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- sent_1d: 192 kombinací, 823 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- sent_4h: 192 kombinací, 2 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- Poplatky na stranu: **MEXC futures taker 0,02 % + skluz 0,03 % = 0,05 % (rozhoduje)**; MEXC spot taker 0,08 %; maker 0 % (optimistická mez); 0,15 % (dřívější testy). Funding nezapočten. Poplatky MEXC podle [MEXC, 11/2025](https://www.mexc.com/ru-RU/crypto-pulse/article/mexc-trading-fees-complete-guide-39643).
- IS do 12/2023 (15M od 1/2022), OOS 1/2024–6/2025, HOLDOUT 7/2025–dnes. R = výsledek po poplatcích / riziko (vzdálenost stopu; bez stopu 2 ATR).

## 1. Mají rodiny strategií výhodu? (hlavní scénář poplatků)

„Nad náhodou“ = podíl kombinací, jejichž Ø R v daném období je nad mediánem jejich vlastních náhodných vstupů (bez výhody by to bylo ~50 %). „Obě nad p95“ = OOS i HOLDOUT nad 95. percentilem náhody (čistou náhodou ~0,25 %).

| Rodina | Směr | Kombinací | OOS > 0 | HOLDOUT > 0 | OOS nad náhodou | HOLDOUT nad náhodou | Obě nad p95 | Medián OOS R | Medián HOLDOUT R |
|---|---|---|---|---|---|---|---|---|---|
| Bollinger průraz | long | 336 | 81% | 74% | 94% | 90% | 52,4% | +0,25 | +0,14 |
| Bollinger průraz | short | 336 | 32% | 80% | 54% | 79% | 8,9% | -0,06 | +0,14 |
| Bollinger návrat | long | 336 | 21% | 24% | 18% | 32% | 0,0% | -0,11 | -0,09 |
| Bollinger návrat | short | 336 | 33% | 62% | 44% | 35% | 2,1% | -0,05 | +0,05 |
| svíčkové vzory | long | 168 | 50% | 35% | 63% | 54% | 3,0% | -0,00 | -0,04 |
| svíčkové vzory | short | 168 | 23% | 76% | 57% | 56% | 1,2% | -0,06 | +0,10 |
| Donchian průraz | long | 420 | 80% | 61% | 95% | 82% | 33,3% | +0,25 | +0,05 |
| Donchian průraz | short | 420 | 30% | 77% | 51% | 53% | 1,0% | -0,08 | +0,13 |
| strach a chamtivost | long | 192 | 35% | 19% | 23% | 18% | 0,5% | -0,16 | -0,40 |
| strach a chamtivost | short | 192 | 41% | 18% | 48% | 14% | 1,6% | +0,04 | -0,18 |
| Keltner průraz | long | 252 | 80% | 68% | 96% | 89% | 50,0% | +0,19 | +0,11 |
| Keltner průraz | short | 252 | 40% | 72% | 56% | 70% | 9,9% | -0,05 | +0,12 |
| protnutí 2 průměrů | long | 16128 | 66% | 51% | 70% | 69% | 9,9% | +0,16 | +0,00 |
| protnutí 2 průměrů | short | 16128 | 31% | 78% | 69% | 49% | 4,8% | -0,07 | +0,17 |
| MACD | long | 504 | 63% | 46% | 78% | 60% | 10,1% | +0,10 | -0,01 |
| MACD | short | 504 | 45% | 71% | 80% | 36% | 4,4% | -0,01 | +0,06 |
| cena × průměr | long | 840 | 54% | 48% | 56% | 53% | 5,2% | +0,02 | -0,00 |
| cena × průměr | short | 840 | 37% | 74% | 88% | 41% | 7,4% | -0,02 | +0,07 |
| momentum ROC | long | 336 | 56% | 46% | 58% | 56% | 4,2% | +0,02 | -0,02 |
| momentum ROC | short | 336 | 32% | 72% | 80% | 37% | 5,7% | -0,04 | +0,07 |
| RSI momentum | long | 252 | 62% | 57% | 76% | 71% | 15,5% | +0,06 | +0,02 |
| RSI momentum | short | 252 | 37% | 81% | 86% | 60% | 10,7% | -0,02 | +0,08 |
| RSI návrat | long | 336 | 23% | 18% | 22% | 28% | 0,0% | -0,09 | -0,11 |
| RSI návrat | short | 336 | 24% | 56% | 36% | 43% | 5,1% | -0,07 | +0,03 |
| Stochastic | long | 168 | 22% | 13% | 18% | 18% | 0,0% | -0,11 | -0,11 |
| Stochastic | short | 168 | 11% | 67% | 28% | 59% | 3,0% | -0,07 | +0,06 |
| Supertrend | long | 252 | 67% | 48% | 83% | 63% | 7,9% | +0,14 | -0,01 |
| Supertrend | short | 252 | 55% | 77% | 79% | 47% | 2,8% | +0,02 | +0,11 |
| sweep & reclaim | long | 168 | 34% | 10% | 19% | 12% | 0,0% | -0,10 | -0,15 |
| sweep & reclaim | short | 168 | 12% | 63% | 24% | 29% | 0,0% | -0,11 | +0,05 |
| průraz s objemem | long | 336 | 80% | 66% | 95% | 85% | 42,0% | +0,36 | +0,14 |
| průraz s objemem | short | 336 | 27% | 71% | 43% | 51% | 3,9% | -0,14 | +0,12 |

## 2. Podle timeframu (všechny rodiny dohromady)

| TF | Směr | OOS > 0 | HOLDOUT > 0 | OOS nad náhodou | HOLDOUT nad náhodou | Medián OOS R | Medián obchodů/měs. |
|---|---|---|---|---|---|---|---|
| 15m | long | 22% | 21% | 81% | 65% | -0,08 | 144 |
| 15m | short | 32% | 11% | 89% | 47% | -0,03 | 206 |
| 1h | long | 61% | 55% | 76% | 56% | +0,05 | 40 |
| 1h | short | 54% | 76% | 71% | 41% | +0,01 | 44 |
| 2h | long | 69% | 59% | 72% | 62% | +0,10 | 20 |
| 2h | short | 41% | 85% | 61% | 35% | -0,02 | 22 |
| 4h | long | 75% | 61% | 70% | 65% | +0,17 | 10 |
| 4h | short | 32% | 86% | 66% | 33% | -0,07 | 11 |
| 6h | long | 77% | 58% | 61% | 70% | +0,44 | 7 |
| 6h | short | 28% | 91% | 71% | 58% | -0,10 | 8 |
| 12h | long | 76% | 56% | 64% | 80% | +0,48 | 3 |
| 12h | short | 22% | 93% | 65% | 62% | -0,18 | 4 |
| 1d | long | 65% | 34% | 57% | 66% | +0,30 | 2 |
| 1d | short | 12% | 92% | 51% | 65% | -0,28 | 2 |

## 3. Kolik dělají poplatky

Podíl všech kombinací s kladným Ø R v OOS a v HOLDOUT podle výše poplatků:

| Poplatky na stranu | OOS > 0 long | OOS > 0 short | HOLDOUT > 0 long | HOLDOUT > 0 short | Projde pravidlem (ze všech) |
|---|---|---|---|---|---|
| 0 % (maker, optimisticky) | 76% | 47% | 63% | 93% | 1051 z 33875 |
| 0,05 % (MEXC futures taker) | 64% | 31% | 49% | 76% | 229 z 33875 |
| 0,08 % (MEXC spot taker) | 60% | 23% | 44% | 70% | 148 z 33875 |
| 0,15 % (dřívější testy) | 54% | 14% | 36% | 59% | 67 z 33875 |

## 4. Výběr podle předem stanoveného pravidla (50 nejlepších podle IS t-statistiky na směr)

| Směr | Kombinace | IS n / Ø R | OOS n / Ø R | OOS t | Náhoda OOS p95 | HOLDOUT n / Ø R | Náhoda HOLD p95 | Max. propad R | Obch./měs. | Prošlo |
|---|---|---|---|---|---|---|---|---|---|---|
| long | 2h MACD 19/39/9/signal · d50 · opp | 2019 / +0,31 | 635 / +0,07 | +1,1 | +0,08 | 460 / +0,12 | +0,12 | 64 | 35 | ❌ |
| long | 1h protnutí 2 průměrů sma/30/200/confirm · none · opp | 1178 / +1,67 | 420 / +0,61 | +1,9 | +0,85 | 417 / -0,02 | +0,32 | 245 | 22 | ❌ |
| long | 12h MACD 5/35/5/signal · none · opp | 1591 / +0,32 | 573 / +0,16 | +2,4 | +0,22 | 567 / -0,00 | +0,09 | 73 | 30 | ❌ |
| long | 1h protnutí 2 průměrů sma/40/200/confirm · none · opp | 1071 / +1,82 | 379 / +0,83 | +2,1 | +1,14 | 367 / -0,03 | +0,49 | 246 | 20 | ❌ |
| long | 6h MACD 12/26/9/signal · none · opp | 1904 / +0,35 | 660 / +0,24 | +2,9 | +0,32 | 707 / -0,02 | +0,06 | 123 | 36 | ❌ |
| long | 1h protnutí 2 průměrů sma/10/30/cross · d50 · opp | 2795 / +0,39 | 867 / +0,06 | +0,8 | +0,06 | 618 / +0,10 | +0,34 | 107 | 48 | ❌ |
| long | 6h MACD 19/39/9/signal · none · opp | 1450 / +0,54 | 506 / +0,26 | +2,5 | +0,44 | 533 / +0,02 | +0,04 | 107 | 28 | ❌ |
| long | 4h MACD 5/35/5/signal · d50 · opp | 2312 / +0,18 | 748 / +0,04 | +1,0 | +0,01 | 508 / +0,08 | +0,13 | 43 | 40 | ❌ |
| long | 12h MACD 5/35/5/signal · none · opp_stop | 1591 / +0,41 | 573 / +0,19 | +2,3 | +0,19 | 567 / +0,01 | +0,07 | 93 | 30 | ❌ |
| long | 1h protnutí 2 průměrů sma/10/200/confirm · none · opp | 1773 / +1,05 | 609 / +0,47 | +2,1 | +0,96 | 629 / +0,14 | +0,17 | 253 | 34 | ❌ |
| long | 1h protnutí 2 průměrů sma/30/200/confirm · d50 · opp | 740 / +2,10 | 254 / +0,60 | +1,2 | +1,43 | 178 / +0,87 | +1,65 | 117 | 13 | ❌ |
| long | 1h protnutí 2 průměrů ema/50/200/confirm · none · opp | 1029 / +1,86 | 357 / +0,69 | +2,0 | +0,91 | 358 / -0,06 | +0,23 | 295 | 19 | ❌ |
| long | 1h protnutí 2 průměrů ema/50/60/confirm · none · opp | 1682 / +1,28 | 596 / +0,59 | +2,4 | +0,90 | 643 / -0,02 | +0,14 | 288 | 33 | ❌ |
| long | 2h protnutí 2 průměrů sma/20/200/confirm · none · opp | 633 / +2,38 | 229 / +1,69 | +2,2 | +2,43 | 216 / -0,24 | -0,59 | 192 | 12 | ❌ |
| long | 1h protnutí 2 průměrů sma/20/200/confirm · none · opp | 1381 / +1,36 | 479 / +0,52 | +1,8 | +1,07 | 484 / -0,04 | +0,40 | 289 | 26 | ❌ |
| long | 1h protnutí 2 průměrů ema/40/100/confirm · none · opp | 1515 / +1,24 | 528 / +0,54 | +2,0 | +1,13 | 562 / +0,02 | +0,20 | 291 | 29 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/200/confirm · none · opp | 1075 / +1,58 | 361 / +1,05 | +2,5 | +1,50 | 378 / +0,09 | -0,09 | 180 | 20 | ❌ |
| long | 1h protnutí 2 průměrů ema/40/200/confirm · none · opp | 1125 / +1,64 | 400 / +0,65 | +2,1 | +0,99 | 393 / +0,01 | +0,54 | 283 | 21 | ❌ |
| long | 1h protnutí 2 průměrů sma/40/200/confirm · d50 · opp | 681 / +2,26 | 228 / +0,75 | +1,3 | +1,07 | 157 / +1,40 | +1,77 | 105 | 12 | ❌ |
| long | 4h protnutí 2 průměrů sma/10/100/confirm · none · opp | 558 / +1,95 | 209 / +1,51 | +2,2 | +2,33 | 208 / -0,13 | -0,36 | 123 | 11 | ❌ |
| long | 4h protnutí 2 průměrů sma/10/100/cross · none · opp | 596 / +1,83 | 216 / +1,48 | +2,2 | +2,18 | 218 / -0,11 | -0,51 | 121 | 11 | ❌ |
| long | 1h protnutí 2 průměrů ema/30/100/confirm · none · opp | 1709 / +1,08 | 594 / +0,48 | +2,1 | +0,92 | 645 / +0,04 | +0,38 | 270 | 33 | ❌ |
| long | 2h protnutí 2 průměrů ema/10/30/confirm · none · opp | 2543 / +0,51 | 916 / +0,30 | +2,5 | +0,38 | 948 / +0,05 | -0,00 | 191 | 49 | ❌ |
| long | 2h protnutí 2 průměrů ema/10/30/cross · none · opp | 2538 / +0,51 | 916 / +0,30 | +2,5 | +0,35 | 948 / +0,05 | -0,01 | 191 | 49 | ❌ |
| long | 4h protnutí 2 průměrů sma/5/30/cross · none · opp | 1771 / +0,57 | 639 / +0,26 | +2,4 | +0,47 | 664 / -0,02 | -0,01 | 137 | 34 | ❌ |
| long | 2h protnutí 2 průměrů ema/40/150/confirm · none · opp | 589 / +2,55 | 225 / +1,68 | +2,0 | +2,05 | 202 / +0,06 | -0,47 | 142 | 11 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/60/cross · none · opp | 2311 / +0,64 | 813 / +0,33 | +2,5 | +0,57 | 841 / +0,02 | +0,01 | 210 | 44 | ❌ |
| long | 1h protnutí 2 průměrů sma/10/150/confirm · none · opp | 2011 / +1,01 | 696 / +0,43 | +2,2 | +0,75 | 757 / +0,01 | -0,00 | 302 | 39 | ❌ |
| long | 1h protnutí 2 průměrů sma/20/150/confirm · none · opp | 1581 / +1,23 | 530 / +0,61 | +2,2 | +0,89 | 585 / -0,00 | -0,01 | 288 | 30 | ❌ |
| long | 2h protnutí 2 průměrů sma/10/200/confirm · none · opp | 851 / +1,89 | 292 / +1,27 | +2,4 | +1,77 | 293 / -0,04 | -0,18 | 194 | 16 | ❌ |
| long | 4h MACD 19/39/9/signal · none · opp | 2222 / +0,35 | 767 / +0,24 | +3,1 | +0,26 | 823 / -0,04 | +0,06 | 152 | 42 | ❌ |
| long | 1h protnutí 2 průměrů sma/10/30/confirm · d50 · opp | 2938 / +0,36 | 963 / +0,08 | +1,1 | +0,01 | 684 / +0,16 | +0,33 | 124 | 51 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/200/pullback · none · opp | 832 / +1,73 | 277 / +1,34 | +2,1 | +1,85 | 267 / +0,14 | -0,11 | 139 | 15 | ❌ |
| long | 2h MACD 12/26/9/zero · none · opp | 2512 / +0,50 | 916 / +0,28 | +2,4 | +0,35 | 925 / +0,06 | -0,01 | 187 | 49 | ❌ |
| long | 4h protnutí 2 průměrů sma/10/60/confirm · none · opp | 837 / +1,26 | 298 / +0,77 | +2,0 | +1,24 | 317 / -0,06 | -0,00 | 110 | 16 | ❌ |
| long | 1h protnutí 2 průměrů ema/40/150/confirm · none · opp | 1297 / +1,37 | 464 / +0,55 | +1,8 | +1,00 | 452 / -0,05 | +0,21 | 279 | 25 | ❌ |
| long | 1h protnutí 2 průměrů sma/50/200/confirm · none · opp | 1028 / +1,82 | 346 / +0,71 | +1,8 | +1,29 | 343 / +0,09 | +0,24 | 236 | 19 | ❌ |
| long | 4h protnutí 2 průměrů sma/5/30/confirm · none · opp | 1686 / +0,59 | 600 / +0,28 | +2,5 | +0,39 | 627 / -0,02 | +0,00 | 134 | 32 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/60/confirm · none · opp | 2201 / +0,67 | 775 / +0,33 | +2,4 | +0,63 | 795 / +0,02 | -0,01 | 202 | 42 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/50/cross · none · opp | 2572 / +0,56 | 905 / +0,26 | +2,5 | +0,38 | 925 / +0,03 | +0,05 | 213 | 49 | ❌ |
| long | 2h protnutí 2 průměrů sma/10/60/cross · none · opp | 1777 / +0,82 | 631 / +0,40 | +2,3 | +0,64 | 663 / -0,03 | -0,00 | 210 | 34 | ❌ |
| long | 2h protnutí 2 průměrů sma/10/60/confirm · none · opp | 1699 / +0,85 | 592 / +0,44 | +2,4 | +0,75 | 625 / -0,01 | +0,08 | 201 | 33 | ❌ |
| long | 4h protnutí 2 průměrů ema/20/30/cross · none · opp | 925 / +1,15 | 338 / +0,69 | +2,0 | +1,30 | 340 / -0,07 | -0,15 | 139 | 18 | ❌ |
| long | 1h protnutí 2 průměrů ema/50/60/cross · none · opp | 1621 / +1,27 | 582 / +0,56 | +2,2 | +0,82 | 636 / -0,01 | +0,03 | 288 | 32 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/50/confirm · none · opp | 2445 / +0,59 | 859 / +0,27 | +2,5 | +0,37 | 885 / +0,03 | -0,03 | 210 | 47 | ❌ |
| long | 12h MACD 19/39/9/signal · none · opp | 698 / +0,78 | 240 / +0,65 | +2,9 | +0,57 | 234 / +0,03 | -0,11 | 49 | 13 | ✅ |
| long | 4h protnutí 2 průměrů ema/10/60/confirm · none · opp | 846 / +1,33 | 313 / +0,70 | +2,0 | +1,39 | 313 / +0,02 | -0,31 | 126 | 16 | ❌ |
| long | 4h momentum ROC 20 · none · opp | 3915 / +0,23 | 1370 / +0,08 | +1,7 | +0,17 | 1316 / -0,03 | +0,04 | 171 | 73 | ❌ |
| long | 4h protnutí 2 průměrů ema/10/60/cross · none · opp | 844 / +1,34 | 313 / +0,70 | +2,0 | +1,37 | 313 / +0,02 | -0,36 | 126 | 16 | ❌ |
| long | 2h protnutí 2 průměrů ema/20/50/cross · none · opp | 1420 / +1,05 | 512 / +0,52 | +1,8 | +0,94 | 549 / +0,03 | +0,03 | 204 | 28 | ❌ |
| short | 4h průraz s objemem 20/2.5 · none · target | 549 / +0,24 | 261 / +0,19 | +2,6 | +0,01 | 263 / +0,12 | +0,13 | 49 | 12 | ❌ |
| short | 6h MACD 19/39/9/signal · d50 · opp_stop | 585 / +0,30 | 224 / +0,12 | +1,2 | +0,06 | 326 / +0,16 | +0,29 | 45 | 13 | ❌ |
| short | 4h průraz s objemem 55/2.5 · d50 · target | 270 / +0,28 | 137 / +0,00 | +0,0 | +0,03 | 171 / +0,13 | +0,27 | 23 | 6 | ❌ |
| short | 6h MACD 12/26/9/signal · d50 · opp_stop | 755 / +0,23 | 310 / +0,03 | +0,3 | +0,05 | 430 / +0,03 | +0,23 | 70 | 17 | ❌ |
| short | 4h průraz s objemem 20/1.5 · d200 · target | 526 / +0,19 | 188 / -0,01 | -0,1 | +0,04 | 338 / +0,03 | +0,16 | 44 | 12 | ❌ |
| short | 4h průraz s objemem 55/2.5 · none · target | 363 / +0,23 | 179 / +0,08 | +0,9 | +0,06 | 204 / +0,11 | +0,29 | 36 | 8 | ❌ |
| short | 4h průraz s objemem 20/2.5 · d200 · target | 283 / +0,26 | 115 / +0,07 | +0,6 | +0,10 | 200 / +0,06 | +0,23 | 38 | 7 | ❌ |
| short | 1h protnutí 2 průměrů sma/50/60/pullback · d50 · trail | 1481 / +0,18 | 597 / -0,11 | -1,7 | +0,13 | 666 / +0,06 | +0,10 | 121 | 31 | ❌ |
| short | 4h průraz s objemem 20/2.5 · d50 · target | 324 / +0,23 | 169 / +0,02 | +0,2 | +0,04 | 198 / +0,10 | +0,21 | 32 | 8 | ❌ |
| short | 4h průraz s objemem 55/2.5 · d200 · target | 219 / +0,28 | 91 / +0,02 | +0,1 | +0,04 | 167 / +0,09 | +0,22 | 26 | 5 | ❌ |
| short | 2h Bollinger průraz 50/2.5 · d50 · target | 725 / +0,15 | 291 / +0,11 | +1,5 | +0,04 | 364 / +0,06 | +0,15 | 44 | 15 | ❌ |
| short | 4h MACD 19/39/9/signal · d50 · opp_stop | 916 / +0,20 | 362 / +0,07 | +0,9 | +0,04 | 518 / -0,02 | +0,19 | 82 | 20 | ❌ |
| short | 6h MACD 19/39/9/signal · d50 · opp | 585 / +0,20 | 224 / +0,07 | +0,8 | +0,10 | 326 / +0,08 | +0,30 | 45 | 13 | ❌ |
| short | 1h protnutí 2 průměrů sma/50/100/confirm · d50 · trail | 2117 / +0,13 | 869 / -0,02 | -0,3 | +0,12 | 1014 / +0,01 | +0,11 | 110 | 45 | ❌ |
| short | 6h MACD 19/39/9/signal · d200 · opp_stop | 620 / +0,24 | 178 / +0,04 | +0,4 | +0,04 | 381 / +0,13 | +0,21 | 57 | 13 | ❌ |
| short | 1h protnutí 2 průměrů sma/40/50/pullback · d50 · trail | 1678 / +0,15 | 626 / -0,07 | -1,0 | +0,06 | 732 / +0,15 | +0,11 | 112 | 34 | ❌ |
| short | 6h protnutí 2 průměrů ema/50/100/cross · none · target | 178 / +0,27 | 74 / -0,16 | -1,2 | +0,24 | 57 / +0,28 | +0,22 | 26 | 3 | ❌ |
| short | 1h Bollinger průraz 50/2.0 · d50 · trail | 1557 / +0,16 | 656 / +0,07 | +0,9 | +0,11 | 809 / +0,09 | +0,16 | 102 | 34 | ❌ |
| short | 2h protnutí 2 průměrů ema/30/200/cross · none · target | 482 / +0,17 | 202 / +0,21 | +2,5 | +0,09 | 175 / +0,04 | +0,17 | 30 | 10 | ❌ |
| short | 1h protnutí 2 průměrů ema/20/100/cross · d50 · opp_stop | 785 / +0,46 | 327 / +0,15 | +0,9 | -0,09 | 445 / +0,14 | +0,29 | 116 | 17 | ❌ |
| short | 12h protnutí 2 průměrů ema/5/150/cross · none · trail | 162 / +0,37 | 86 / -0,24 | -2,2 | -0,08 | 53 / +1,28 | +0,71 | 33 | 3 | ❌ |
| short | 4h Bollinger průraz 50/2.5 · d200 · target | 302 / +0,21 | 98 / +0,16 | +1,3 | +0,07 | 185 / +0,18 | +0,21 | 23 | 7 | ❌ |
| short | 1h protnutí 2 průměrů sma/30/50/pullback · d50 · trail | 1797 / +0,14 | 706 / +0,04 | +0,6 | +0,09 | 859 / +0,13 | +0,14 | 77 | 37 | ❌ |
| short | 1h Bollinger průraz 50/2.0 · d200 · trail | 1419 / +0,15 | 469 / +0,07 | +0,9 | +0,12 | 865 / +0,06 | +0,13 | 101 | 31 | ❌ |
| short | 1h protnutí 2 průměrů sma/50/60/confirm · d50 · trail | 2279 / +0,12 | 902 / -0,01 | -0,2 | +0,09 | 1042 / +0,10 | +0,12 | 85 | 47 | ❌ |
| short | 2h protnutí 2 průměrů sma/20/30/pullback · d50 · trail | 1045 / +0,17 | 373 / -0,02 | -0,2 | +0,09 | 450 / +0,12 | +0,22 | 58 | 21 | ❌ |
| short | 1h protnutí 2 průměrů ema/50/60/confirm · d50 · trail | 2341 / +0,12 | 963 / +0,02 | +0,3 | +0,06 | 1207 / +0,07 | +0,11 | 108 | 50 | ❌ |
| short | 6h MACD 12/26/9/signal · d200 · opp_stop | 790 / +0,17 | 244 / +0,04 | +0,5 | -0,02 | 496 / +0,05 | +0,20 | 69 | 17 | ❌ |
| short | 1h cena × průměr ema/50 · d50 · trail | 2984 / +0,10 | 1190 / +0,04 | +0,7 | +0,03 | 1532 / +0,09 | +0,10 | 114 | 64 | ❌ |
| short | 2h protnutí 2 průměrů ema/40/150/cross · none · target | 496 / +0,15 | 203 / +0,09 | +1,1 | +0,16 | 190 / -0,03 | +0,14 | 38 | 10 | ❌ |
| short | 6h protnutí 2 průměrů ema/20/200/cross · none · target | 178 / +0,25 | 91 / -0,06 | -0,5 | +0,40 | 64 / +0,04 | +0,17 | 25 | 4 | ❌ |
| short | 2h protnutí 2 průměrů sma/5/60/pullback · d50 · trail | 1551 / +0,13 | 637 / -0,01 | -0,1 | +0,10 | 795 / +0,02 | +0,17 | 124 | 33 | ❌ |
| short | 6h MACD 12/26/9/signal · d50 · opp | 755 / +0,14 | 310 / +0,00 | +0,0 | +0,01 | 430 / +0,01 | +0,20 | 67 | 17 | ❌ |
| short | 12h MACD 5/35/5/signal · d50 · opp_stop | 622 / +0,13 | 256 / -0,03 | -0,5 | -0,03 | 342 / +0,10 | +0,18 | 33 | 14 | ❌ |
| short | 2h protnutí 2 průměrů sma/40/50/cross · d50 · opp_stop | 995 / +0,24 | 407 / -0,01 | -0,1 | +0,07 | 487 / +0,21 | +0,16 | 87 | 21 | ❌ |
| short | 2h protnutí 2 průměrů sma/10/60/pullback · d50 · opp | 786 / +0,25 | 312 / -0,10 | -1,0 | -0,02 | 369 / +0,11 | +0,41 | 100 | 16 | ❌ |
| short | 1h protnutí 2 průměrů sma/50/100/pullback · d50 · trail | 1638 / +0,14 | 673 / -0,10 | -1,6 | +0,08 | 736 / +0,00 | +0,11 | 148 | 34 | ❌ |
| short | 6h Supertrend 20/3.0 · d200 · opp | 198 / +0,42 | 70 / +0,21 | +1,3 | -0,27 | 120 / +0,25 | +0,70 | 48 | 4 | ❌ |
| short | 4h průraz s objemem 20/1.5 · none · target | 1021 / +0,10 | 423 / +0,09 | +1,6 | +0,09 | 435 / +0,04 | +0,16 | 61 | 21 | ❌ |
| short | 1h protnutí 2 průměrů ema/50/60/confirm · d50 · opp | 915 / +0,35 | 385 / -0,13 | -0,9 | +0,03 | 477 / +0,14 | +0,62 | 169 | 20 | ❌ |
| short | 1h protnutí 2 průměrů ema/30/150/cross · d50 · opp_stop | 551 / +0,52 | 233 / +0,14 | +0,7 | +0,03 | 293 / +0,07 | +0,59 | 116 | 12 | ❌ |
| short | 12h MACD 5/35/5/signal · d200 · opp_stop | 652 / +0,13 | 198 / +0,05 | +0,7 | -0,04 | 405 / +0,08 | +0,19 | 39 | 14 | ❌ |
| short | 1h protnutí 2 průměrů ema/30/60/pullback · d50 · trail | 2032 / +0,12 | 849 / -0,02 | -0,3 | +0,17 | 984 / +0,05 | +0,12 | 106 | 43 | ❌ |
| short | 6h protnutí 2 průměrů ema/30/150/cross · none · target | 178 / +0,24 | 84 / +0,03 | +0,2 | +0,08 | 58 / +0,25 | +0,27 | 20 | 4 | ❌ |
| short | 1h protnutí 2 průměrů ema/30/50/confirm · d50 · opp_stop | 1745 / +0,23 | 722 / -0,02 | -0,2 | -0,02 | 850 / +0,30 | +0,25 | 177 | 37 | ❌ |
| short | 1h protnutí 2 průměrů sma/30/100/pullback · d50 · trail | 2023 / +0,12 | 816 / -0,03 | -0,4 | +0,13 | 1005 / -0,03 | +0,14 | 173 | 43 | ❌ |
| short | 6h protnutí 2 průměrů ema/30/100/cross · d50 · target | 155 / +0,26 | 65 / +0,11 | +0,8 | +0,06 | 60 / -0,14 | +0,31 | 21 | 3 | ❌ |
| short | 1h protnutí 2 průměrů sma/50/100/pullback · none · trail | 2778 / +0,10 | 1029 / -0,04 | -0,7 | +0,08 | 1010 / +0,05 | +0,04 | 152 | 54 | ❌ |
| short | 1h protnutí 2 průměrů ema/30/200/cross · d50 · opp_stop | 459 / +0,61 | 211 / +0,25 | +1,1 | +0,07 | 271 / -0,26 | +0,54 | 129 | 10 | ❌ |
| short | 2h protnutí 2 průměrů sma/40/50/confirm · d50 · trail | 1240 / +0,14 | 500 / +0,03 | +0,4 | +0,12 | 639 / +0,03 | +0,22 | 90 | 27 | ❌ |

## 5. Všechny kombinace, které splní kritéria (bez pořadí v IS) – kandidáti, ne důkaz

Splní je **229** z 33875 způsobilých kombinací. Čistou náhodou by to bylo řádově 25 (OOS i HOLDOUT nad p95 ≈ 0,25 %, k tomu t ≥ 2 a kladné IS). Kombinace v rámci rodiny jsou si podobné, takže skutečně nezávislých nálezů je méně.

| Směr | Kombinace | IS Ø R | OOS n / Ø R / t | HOLDOUT n / Ø R | Max. propad R | Obch./měs. | Ø % na obchod (OOS) |
|---|---|---|---|---|---|---|---|
| short | 6h Supertrend 10/3.0 · none · target | +0,03 | 201 / +0,36 / +4,1 | 174 / +0,25 | 53 | 10 | +1,85 |
| short | 6h Supertrend 10/3.0 · d200 · target | +0,14 | 71 / +0,58 / +4,1 | 113 / +0,24 | 19 | 4 | +3,68 |
| short | 6h Supertrend 10/3.0 · d50 · target | +0,09 | 80 / +0,52 / +3,9 | 94 / +0,25 | 24 | 4 | +3,45 |
| short | 2h Keltner průraz 2.5 · none · target | +0,03 | 430 / +0,20 / +3,5 | 456 / +0,17 | 55 | 22 | +0,44 |
| long | 1h Bollinger průraz 50/2.5 · none · opp_stop | +0,40 | 733 / +0,57 / +3,2 | 752 / +0,27 | 135 | 43 | +0,78 |
| long | 1h Bollinger průraz 50/2.5 · none · opp | +0,43 | 645 / +0,49 / +3,1 | 655 / +0,17 | 141 | 37 | +0,91 |
| long | 1h protnutí 2 průměrů ema/20/30/cross · none · opp | +0,38 | 1281 / +0,31 / +3,0 | 1361 / +0,01 | 277 | 72 | +0,56 |
| long | 2h RSI momentum 55 · none · opp_stop | +0,24 | 1524 / +0,19 / +3,0 | 1562 / +0,03 | 226 | 86 | +0,37 |
| long | 2h RSI momentum 60 · none · opp_stop | +0,36 | 984 / +0,28 / +3,0 | 999 / +0,10 | 169 | 55 | +0,56 |
| short | 2h protnutí 2 průměrů sma/20/50/cross · none · target | +0,02 | 561 / +0,15 / +2,9 | 579 / +0,10 | 49 | 31 | +0,36 |
| long | 12h MACD 19/39/9/signal · none · opp | +0,78 | 240 / +0,65 / +2,9 | 234 / +0,03 | 49 | 13 | +4,18 |
| long | 2h protnutí 2 průměrů ema/5/50/cross · none · trail | +0,18 | 797 / +0,22 / +2,9 | 845 / +0,06 | 111 | 43 | +0,50 |
| short | 1h protnutí 2 průměrů sma/50/100/cross · none · trail | +0,02 | 575 / +0,23 / +2,9 | 591 / +0,10 | 103 | 31 | +0,37 |
| long | 1h protnutí 2 průměrů sma/5/60/pullback · d50 · opp | +0,49 | 608 / +0,38 / +2,9 | 439 / +0,30 | 117 | 33 | +0,93 |
| long | 1h Bollinger průraz 50/2.0 · none · opp_stop | +0,36 | 1067 / +0,38 / +2,9 | 1095 / +0,11 | 201 | 60 | +0,48 |
| long | 1h průraz s objemem 55/1.5 · none · opp | +0,78 | 553 / +0,57 / +2,7 | 525 / +0,30 | 195 | 29 | +0,95 |
| long | 1h průraz s objemem 55/2.5 · none · opp | +1,06 | 434 / +0,65 / +2,7 | 422 / +0,34 | 131 | 22 | +1,18 |
| long | 2h MACD 19/39/9/signal · none · opp | +0,15 | 1528 / +0,12 / +2,7 | 1548 / +0,02 | 174 | 84 | +0,42 |
| long | 2h protnutí 2 průměrů ema/5/30/cross · none · opp | +0,33 | 1267 / +0,20 / +2,7 | 1298 / +0,02 | 207 | 69 | +0,49 |
| short | 1h protnutí 2 průměrů sma/20/30/pullback · d50 · trail | +0,07 | 725 / +0,19 / +2,6 | 926 / +0,12 | 92 | 40 | +0,14 |
| long | 1h protnutí 2 průměrů ema/10/100/cross · none · opp_stop | +0,57 | 957 / +0,37 / +2,6 | 1034 / +0,14 | 249 | 52 | +0,48 |
| long | 1h protnutí 2 průměrů sma/10/60/cross · none · opp | +0,39 | 1255 / +0,28 / +2,6 | 1294 / +0,07 | 258 | 70 | +0,53 |
| long | 2h Bollinger průraz 50/2.0 · none · opp | +0,77 | 448 / +0,46 / +2,6 | 420 / +0,28 | 120 | 24 | +1,21 |
| short | 1h protnutí 2 průměrů ema/5/50/cross · none · trail | +0,04 | 1589 / +0,12 / +2,6 | 1676 / +0,05 | 153 | 88 | +0,09 |
| long | 2h protnutí 2 průměrů sma/5/150/cross · none · trail | +0,20 | 434 / +0,28 / +2,6 | 435 / +0,22 | 60 | 23 | +0,69 |
| long | 12h MACD 19/39/9/signal · none · opp_stop | +0,89 | 240 / +0,76 / +2,6 | 234 / +0,09 | 44 | 13 | +3,72 |
| long | 6h protnutí 2 průměrů ema/50/60/cross · none · target | +0,05 | 88 / +0,34 / +2,6 | 84 / +0,40 | 29 | 5 | +1,80 |
| long | 1h Donchian průraz 55 · none · opp | +0,75 | 607 / +0,51 / +2,6 | 595 / +0,19 | 205 | 33 | +0,81 |
| long | 1h protnutí 2 průměrů ema/10/60/confirm · none · opp | +0,51 | 1267 / +0,27 / +2,6 | 1305 / +0,01 | 303 | 69 | +0,49 |
| long | 6h Bollinger průraz 50/2.5 · none · target | +0,20 | 170 / +0,25 / +2,6 | 138 / +0,07 | 35 | 10 | +1,41 |
| long | 4h cena × průměr sma/20 · none · opp_stop | +0,21 | 1518 / +0,13 / +2,5 | 1544 / +0,01 | 177 | 84 | +0,36 |
| long | 6h RSI momentum 60 · none · opp | +0,76 | 310 / +0,52 / +2,5 | 297 / +0,16 | 77 | 17 | +2,28 |
| long | 6h Bollinger průraz 20/2.0 · none · opp | +0,61 | 322 / +0,42 / +2,5 | 284 / +0,24 | 60 | 17 | +1,69 |
| long | 2h Supertrend 20/3.0 · none · opp | +0,62 | 618 / +0,36 / +2,5 | 645 / +0,07 | 134 | 33 | +0,92 |
| short | 6h protnutí 2 průměrů ema/40/100/pullback · none · target | +0,04 | 192 / +0,22 / +2,5 | 215 / +0,15 | 38 | 10 | +1,38 |
| short | 1h protnutí 2 průměrů sma/40/50/cross · none · trail | +0,02 | 1251 / +0,13 / +2,5 | 1276 / +0,09 | 119 | 70 | +0,09 |
| long | 6h RSI momentum 60 · none · opp_stop | +0,87 | 325 / +0,64 / +2,5 | 316 / +0,24 | 93 | 18 | +2,13 |
| long | 4h Bollinger průraz 20/2.0 · none · opp | +0,45 | 487 / +0,25 / +2,5 | 463 / +0,06 | 84 | 26 | +0,90 |
| short | 4h protnutí 2 průměrů ema/30/50/cross · none · target | +0,03 | 200 / +0,21 / +2,5 | 188 / +0,18 | 33 | 10 | +1,04 |
| long | 2h protnutí 2 průměrů sma/20/30/confirm · none · trail | +0,17 | 1017 / +0,16 / +2,5 | 1000 / +0,04 | 130 | 55 | +0,44 |

Podle rodiny a timeframu: protnutí 2 průměrů 2h long: 23; protnutí 2 průměrů 1h long: 23; protnutí 2 průměrů 4h long: 17; protnutí 2 průměrů 6h long: 15; Bollinger průraz 2h long: 12; Bollinger průraz 6h long: 11; Bollinger průraz 4h long: 9; Keltner průraz 6h long: 8; protnutí 2 průměrů 12h long: 8; protnutí 2 průměrů 1h short: 8; Bollinger průraz 12h long: 7; Bollinger průraz 1h long: 7; průraz s objemem 1h long: 6; MACD 2h long: 5; Donchian průraz 1h long: 5.

## Závěr

✅ **Předem stanovené pravidlo splnilo 1 kombinací:** long 12h MACD 19/39/9/signal · none · opp. Další krok je papírové ověření vedle skeneru, ne ostré zapnutí.

## Ověření a interpretace (doplněno 27. 10. 2026, výběr se tím nemění)

**Nezávislý přepočet** kandidáta long 12H MACD 19/39/9 (samostatný kód `research/experiments/atlas_verify.py`,
výstup `reports/atlas_verify.txt`) dal stejná čísla: IS +0,78 R (n 698), OOS +0,65 R (n 240), HOLDOUT +0,19 R (n 201).
Vstup o svíčku později: +0,78 / +0,59 / +0,19 R → žádný pohled do budoucnosti. Kladný na všech 8 mincích
(Ø +0,45 až +0,82 R). Po letech: 2022 −14 R, 2025 +5 R, ostatní roky výrazně v plusu – vydělává v trendu, v medvědím
a bočním trhu stojí. Úspěšnost 35–40 %, zisk dělají velké obchody (medián držení 8 dní).
Účet při riziku 0,5 % na obchod, 8 mincí souběžně: celé období ~+58 % ročně, max. propad 22 %; HOLDOUT ~+16 % ročně,
propad 15 %. Při riziku 0,25 %: ~+26 % ročně, propad 12 %. Jen historie, poplatky 0,05 %/stranu, funding nezapočten.

**Rodiny:** průrazové longy (Bollinger, Keltner, Donchian, průraz s objemem) porážejí vlastní náhodu v OOS i HOLDOUT
u 32–51 % kombinací (náhodou ~0,25 %) – to je nejsilnější a nejširší zjištění atlasu: **kupovat sílu funguje na 1H–12H
i po poplatcích MEXC.** Návratové strategie (Bollinger návrat, RSI návrat, Stochastic, sweep & reclaim) jsou u longu
pod náhodou. Shorty: slabé, výjimkou jsou rychlé cíle u Supertrendu a Keltneru na 2H–6H (kandidáti, ne důkaz).
15M: po poplatcích převážně ztrátové (OOS > 0 jen 22 % longů). Nižší poplatky MEXC proti dřívějším 0,15 % zvyšují
počet kandidátů z 65 na 215.

Celá tabulka: `reports/atlas/<timeframe>.csv.gz` (všechny scénáře poplatků i náhodná srovnání).

Nejde o finanční poradenství.