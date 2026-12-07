# Atlas strategií – 15 rodin, 7 timeframů, poplatky MEXC (27. 10. 2026)

Otázka: je mezi běžnými pravidlovými strategiemi na kterémkoli timeframu něco, co po poplatcích MEXC vydělává spolehlivěji než náhoda? Metoda stanovená předem je v hlavičce `research/experiments/strategy_atlas.py`.

- **42 048 kombinací** (15 rodin, 248 variant × 7 timeframů × 3 filtry × 4 výstupy × long/short), 8 mincí.
- 12h: 5952 kombinací, 1075 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- 15m: 5952 kombinací, 2996 s, data od BTC 01/2022, ETH 01/2022, SOL 01/2022, XRP 01/2022, ADA 01/2022, LINK 01/2022, AVAX 01/2022, DOGE 01/2022
- 1d: 5952 kombinací, 1048 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- 1h: 5952 kombinací, 1132 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- 2h: 5952 kombinací, 902 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- 4h: 5952 kombinací, 1021 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- 6h: 5952 kombinací, 868 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- sent_1d: 192 kombinací, 720 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- sent_4h: 192 kombinací, 1 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- Poplatky na stranu: **MEXC futures taker 0,02 % + skluz 0,03 % = 0,05 % (rozhoduje)**; MEXC spot taker 0,08 %; maker 0 % (optimistická mez); 0,15 % (dřívější testy). Funding nezapočten. Poplatky MEXC podle [MEXC, 11/2025](https://www.mexc.com/ru-RU/crypto-pulse/article/mexc-trading-fees-complete-guide-39643).
- IS do 12/2023 (15M od 1/2022), OOS 1/2024–6/2025, HOLDOUT 7/2025–dnes. R = výsledek po poplatcích / riziko (vzdálenost stopu; bez stopu 2 ATR).

## 1. Mají rodiny strategií výhodu? (hlavní scénář poplatků)

„Nad náhodou“ = podíl kombinací, jejichž Ø R v daném období je nad mediánem jejich vlastních náhodných vstupů (bez výhody by to bylo ~50 %). „Obě nad p95“ = OOS i HOLDOUT nad 95. percentilem náhody (čistou náhodou ~0,25 %).

| Rodina | Směr | Kombinací | OOS > 0 | HOLDOUT > 0 | OOS nad náhodou | HOLDOUT nad náhodou | Obě nad p95 | Medián OOS R | Medián HOLDOUT R |
|---|---|---|---|---|---|---|---|---|---|
| Bollinger průraz | long | 336 | 81% | 74% | 94% | 91% | 55,4% | +0,25 | +0,15 |
| Bollinger průraz | short | 336 | 32% | 76% | 54% | 74% | 11,0% | -0,06 | +0,11 |
| Bollinger návrat | long | 336 | 21% | 25% | 20% | 31% | 0,3% | -0,11 | -0,09 |
| Bollinger návrat | short | 336 | 33% | 60% | 45% | 30% | 1,8% | -0,05 | +0,04 |
| svíčkové vzory | long | 168 | 50% | 36% | 60% | 48% | 3,6% | -0,00 | -0,04 |
| svíčkové vzory | short | 168 | 23% | 70% | 61% | 56% | 1,8% | -0,06 | +0,08 |
| Donchian průraz | long | 420 | 80% | 61% | 95% | 83% | 35,5% | +0,25 | +0,06 |
| Donchian průraz | short | 420 | 30% | 73% | 49% | 52% | 1,7% | -0,08 | +0,13 |
| strach a chamtivost | long | 192 | 35% | 21% | 26% | 16% | 0,0% | -0,16 | -0,36 |
| strach a chamtivost | short | 192 | 41% | 17% | 47% | 18% | 1,6% | +0,04 | -0,18 |
| Keltner průraz | long | 252 | 80% | 68% | 96% | 91% | 56,7% | +0,19 | +0,12 |
| Keltner průraz | short | 252 | 40% | 67% | 57% | 73% | 10,7% | -0,05 | +0,12 |
| protnutí 2 průměrů | long | 16128 | 66% | 51% | 70% | 69% | 9,9% | +0,16 | +0,01 |
| protnutí 2 průměrů | short | 16128 | 31% | 76% | 70% | 49% | 4,7% | -0,07 | +0,16 |
| MACD | long | 504 | 63% | 47% | 75% | 61% | 9,9% | +0,10 | -0,01 |
| MACD | short | 504 | 45% | 65% | 79% | 33% | 5,2% | -0,01 | +0,04 |
| cena × průměr | long | 840 | 54% | 48% | 55% | 52% | 5,1% | +0,02 | -0,00 |
| cena × průměr | short | 840 | 37% | 71% | 87% | 39% | 6,5% | -0,02 | +0,05 |
| momentum ROC | long | 336 | 56% | 47% | 57% | 56% | 4,5% | +0,02 | -0,01 |
| momentum ROC | short | 336 | 32% | 68% | 81% | 36% | 6,0% | -0,04 | +0,06 |
| RSI momentum | long | 252 | 62% | 57% | 76% | 72% | 13,1% | +0,06 | +0,02 |
| RSI momentum | short | 252 | 37% | 76% | 86% | 54% | 9,5% | -0,02 | +0,07 |
| RSI návrat | long | 336 | 23% | 17% | 24% | 24% | 0,0% | -0,09 | -0,12 |
| RSI návrat | short | 336 | 24% | 55% | 36% | 39% | 5,1% | -0,07 | +0,03 |
| Stochastic | long | 168 | 22% | 13% | 17% | 22% | 0,0% | -0,11 | -0,11 |
| Stochastic | short | 168 | 11% | 65% | 29% | 57% | 3,6% | -0,07 | +0,05 |
| Supertrend | long | 252 | 67% | 48% | 83% | 62% | 4,8% | +0,14 | -0,01 |
| Supertrend | short | 252 | 55% | 77% | 81% | 44% | 2,4% | +0,02 | +0,11 |
| sweep & reclaim | long | 168 | 34% | 10% | 21% | 13% | 0,6% | -0,10 | -0,15 |
| sweep & reclaim | short | 168 | 12% | 63% | 24% | 27% | 0,6% | -0,11 | +0,05 |
| průraz s objemem | long | 336 | 80% | 67% | 96% | 82% | 42,6% | +0,36 | +0,15 |
| průraz s objemem | short | 336 | 27% | 70% | 42% | 58% | 5,4% | -0,14 | +0,13 |

## 2. Podle timeframu (všechny rodiny dohromady)

| TF | Směr | OOS > 0 | HOLDOUT > 0 | OOS nad náhodou | HOLDOUT nad náhodou | Medián OOS R | Medián obchodů/měs. |
|---|---|---|---|---|---|---|---|
| 15m | long | 22% | 22% | 82% | 65% | -0,08 | 145 |
| 15m | short | 32% | 12% | 89% | 49% | -0,03 | 205 |
| 1h | long | 61% | 58% | 76% | 56% | +0,05 | 40 |
| 1h | short | 54% | 69% | 71% | 41% | +0,01 | 44 |
| 2h | long | 69% | 60% | 72% | 61% | +0,10 | 20 |
| 2h | short | 41% | 77% | 60% | 31% | -0,02 | 22 |
| 4h | long | 75% | 63% | 70% | 66% | +0,17 | 10 |
| 4h | short | 32% | 85% | 67% | 35% | -0,07 | 11 |
| 6h | long | 77% | 58% | 61% | 70% | +0,44 | 7 |
| 6h | short | 28% | 90% | 71% | 56% | -0,10 | 8 |
| 12h | long | 76% | 56% | 64% | 81% | +0,48 | 3 |
| 12h | short | 22% | 94% | 66% | 60% | -0,18 | 4 |
| 1d | long | 65% | 34% | 56% | 67% | +0,30 | 2 |
| 1d | short | 12% | 92% | 52% | 64% | -0,28 | 2 |

## 3. Kolik dělají poplatky

Podíl všech kombinací s kladným Ø R v OOS a v HOLDOUT podle výše poplatků:

| Poplatky na stranu | OOS > 0 long | OOS > 0 short | HOLDOUT > 0 long | HOLDOUT > 0 short | Projde pravidlem (ze všech) |
|---|---|---|---|---|---|
| 0 % (maker, optimisticky) | 76% | 47% | 63% | 92% | 1065 z 33875 |
| 0,05 % (MEXC futures taker) | 64% | 31% | 50% | 74% | 218 z 33875 |
| 0,08 % (MEXC spot taker) | 60% | 23% | 45% | 67% | 144 z 33875 |
| 0,15 % (dřívější testy) | 54% | 14% | 36% | 56% | 69 z 33875 |

## 4. Výběr podle předem stanoveného pravidla (50 nejlepších podle IS t-statistiky na směr)

| Směr | Kombinace | IS n / Ø R | OOS n / Ø R | OOS t | Náhoda OOS p95 | HOLDOUT n / Ø R | Náhoda HOLD p95 | Max. propad R | Obch./měs. | Prošlo |
|---|---|---|---|---|---|---|---|---|---|---|
| long | 2h MACD 19/39/9/signal · d50 · opp | 2019 / +0,31 | 635 / +0,07 | +1,1 | +0,03 | 460 / +0,12 | +0,25 | 64 | 35 | ❌ |
| long | 1h protnutí 2 průměrů sma/30/200/confirm · none · opp | 1178 / +1,67 | 420 / +0,61 | +1,9 | +0,78 | 396 / +0,02 | +0,45 | 245 | 22 | ❌ |
| long | 12h MACD 5/35/5/signal · none · opp | 1591 / +0,32 | 573 / +0,16 | +2,4 | +0,27 | 550 / -0,00 | +0,02 | 73 | 30 | ❌ |
| long | 1h protnutí 2 průměrů sma/40/200/confirm · none · opp | 1071 / +1,82 | 379 / +0,83 | +2,1 | +1,38 | 347 / +0,04 | +0,37 | 246 | 20 | ❌ |
| long | 6h MACD 12/26/9/signal · none · opp | 1904 / +0,35 | 660 / +0,24 | +2,9 | +0,32 | 686 / -0,02 | +0,04 | 123 | 36 | ❌ |
| long | 1h protnutí 2 průměrů sma/10/30/cross · d50 · opp | 2795 / +0,39 | 867 / +0,06 | +0,8 | +0,11 | 618 / +0,10 | +0,29 | 107 | 48 | ❌ |
| long | 6h MACD 19/39/9/signal · none · opp | 1450 / +0,54 | 506 / +0,26 | +2,5 | +0,39 | 516 / +0,02 | +0,05 | 107 | 28 | ❌ |
| long | 4h MACD 5/35/5/signal · d50 · opp | 2312 / +0,18 | 748 / +0,04 | +1,0 | +0,03 | 508 / +0,08 | +0,14 | 43 | 40 | ❌ |
| long | 12h MACD 5/35/5/signal · none · opp_stop | 1591 / +0,41 | 573 / +0,19 | +2,3 | +0,18 | 550 / +0,01 | +0,06 | 93 | 30 | ❌ |
| long | 1h protnutí 2 průměrů sma/10/200/confirm · none · opp | 1773 / +1,05 | 609 / +0,47 | +2,1 | +0,72 | 595 / +0,17 | +0,15 | 253 | 33 | ❌ |
| long | 1h protnutí 2 průměrů sma/30/200/confirm · d50 · opp | 740 / +2,10 | 254 / +0,60 | +1,2 | +1,10 | 178 / +0,87 | +1,38 | 117 | 13 | ❌ |
| long | 1h protnutí 2 průměrů ema/50/200/confirm · none · opp | 1029 / +1,86 | 357 / +0,69 | +2,0 | +0,99 | 342 / -0,03 | +0,04 | 295 | 19 | ❌ |
| long | 1h protnutí 2 průměrů ema/50/60/confirm · none · opp | 1682 / +1,28 | 596 / +0,59 | +2,4 | +1,02 | 608 / +0,02 | +0,22 | 288 | 32 | ❌ |
| long | 2h protnutí 2 průměrů sma/20/200/confirm · none · opp | 633 / +2,38 | 229 / +1,69 | +2,2 | +2,15 | 212 / -0,24 | -0,38 | 192 | 12 | ❌ |
| long | 1h protnutí 2 průměrů sma/20/200/confirm · none · opp | 1381 / +1,36 | 479 / +0,52 | +1,8 | +0,85 | 461 / -0,01 | +0,29 | 289 | 26 | ❌ |
| long | 1h protnutí 2 průměrů ema/40/100/confirm · none · opp | 1515 / +1,24 | 528 / +0,54 | +2,0 | +0,95 | 529 / +0,08 | -0,00 | 291 | 29 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/200/confirm · none · opp | 1075 / +1,58 | 361 / +1,05 | +2,5 | +1,42 | 371 / +0,08 | -0,25 | 180 | 20 | ❌ |
| long | 1h protnutí 2 průměrů ema/40/200/confirm · none · opp | 1125 / +1,64 | 400 / +0,65 | +2,1 | +0,84 | 375 / +0,04 | +0,36 | 283 | 21 | ❌ |
| long | 1h protnutí 2 průměrů sma/40/200/confirm · d50 · opp | 681 / +2,26 | 228 / +0,75 | +1,3 | +1,35 | 157 / +1,40 | +1,56 | 105 | 12 | ❌ |
| long | 4h protnutí 2 průměrů sma/10/100/confirm · none · opp | 558 / +1,95 | 209 / +1,51 | +2,2 | +2,35 | 195 / -0,08 | -0,42 | 123 | 11 | ❌ |
| long | 4h protnutí 2 průměrů sma/10/100/cross · none · opp | 596 / +1,83 | 216 / +1,48 | +2,2 | +2,61 | 204 / -0,06 | -0,35 | 121 | 11 | ❌ |
| long | 1h protnutí 2 průměrů ema/30/100/confirm · none · opp | 1709 / +1,08 | 594 / +0,48 | +2,1 | +0,68 | 609 / +0,09 | +0,13 | 270 | 33 | ❌ |
| long | 2h protnutí 2 průměrů ema/10/30/confirm · none · opp | 2543 / +0,51 | 916 / +0,30 | +2,5 | +0,33 | 914 / +0,05 | -0,06 | 191 | 49 | ❌ |
| long | 2h protnutí 2 průměrů ema/10/30/cross · none · opp | 2538 / +0,51 | 916 / +0,30 | +2,5 | +0,39 | 914 / +0,05 | +0,02 | 191 | 49 | ❌ |
| long | 4h protnutí 2 průměrů sma/5/30/cross · none · opp | 1771 / +0,57 | 639 / +0,26 | +2,4 | +0,38 | 628 / +0,00 | +0,01 | 137 | 34 | ❌ |
| long | 2h protnutí 2 průměrů ema/40/150/confirm · none · opp | 589 / +2,55 | 225 / +1,68 | +2,0 | +2,05 | 200 / +0,07 | -0,35 | 142 | 11 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/60/cross · none · opp | 2311 / +0,64 | 813 / +0,33 | +2,5 | +0,47 | 817 / +0,02 | +0,06 | 210 | 44 | ❌ |
| long | 1h protnutí 2 průměrů sma/10/150/confirm · none · opp | 2011 / +1,01 | 696 / +0,43 | +2,2 | +0,71 | 716 / +0,05 | -0,10 | 302 | 38 | ❌ |
| long | 1h protnutí 2 průměrů sma/20/150/confirm · none · opp | 1581 / +1,23 | 530 / +0,61 | +2,2 | +1,02 | 551 / +0,07 | +0,10 | 288 | 30 | ❌ |
| long | 2h protnutí 2 průměrů sma/10/200/confirm · none · opp | 851 / +1,89 | 292 / +1,27 | +2,4 | +1,69 | 289 / -0,04 | -0,30 | 194 | 16 | ❌ |
| long | 4h MACD 19/39/9/signal · none · opp | 2222 / +0,35 | 767 / +0,24 | +3,1 | +0,19 | 785 / -0,02 | +0,04 | 152 | 42 | ❌ |
| long | 1h protnutí 2 průměrů sma/10/30/confirm · d50 · opp | 2938 / +0,36 | 963 / +0,08 | +1,1 | +0,02 | 684 / +0,16 | +0,23 | 124 | 51 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/200/pullback · none · opp | 832 / +1,73 | 277 / +1,34 | +2,1 | +1,25 | 264 / +0,14 | -0,15 | 139 | 15 | ✅ |
| long | 2h MACD 12/26/9/zero · none · opp | 2512 / +0,50 | 916 / +0,28 | +2,4 | +0,31 | 894 / +0,06 | +0,03 | 187 | 49 | ❌ |
| long | 4h protnutí 2 průměrů sma/10/60/confirm · none · opp | 837 / +1,26 | 298 / +0,77 | +2,0 | +1,13 | 303 / -0,01 | -0,00 | 110 | 16 | ❌ |
| long | 1h protnutí 2 průměrů ema/40/150/confirm · none · opp | 1297 / +1,37 | 464 / +0,55 | +1,8 | +1,02 | 428 / -0,01 | +0,23 | 279 | 25 | ❌ |
| long | 1h protnutí 2 průměrů sma/50/200/confirm · none · opp | 1028 / +1,82 | 346 / +0,71 | +1,8 | +0,93 | 326 / +0,17 | +0,74 | 236 | 19 | ❌ |
| long | 4h protnutí 2 průměrů sma/5/30/confirm · none · opp | 1686 / +0,59 | 600 / +0,28 | +2,5 | +0,44 | 594 / +0,01 | +0,04 | 134 | 32 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/60/confirm · none · opp | 2201 / +0,67 | 775 / +0,33 | +2,4 | +0,61 | 772 / +0,02 | -0,11 | 202 | 42 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/50/cross · none · opp | 2572 / +0,56 | 905 / +0,26 | +2,5 | +0,34 | 896 / +0,03 | -0,02 | 213 | 49 | ❌ |
| long | 2h protnutí 2 průměrů sma/10/60/cross · none · opp | 1777 / +0,82 | 631 / +0,40 | +2,3 | +0,63 | 641 / -0,02 | +0,02 | 210 | 34 | ❌ |
| long | 2h protnutí 2 průměrů sma/10/60/confirm · none · opp | 1699 / +0,85 | 592 / +0,44 | +2,4 | +0,71 | 604 / -0,00 | +0,02 | 201 | 32 | ❌ |
| long | 4h protnutí 2 průměrů ema/20/30/cross · none · opp | 925 / +1,15 | 338 / +0,69 | +2,0 | +1,01 | 325 / -0,04 | -0,09 | 139 | 18 | ❌ |
| long | 1h protnutí 2 průměrů ema/50/60/cross · none · opp | 1621 / +1,27 | 582 / +0,56 | +2,2 | +0,91 | 601 / +0,04 | +0,22 | 288 | 31 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/50/confirm · none · opp | 2445 / +0,59 | 859 / +0,27 | +2,5 | +0,34 | 857 / +0,03 | -0,02 | 210 | 47 | ❌ |
| long | 12h MACD 19/39/9/signal · none · opp | 698 / +0,78 | 240 / +0,65 | +2,9 | +0,79 | 224 / +0,03 | -0,10 | 49 | 13 | ❌ |
| long | 4h protnutí 2 průměrů ema/10/60/confirm · none · opp | 846 / +1,33 | 313 / +0,70 | +2,0 | +1,20 | 298 / +0,06 | -0,30 | 126 | 16 | ❌ |
| long | 4h momentum ROC 20 · none · opp | 3915 / +0,23 | 1370 / +0,08 | +1,7 | +0,15 | 1254 / -0,01 | +0,04 | 171 | 73 | ❌ |
| long | 4h protnutí 2 průměrů ema/10/60/cross · none · opp | 844 / +1,34 | 313 / +0,70 | +2,0 | +1,32 | 298 / +0,06 | -0,26 | 126 | 16 | ❌ |
| long | 2h protnutí 2 průměrů ema/20/50/cross · none · opp | 1420 / +1,05 | 512 / +0,52 | +1,8 | +0,92 | 533 / +0,03 | +0,00 | 204 | 28 | ❌ |
| short | 4h průraz s objemem 20/2.5 · none · target | 549 / +0,24 | 261 / +0,19 | +2,6 | +0,09 | 244 / +0,12 | +0,14 | 49 | 12 | ❌ |
| short | 6h MACD 19/39/9/signal · d50 · opp_stop | 585 / +0,30 | 224 / +0,12 | +1,2 | +0,05 | 317 / +0,15 | +0,25 | 45 | 13 | ❌ |
| short | 4h průraz s objemem 55/2.5 · d50 · target | 270 / +0,28 | 137 / +0,00 | +0,0 | +0,01 | 158 / +0,15 | +0,21 | 23 | 6 | ❌ |
| short | 6h MACD 12/26/9/signal · d50 · opp_stop | 755 / +0,23 | 310 / +0,03 | +0,3 | -0,02 | 417 / +0,01 | +0,17 | 70 | 17 | ❌ |
| short | 4h průraz s objemem 20/1.5 · d200 · target | 526 / +0,19 | 188 / -0,01 | -0,1 | +0,03 | 312 / +0,04 | +0,14 | 44 | 12 | ❌ |
| short | 4h průraz s objemem 55/2.5 · none · target | 363 / +0,23 | 179 / +0,08 | +0,9 | +0,05 | 191 / +0,12 | +0,25 | 36 | 8 | ❌ |
| short | 4h průraz s objemem 20/2.5 · d200 · target | 283 / +0,26 | 115 / +0,07 | +0,6 | +0,09 | 181 / +0,05 | +0,21 | 38 | 7 | ❌ |
| short | 1h protnutí 2 průměrů sma/50/60/pullback · d50 · trail | 1481 / +0,18 | 597 / -0,11 | -1,7 | +0,10 | 638 / +0,07 | +0,09 | 121 | 31 | ❌ |
| short | 4h průraz s objemem 20/2.5 · d50 · target | 324 / +0,23 | 169 / +0,02 | +0,2 | +0,10 | 179 / +0,09 | +0,23 | 32 | 8 | ❌ |
| short | 4h průraz s objemem 55/2.5 · d200 · target | 219 / +0,28 | 91 / +0,02 | +0,1 | -0,00 | 154 / +0,11 | +0,23 | 26 | 5 | ❌ |
| short | 2h Bollinger průraz 50/2.5 · d50 · target | 725 / +0,15 | 291 / +0,11 | +1,5 | +0,11 | 334 / +0,04 | +0,15 | 44 | 15 | ❌ |
| short | 4h MACD 19/39/9/signal · d50 · opp_stop | 916 / +0,20 | 362 / +0,07 | +0,9 | +0,02 | 484 / -0,05 | +0,17 | 82 | 20 | ❌ |
| short | 6h MACD 19/39/9/signal · d50 · opp | 585 / +0,20 | 224 / +0,07 | +0,8 | +0,03 | 317 / +0,05 | +0,25 | 45 | 13 | ❌ |
| short | 1h protnutí 2 průměrů sma/50/100/confirm · d50 · trail | 2117 / +0,13 | 869 / -0,02 | -0,3 | +0,08 | 955 / +0,03 | +0,11 | 110 | 44 | ❌ |
| short | 6h MACD 19/39/9/signal · d200 · opp_stop | 620 / +0,24 | 178 / +0,04 | +0,4 | +0,08 | 372 / +0,11 | +0,19 | 57 | 13 | ❌ |
| short | 1h protnutí 2 průměrů sma/40/50/pullback · d50 · trail | 1678 / +0,15 | 626 / -0,07 | -1,0 | +0,08 | 698 / +0,14 | +0,13 | 112 | 34 | ❌ |
| short | 6h protnutí 2 průměrů ema/50/100/cross · none · target | 178 / +0,27 | 74 / -0,16 | -1,2 | +0,13 | 57 / +0,28 | +0,26 | 26 | 3 | ❌ |
| short | 1h Bollinger průraz 50/2.0 · d50 · trail | 1557 / +0,16 | 656 / +0,07 | +0,9 | +0,08 | 756 / +0,06 | +0,10 | 102 | 33 | ❌ |
| short | 2h protnutí 2 průměrů ema/30/200/cross · none · target | 482 / +0,17 | 202 / +0,21 | +2,5 | +0,12 | 175 / +0,04 | +0,10 | 30 | 10 | ❌ |
| short | 1h protnutí 2 průměrů ema/20/100/cross · d50 · opp_stop | 785 / +0,46 | 327 / +0,15 | +0,9 | +0,05 | 412 / +0,08 | +0,55 | 116 | 17 | ❌ |
| short | 12h protnutí 2 průměrů ema/5/150/cross · none · trail | 162 / +0,37 | 86 / -0,24 | -2,2 | +0,14 | 53 / +1,29 | +0,75 | 33 | 3 | ❌ |
| short | 4h Bollinger průraz 50/2.5 · d200 · target | 302 / +0,21 | 98 / +0,16 | +1,3 | +0,02 | 161 / +0,22 | +0,22 | 23 | 6 | ❌ |
| short | 1h protnutí 2 průměrů sma/30/50/pullback · d50 · trail | 1797 / +0,14 | 706 / +0,04 | +0,6 | +0,09 | 811 / +0,13 | +0,11 | 77 | 37 | ❌ |
| short | 1h Bollinger průraz 50/2.0 · d200 · trail | 1419 / +0,15 | 469 / +0,07 | +0,9 | +0,08 | 812 / +0,03 | +0,10 | 101 | 30 | ❌ |
| short | 1h protnutí 2 průměrů sma/50/60/confirm · d50 · trail | 2279 / +0,12 | 902 / -0,01 | -0,2 | +0,07 | 985 / +0,11 | +0,10 | 85 | 47 | ❌ |
| short | 2h protnutí 2 průměrů sma/20/30/pullback · d50 · trail | 1045 / +0,17 | 373 / -0,02 | -0,2 | +0,12 | 433 / +0,13 | +0,24 | 58 | 21 | ❌ |
| short | 1h protnutí 2 průměrů ema/50/60/confirm · d50 · trail | 2341 / +0,12 | 963 / +0,02 | +0,3 | +0,07 | 1136 / +0,06 | +0,12 | 108 | 50 | ❌ |
| short | 6h MACD 12/26/9/signal · d200 · opp_stop | 790 / +0,17 | 244 / +0,04 | +0,5 | +0,02 | 483 / +0,03 | +0,17 | 69 | 17 | ❌ |
| short | 1h cena × průměr ema/50 · d50 · trail | 2984 / +0,10 | 1190 / +0,04 | +0,7 | +0,06 | 1434 / +0,09 | +0,10 | 114 | 63 | ❌ |
| short | 2h protnutí 2 průměrů ema/40/150/cross · none · target | 496 / +0,15 | 203 / +0,09 | +1,1 | +0,08 | 189 / -0,02 | +0,09 | 38 | 10 | ❌ |
| short | 6h protnutí 2 průměrů ema/20/200/cross · none · target | 178 / +0,25 | 91 / -0,06 | -0,5 | +0,25 | 64 / +0,04 | +0,22 | 25 | 4 | ❌ |
| short | 2h protnutí 2 průměrů sma/5/60/pullback · d50 · trail | 1551 / +0,13 | 637 / -0,01 | -0,1 | +0,06 | 754 / -0,01 | +0,19 | 124 | 33 | ❌ |
| short | 6h MACD 12/26/9/signal · d50 · opp | 755 / +0,14 | 310 / +0,00 | +0,0 | +0,01 | 417 / -0,01 | +0,14 | 67 | 17 | ❌ |
| short | 12h MACD 5/35/5/signal · d50 · opp_stop | 622 / +0,13 | 256 / -0,03 | -0,5 | -0,05 | 333 / +0,12 | +0,16 | 33 | 14 | ❌ |
| short | 2h protnutí 2 průměrů sma/40/50/cross · d50 · opp_stop | 995 / +0,24 | 407 / -0,01 | -0,1 | +0,02 | 462 / +0,20 | +0,19 | 87 | 21 | ❌ |
| short | 2h protnutí 2 průměrů sma/10/60/pullback · d50 · opp | 786 / +0,25 | 312 / -0,10 | -1,0 | +0,05 | 349 / +0,11 | +0,31 | 100 | 16 | ❌ |
| short | 1h protnutí 2 průměrů sma/50/100/pullback · d50 · trail | 1638 / +0,14 | 673 / -0,10 | -1,6 | +0,09 | 702 / +0,02 | +0,07 | 148 | 34 | ❌ |
| short | 6h Supertrend 20/3.0 · d200 · opp | 198 / +0,42 | 70 / +0,21 | +1,3 | -0,27 | 119 / +0,21 | +0,82 | 48 | 4 | ❌ |
| short | 4h průraz s objemem 20/1.5 · none · target | 1021 / +0,10 | 423 / +0,09 | +1,6 | +0,07 | 409 / +0,04 | +0,19 | 61 | 21 | ❌ |
| short | 1h protnutí 2 průměrů ema/50/60/confirm · d50 · opp | 915 / +0,35 | 385 / -0,13 | -0,9 | -0,14 | 447 / +0,12 | +0,61 | 169 | 20 | ❌ |
| short | 1h protnutí 2 průměrů ema/30/150/cross · d50 · opp_stop | 551 / +0,52 | 233 / +0,14 | +0,7 | +0,08 | 272 / -0,11 | +0,58 | 116 | 12 | ❌ |
| short | 12h MACD 5/35/5/signal · d200 · opp_stop | 652 / +0,13 | 198 / +0,05 | +0,7 | +0,02 | 396 / +0,10 | +0,18 | 39 | 14 | ❌ |
| short | 1h protnutí 2 průměrů ema/30/60/pullback · d50 · trail | 2032 / +0,12 | 849 / -0,02 | -0,3 | +0,07 | 933 / +0,05 | +0,07 | 106 | 43 | ❌ |
| short | 6h protnutí 2 průměrů ema/30/150/cross · none · target | 178 / +0,24 | 84 / +0,03 | +0,2 | +0,19 | 58 / +0,25 | +0,34 | 20 | 4 | ❌ |
| short | 1h protnutí 2 průměrů ema/30/50/confirm · d50 · opp_stop | 1745 / +0,23 | 722 / -0,02 | -0,2 | +0,00 | 799 / +0,27 | +0,29 | 177 | 37 | ❌ |
| short | 1h protnutí 2 průměrů sma/30/100/pullback · d50 · trail | 2023 / +0,12 | 816 / -0,03 | -0,4 | +0,06 | 947 / -0,03 | +0,09 | 173 | 43 | ❌ |
| short | 6h protnutí 2 průměrů ema/30/100/cross · d50 · target | 155 / +0,26 | 65 / +0,11 | +0,8 | -0,04 | 60 / -0,14 | +0,28 | 21 | 3 | ❌ |
| short | 1h protnutí 2 průměrů sma/50/100/pullback · none · trail | 2778 / +0,10 | 1029 / -0,04 | -0,7 | +0,11 | 976 / +0,06 | +0,06 | 152 | 54 | ❌ |
| short | 1h protnutí 2 průměrů ema/30/200/cross · d50 · opp_stop | 459 / +0,61 | 211 / +0,25 | +1,1 | -0,04 | 255 / -0,33 | +0,68 | 129 | 10 | ❌ |
| short | 2h protnutí 2 průměrů sma/40/50/confirm · d50 · trail | 1240 / +0,14 | 500 / +0,03 | +0,4 | +0,09 | 608 / +0,01 | +0,21 | 90 | 26 | ❌ |

## 5. Všechny kombinace, které splní kritéria (bez pořadí v IS) – kandidáti, ne důkaz

Splní je **218** z 33875 způsobilých kombinací. Čistou náhodou by to bylo řádově 25 (OOS i HOLDOUT nad p95 ≈ 0,25 %, k tomu t ≥ 2 a kladné IS). Kombinace v rámci rodiny jsou si podobné, takže skutečně nezávislých nálezů je méně.

| Směr | Kombinace | IS Ø R | OOS n / Ø R / t | HOLDOUT n / Ø R | Max. propad R | Obch./měs. | Ø % na obchod (OOS) |
|---|---|---|---|---|---|---|---|
| short | 6h Supertrend 10/3.0 · d200 · target | +0,14 | 71 / +0,58 / +4,1 | 113 / +0,23 | 19 | 4 | +3,68 |
| long | 1h Bollinger průraz 50/2.5 · none · opp_stop | +0,40 | 733 / +0,57 / +3,2 | 718 / +0,31 | 135 | 43 | +0,78 |
| long | 1h Bollinger průraz 50/2.5 · none · opp | +0,43 | 645 / +0,49 / +3,1 | 626 / +0,20 | 141 | 37 | +0,91 |
| short | 6h protnutí 2 průměrů ema/50/100/pullback · none · target | +0,02 | 177 / +0,28 / +3,1 | 173 / +0,25 | 41 | 8 | +1,83 |
| long | 2h RSI momentum 55 · none · opp_stop | +0,24 | 1524 / +0,19 / +3,0 | 1514 / +0,03 | 226 | 86 | +0,37 |
| long | 2h RSI momentum 60 · none · opp_stop | +0,36 | 984 / +0,28 / +3,0 | 965 / +0,11 | 169 | 55 | +0,56 |
| long | 2h protnutí 2 průměrů ema/5/50/cross · none · trail | +0,18 | 797 / +0,22 / +2,9 | 819 / +0,06 | 111 | 43 | +0,50 |
| short | 1h protnutí 2 průměrů sma/50/100/cross · none · trail | +0,02 | 575 / +0,23 / +2,9 | 562 / +0,13 | 103 | 31 | +0,37 |
| long | 1h Bollinger průraz 50/2.0 · none · opp_stop | +0,36 | 1067 / +0,38 / +2,9 | 1045 / +0,14 | 201 | 60 | +0,48 |
| long | 6h Bollinger průraz 50/2.5 · d50 · target | +0,19 | 122 / +0,31 / +2,8 | 88 / +0,07 | 34 | 7 | +1,84 |
| long | 2h protnutí 2 průměrů sma/5/50/cross · none · trail | +0,16 | 799 / +0,20 / +2,8 | 811 / +0,01 | 144 | 43 | +0,49 |
| long | 1h průraz s objemem 55/1.5 · none · opp | +0,78 | 553 / +0,57 / +2,7 | 494 / +0,36 | 195 | 29 | +0,95 |
| long | 1h průraz s objemem 55/2.5 · none · opp | +1,06 | 434 / +0,65 / +2,7 | 397 / +0,43 | 125 | 22 | +1,18 |
| short | 1h protnutí 2 průměrů sma/20/30/pullback · d50 · trail | +0,07 | 725 / +0,19 / +2,6 | 861 / +0,09 | 92 | 40 | +0,14 |
| long | 1h protnutí 2 průměrů ema/10/100/cross · none · opp_stop | +0,57 | 957 / +0,37 / +2,6 | 984 / +0,16 | 249 | 52 | +0,48 |
| long | 2h Bollinger průraz 50/2.0 · none · opp | +0,77 | 448 / +0,46 / +2,6 | 409 / +0,27 | 120 | 24 | +1,21 |
| short | 1h protnutí 2 průměrů ema/5/50/cross · none · trail | +0,04 | 1589 / +0,12 / +2,6 | 1611 / +0,04 | 153 | 88 | +0,09 |
| short | 6h protnutí 2 průměrů ema/10/50/cross · none · target | +0,07 | 207 / +0,22 / +2,6 | 192 / +0,16 | 37 | 10 | +1,58 |
| long | 2h protnutí 2 průměrů sma/5/150/cross · none · trail | +0,20 | 434 / +0,28 / +2,6 | 426 / +0,22 | 60 | 23 | +0,69 |
| long | 12h MACD 19/39/9/signal · none · opp_stop | +0,89 | 240 / +0,76 / +2,6 | 224 / +0,12 | 44 | 13 | +3,72 |
| long | 1h protnutí 2 průměrů sma/5/50/pullback · d50 · opp | +0,41 | 678 / +0,29 / +2,6 | 486 / +0,27 | 112 | 37 | +0,79 |
| long | 6h protnutí 2 průměrů ema/50/60/cross · none · target | +0,05 | 88 / +0,34 / +2,6 | 84 / +0,40 | 29 | 5 | +1,80 |
| long | 1h Donchian průraz 55 · none · opp | +0,75 | 607 / +0,51 / +2,6 | 557 / +0,25 | 205 | 32 | +0,81 |
| long | 6h Bollinger průraz 50/2.5 · none · target | +0,20 | 170 / +0,25 / +2,6 | 135 / +0,07 | 35 | 10 | +1,41 |
| long | 1h Bollinger průraz 50/2.5 · none · trail | +0,20 | 738 / +0,22 / +2,5 | 712 / +0,12 | 94 | 43 | +0,44 |
| long | 4h cena × průměr sma/20 · none · opp_stop | +0,21 | 1518 / +0,13 / +2,5 | 1453 / +0,03 | 177 | 84 | +0,36 |
| long | 6h RSI momentum 60 · none · opp | +0,76 | 310 / +0,52 / +2,5 | 290 / +0,16 | 77 | 17 | +2,28 |
| long | 6h Bollinger průraz 20/2.0 · none · opp | +0,61 | 322 / +0,42 / +2,5 | 275 / +0,25 | 60 | 17 | +1,69 |
| short | 1h protnutí 2 průměrů sma/20/30/pullback · d200 · trail | +0,01 | 537 / +0,20 / +2,5 | 909 / +0,08 | 82 | 37 | +0,25 |
| short | 1h protnutí 2 průměrů sma/40/50/cross · none · trail | +0,02 | 1251 / +0,13 / +2,5 | 1224 / +0,07 | 119 | 70 | +0,09 |
| long | 6h RSI momentum 60 · none · opp_stop | +0,87 | 325 / +0,64 / +2,5 | 309 / +0,24 | 93 | 18 | +2,13 |
| long | 4h Bollinger průraz 20/2.0 · none · opp | +0,45 | 487 / +0,25 / +2,5 | 439 / +0,09 | 84 | 26 | +0,90 |
| long | 2h protnutí 2 průměrů ema/20/30/cross · none · trail | +0,13 | 609 / +0,21 / +2,5 | 629 / +0,04 | 120 | 34 | +0,44 |
| long | 1h průraz s objemem 55/2.5 · none · opp_stop | +0,69 | 546 / +0,57 / +2,5 | 510 / +0,41 | 106 | 28 | +0,78 |
| long | 1h Donchian průraz 100 · none · opp_stop | +0,91 | 547 / +0,63 / +2,4 | 483 / +0,56 | 187 | 30 | +1,01 |
| long | 2h Bollinger průraz 50/2.0 · none · opp_stop | +0,70 | 535 / +0,46 / +2,4 | 498 / +0,33 | 161 | 30 | +0,92 |
| long | 1h protnutí 2 průměrů ema/5/60/confirm · none · opp_stop | +0,36 | 1943 / +0,22 / +2,4 | 1928 / +0,04 | 362 | 109 | +0,29 |
| long | 6h Keltner průraz 1.5 · none · opp | +0,72 | 271 / +0,47 / +2,4 | 244 / +0,22 | 61 | 14 | +1,89 |
| long | 2h protnutí 2 průměrů sma/5/30/confirm · none · opp_stop | +0,30 | 1335 / +0,21 / +2,4 | 1351 / +0,01 | 212 | 75 | +0,37 |
| long | 4h Donchian průraz 10 · none · opp | +0,34 | 622 / +0,30 / +2,4 | 603 / +0,05 | 99 | 34 | +1,01 |

Podle rodiny a timeframu: protnutí 2 průměrů 2h long: 21; protnutí 2 průměrů 4h long: 21; protnutí 2 průměrů 1h long: 15; Bollinger průraz 6h long: 12; protnutí 2 průměrů 12h long: 11; Bollinger průraz 2h long: 11; protnutí 2 průměrů 6h long: 11; protnutí 2 průměrů 1h short: 10; Bollinger průraz 4h long: 9; Bollinger průraz 1h long: 8; Bollinger průraz 12h long: 7; Keltner průraz 6h long: 7; průraz s objemem 1h long: 6; protnutí 2 průměrů 6h short: 6; Donchian průraz 1h long: 6.

## Závěr

✅ **Předem stanovené pravidlo splnilo 1 kombinací:** long 2h protnutí 2 průměrů sma/5/200/pullback · none · opp. Další krok je papírové ověření vedle skeneru, ne ostré zapnutí.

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