# Atlas strategií – 15 rodin, 7 timeframů, poplatky MEXC (27. 10. 2026)

Otázka: je mezi běžnými pravidlovými strategiemi na kterémkoli timeframu něco, co po poplatcích MEXC vydělává spolehlivěji než náhoda? Metoda stanovená předem je v hlavičce `research/experiments/strategy_atlas.py`.

- **42 048 kombinací** (15 rodin, 248 variant × 7 timeframů × 3 filtry × 4 výstupy × long/short), 8 mincí.
- 12h: 5952 kombinací, 1039 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- 15m: 5952 kombinací, 3792 s, data od BTC 01/2022, ETH 01/2022, SOL 01/2022, XRP 01/2022, ADA 01/2022, LINK 01/2022, AVAX 01/2022, DOGE 01/2022
- 1d: 5952 kombinací, 754 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- 1h: 5952 kombinací, 880 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- 2h: 5952 kombinací, 1172 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- 4h: 5952 kombinací, 771 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- 6h: 5952 kombinací, 842 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- sent_1d: 192 kombinací, 753 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- sent_4h: 192 kombinací, 1 s, data od BTC 01/2019, ETH 01/2019, SOL 09/2020, XRP 01/2019, ADA 01/2019, LINK 01/2019, AVAX 09/2020, DOGE 07/2019
- Poplatky na stranu: **MEXC futures taker 0,02 % + skluz 0,03 % = 0,05 % (rozhoduje)**; MEXC spot taker 0,08 %; maker 0 % (optimistická mez); 0,15 % (dřívější testy). Funding nezapočten. Poplatky MEXC podle [MEXC, 11/2025](https://www.mexc.com/ru-RU/crypto-pulse/article/mexc-trading-fees-complete-guide-39643).
- IS do 12/2023 (15M od 1/2022), OOS 1/2024–6/2025, HOLDOUT 7/2025–dnes. R = výsledek po poplatcích / riziko (vzdálenost stopu; bez stopu 2 ATR).

## 1. Mají rodiny strategií výhodu? (hlavní scénář poplatků)

„Nad náhodou“ = podíl kombinací, jejichž Ø R v daném období je nad mediánem jejich vlastních náhodných vstupů (bez výhody by to bylo ~50 %). „Obě nad p95“ = OOS i HOLDOUT nad 95. percentilem náhody (čistou náhodou ~0,25 %).

| Rodina | Směr | Kombinací | OOS > 0 | HOLDOUT > 0 | OOS nad náhodou | HOLDOUT nad náhodou | Obě nad p95 | Medián OOS R | Medián HOLDOUT R |
|---|---|---|---|---|---|---|---|---|---|
| Bollinger průraz | long | 336 | 81% | 74% | 94% | 91% | 53,6% | +0,25 | +0,13 |
| Bollinger průraz | short | 336 | 32% | 80% | 53% | 79% | 8,9% | -0,06 | +0,13 |
| Bollinger návrat | long | 336 | 21% | 24% | 17% | 33% | 0,0% | -0,11 | -0,09 |
| Bollinger návrat | short | 336 | 33% | 62% | 46% | 33% | 3,3% | -0,05 | +0,05 |
| svíčkové vzory | long | 168 | 50% | 35% | 59% | 54% | 1,8% | -0,00 | -0,04 |
| svíčkové vzory | short | 168 | 23% | 75% | 58% | 59% | 1,2% | -0,06 | +0,09 |
| Donchian průraz | long | 420 | 80% | 60% | 94% | 82% | 31,9% | +0,25 | +0,05 |
| Donchian průraz | short | 420 | 30% | 77% | 48% | 52% | 0,7% | -0,08 | +0,13 |
| strach a chamtivost | long | 192 | 35% | 19% | 27% | 17% | 0,0% | -0,16 | -0,40 |
| strach a chamtivost | short | 192 | 41% | 18% | 49% | 16% | 1,0% | +0,04 | -0,18 |
| Keltner průraz | long | 252 | 80% | 68% | 95% | 88% | 49,2% | +0,19 | +0,10 |
| Keltner průraz | short | 252 | 40% | 72% | 56% | 72% | 11,1% | -0,05 | +0,11 |
| protnutí 2 průměrů | long | 16128 | 66% | 50% | 70% | 69% | 9,9% | +0,16 | +0,00 |
| protnutí 2 průměrů | short | 16128 | 31% | 77% | 69% | 49% | 4,6% | -0,07 | +0,16 |
| MACD | long | 504 | 63% | 46% | 75% | 59% | 9,5% | +0,10 | -0,01 |
| MACD | short | 504 | 45% | 70% | 79% | 37% | 4,4% | -0,01 | +0,06 |
| cena × průměr | long | 840 | 54% | 48% | 54% | 54% | 5,0% | +0,02 | -0,00 |
| cena × průměr | short | 840 | 37% | 73% | 87% | 39% | 6,2% | -0,02 | +0,06 |
| momentum ROC | long | 336 | 56% | 46% | 56% | 56% | 4,5% | +0,02 | -0,02 |
| momentum ROC | short | 336 | 32% | 70% | 81% | 36% | 6,2% | -0,04 | +0,07 |
| RSI momentum | long | 252 | 62% | 56% | 74% | 70% | 14,3% | +0,06 | +0,02 |
| RSI momentum | short | 252 | 37% | 81% | 87% | 58% | 11,9% | -0,02 | +0,08 |
| RSI návrat | long | 336 | 23% | 18% | 25% | 26% | 0,0% | -0,09 | -0,11 |
| RSI návrat | short | 336 | 24% | 57% | 36% | 44% | 6,5% | -0,07 | +0,03 |
| Stochastic | long | 168 | 22% | 13% | 21% | 17% | 0,0% | -0,11 | -0,10 |
| Stochastic | short | 168 | 11% | 65% | 29% | 60% | 1,8% | -0,07 | +0,05 |
| Supertrend | long | 252 | 67% | 47% | 84% | 59% | 6,3% | +0,14 | -0,01 |
| Supertrend | short | 252 | 55% | 75% | 79% | 47% | 2,4% | +0,02 | +0,10 |
| sweep & reclaim | long | 168 | 34% | 10% | 21% | 12% | 0,0% | -0,10 | -0,15 |
| sweep & reclaim | short | 168 | 12% | 62% | 26% | 33% | 1,2% | -0,11 | +0,05 |
| průraz s objemem | long | 336 | 80% | 66% | 97% | 83% | 38,7% | +0,36 | +0,14 |
| průraz s objemem | short | 336 | 27% | 71% | 41% | 51% | 3,3% | -0,14 | +0,11 |

## 2. Podle timeframu (všechny rodiny dohromady)

| TF | Směr | OOS > 0 | HOLDOUT > 0 | OOS nad náhodou | HOLDOUT nad náhodou | Medián OOS R | Medián obchodů/měs. |
|---|---|---|---|---|---|---|---|
| 15m | long | 22% | 22% | 81% | 66% | -0,08 | 143 |
| 15m | short | 32% | 10% | 89% | 49% | -0,03 | 205 |
| 1h | long | 61% | 55% | 76% | 57% | +0,05 | 40 |
| 1h | short | 54% | 76% | 71% | 42% | +0,01 | 44 |
| 2h | long | 69% | 57% | 72% | 61% | +0,10 | 20 |
| 2h | short | 41% | 82% | 60% | 33% | -0,02 | 23 |
| 4h | long | 75% | 62% | 70% | 66% | +0,17 | 10 |
| 4h | short | 32% | 85% | 67% | 34% | -0,07 | 11 |
| 6h | long | 77% | 58% | 60% | 71% | +0,44 | 7 |
| 6h | short | 28% | 90% | 69% | 54% | -0,10 | 8 |
| 12h | long | 76% | 56% | 63% | 79% | +0,48 | 3 |
| 12h | short | 22% | 93% | 66% | 62% | -0,18 | 4 |
| 1d | long | 65% | 34% | 57% | 66% | +0,30 | 2 |
| 1d | short | 12% | 91% | 50% | 65% | -0,28 | 2 |

## 3. Kolik dělají poplatky

Podíl všech kombinací s kladným Ø R v OOS a v HOLDOUT podle výše poplatků:

| Poplatky na stranu | OOS > 0 long | OOS > 0 short | HOLDOUT > 0 long | HOLDOUT > 0 short | Projde pravidlem (ze všech) |
|---|---|---|---|---|---|
| 0 % (maker, optimisticky) | 76% | 47% | 63% | 93% | 1075 z 33870 |
| 0,05 % (MEXC futures taker) | 64% | 31% | 49% | 75% | 246 z 33870 |
| 0,08 % (MEXC spot taker) | 60% | 23% | 44% | 69% | 148 z 33870 |
| 0,15 % (dřívější testy) | 54% | 14% | 35% | 58% | 65 z 33870 |

## 4. Výběr podle předem stanoveného pravidla (50 nejlepších podle IS t-statistiky na směr)

| Směr | Kombinace | IS n / Ø R | OOS n / Ø R | OOS t | Náhoda OOS p95 | HOLDOUT n / Ø R | Náhoda HOLD p95 | Max. propad R | Obch./měs. | Prošlo |
|---|---|---|---|---|---|---|---|---|---|---|
| long | 2h MACD 19/39/9/signal · d50 · opp | 2019 / +0,31 | 635 / +0,07 | +1,1 | +0,04 | 460 / +0,12 | +0,11 | 64 | 35 | ❌ |
| long | 1h protnutí 2 průměrů sma/30/200/confirm · none · opp | 1178 / +1,67 | 420 / +0,61 | +1,9 | +1,01 | 417 / -0,01 | +0,27 | 245 | 22 | ❌ |
| long | 12h MACD 5/35/5/signal · none · opp | 1591 / +0,32 | 573 / +0,16 | +2,4 | +0,21 | 575 / -0,00 | +0,02 | 73 | 30 | ❌ |
| long | 1h protnutí 2 průměrů sma/40/200/confirm · none · opp | 1071 / +1,82 | 379 / +0,83 | +2,1 | +1,05 | 368 / -0,02 | +0,49 | 246 | 20 | ❌ |
| long | 6h MACD 12/26/9/signal · none · opp | 1904 / +0,35 | 660 / +0,24 | +2,9 | +0,34 | 715 / -0,02 | +0,04 | 123 | 36 | ❌ |
| long | 1h protnutí 2 průměrů sma/10/30/cross · d50 · opp | 2795 / +0,39 | 867 / +0,06 | +0,8 | +0,03 | 618 / +0,10 | +0,38 | 107 | 48 | ❌ |
| long | 6h MACD 19/39/9/signal · none · opp | 1450 / +0,54 | 506 / +0,26 | +2,5 | +0,39 | 540 / +0,02 | +0,11 | 107 | 28 | ❌ |
| long | 4h MACD 5/35/5/signal · d50 · opp | 2312 / +0,18 | 748 / +0,04 | +1,0 | +0,03 | 508 / +0,08 | +0,13 | 43 | 40 | ❌ |
| long | 12h MACD 5/35/5/signal · none · opp_stop | 1591 / +0,41 | 573 / +0,19 | +2,3 | +0,15 | 575 / +0,01 | +0,09 | 93 | 30 | ❌ |
| long | 1h protnutí 2 průměrů sma/10/200/confirm · none · opp | 1773 / +1,05 | 609 / +0,47 | +2,1 | +0,96 | 629 / +0,15 | +0,27 | 253 | 34 | ❌ |
| long | 2h protnutí 2 průměrů sma/20/200/cross · none · opp | 596 / +2,51 | 220 / +1,65 | +2,1 | +1,96 | 228 / -0,24 | -0,52 | 186 | 12 | ❌ |
| long | 1h protnutí 2 průměrů sma/30/200/confirm · d50 · opp | 740 / +2,10 | 254 / +0,60 | +1,2 | +1,44 | 178 / +0,87 | +1,98 | 117 | 13 | ❌ |
| long | 1h protnutí 2 průměrů ema/50/200/confirm · none · opp | 1029 / +1,86 | 357 / +0,69 | +2,0 | +0,99 | 358 / -0,05 | +0,31 | 295 | 19 | ❌ |
| long | 1h protnutí 2 průměrů ema/50/60/confirm · none · opp | 1682 / +1,28 | 596 / +0,59 | +2,4 | +0,87 | 643 / -0,01 | +0,15 | 288 | 33 | ❌ |
| long | 2h protnutí 2 průměrů sma/20/200/confirm · none · opp | 633 / +2,38 | 229 / +1,69 | +2,2 | +2,48 | 225 / -0,29 | -0,68 | 192 | 12 | ❌ |
| long | 1h protnutí 2 průměrů sma/20/200/confirm · none · opp | 1381 / +1,36 | 479 / +0,52 | +1,8 | +0,86 | 484 / -0,04 | +0,35 | 289 | 26 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/200/cross · none · opp | 1064 / +1,58 | 363 / +0,98 | +2,4 | +1,65 | 397 / +0,08 | -0,24 | 177 | 20 | ❌ |
| long | 1h protnutí 2 průměrů ema/40/100/confirm · none · opp | 1515 / +1,24 | 528 / +0,54 | +2,0 | +0,94 | 562 / +0,03 | +0,19 | 291 | 29 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/200/confirm · none · opp | 1075 / +1,58 | 361 / +1,05 | +2,5 | +1,41 | 389 / +0,06 | -0,26 | 180 | 20 | ❌ |
| long | 1h protnutí 2 průměrů ema/40/200/confirm · none · opp | 1125 / +1,64 | 400 / +0,65 | +2,1 | +0,97 | 393 / +0,02 | +0,19 | 283 | 21 | ❌ |
| long | 1h protnutí 2 průměrů sma/40/200/confirm · d50 · opp | 681 / +2,26 | 228 / +0,75 | +1,3 | +0,63 | 157 / +1,40 | +1,88 | 105 | 12 | ❌ |
| long | 4h protnutí 2 průměrů sma/10/100/confirm · none · opp | 558 / +1,95 | 209 / +1,51 | +2,2 | +2,52 | 211 / -0,09 | -0,57 | 123 | 11 | ❌ |
| long | 4h protnutí 2 průměrů sma/10/100/cross · none · opp | 596 / +1,83 | 216 / +1,48 | +2,2 | +2,46 | 221 / -0,08 | -0,46 | 121 | 11 | ❌ |
| long | 1h protnutí 2 průměrů ema/30/100/confirm · none · opp | 1709 / +1,08 | 594 / +0,48 | +2,1 | +0,99 | 645 / +0,04 | -0,01 | 270 | 33 | ❌ |
| long | 2h protnutí 2 průměrů ema/10/30/confirm · none · opp | 2543 / +0,51 | 916 / +0,30 | +2,5 | +0,40 | 956 / +0,04 | +0,06 | 191 | 49 | ❌ |
| long | 2h protnutí 2 průměrů ema/10/30/cross · none · opp | 2538 / +0,51 | 916 / +0,30 | +2,5 | +0,38 | 956 / +0,04 | -0,03 | 191 | 49 | ❌ |
| long | 4h protnutí 2 průměrů sma/5/30/cross · none · opp | 1771 / +0,57 | 639 / +0,26 | +2,4 | +0,47 | 669 / -0,01 | -0,01 | 137 | 34 | ❌ |
| long | 2h protnutí 2 průměrů ema/40/150/confirm · none · opp | 589 / +2,55 | 225 / +1,68 | +2,0 | +1,74 | 211 / -0,00 | -0,01 | 142 | 11 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/60/cross · none · opp | 2311 / +0,64 | 813 / +0,33 | +2,5 | +0,51 | 852 / +0,00 | -0,06 | 210 | 44 | ❌ |
| long | 1h protnutí 2 průměrů sma/10/150/confirm · none · opp | 2011 / +1,01 | 696 / +0,43 | +2,2 | +0,83 | 757 / +0,01 | -0,05 | 302 | 39 | ❌ |
| long | 1h protnutí 2 průměrů sma/20/150/confirm · none · opp | 1581 / +1,23 | 530 / +0,61 | +2,2 | +0,91 | 585 / +0,00 | +0,13 | 288 | 30 | ❌ |
| long | 2h protnutí 2 průměrů sma/10/200/confirm · none · opp | 851 / +1,89 | 292 / +1,27 | +2,4 | +1,74 | 304 / -0,08 | -0,51 | 194 | 16 | ❌ |
| long | 4h MACD 19/39/9/signal · none · opp | 2222 / +0,35 | 767 / +0,24 | +3,1 | +0,30 | 827 / -0,03 | -0,02 | 152 | 42 | ❌ |
| long | 1h protnutí 2 průměrů sma/10/30/confirm · d50 · opp | 2938 / +0,36 | 963 / +0,08 | +1,1 | +0,07 | 684 / +0,16 | +0,34 | 124 | 51 | ❌ |
| long | 2h protnutí 2 průměrů sma/10/200/cross · none · opp | 828 / +1,92 | 286 / +1,16 | +2,2 | +2,32 | 310 / -0,06 | -0,29 | 191 | 16 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/200/pullback · none · opp | 832 / +1,73 | 277 / +1,34 | +2,1 | +1,43 | 280 / +0,09 | -0,18 | 139 | 15 | ❌ |
| long | 2h MACD 12/26/9/zero · none · opp | 2512 / +0,50 | 916 / +0,28 | +2,4 | +0,27 | 933 / +0,05 | +0,01 | 187 | 49 | ✅ |
| long | 4h protnutí 2 průměrů sma/10/60/confirm · none · opp | 837 / +1,26 | 298 / +0,77 | +2,0 | +1,36 | 320 / -0,04 | +0,09 | 110 | 16 | ❌ |
| long | 1h protnutí 2 průměrů ema/40/150/confirm · none · opp | 1297 / +1,37 | 464 / +0,55 | +1,8 | +1,05 | 452 / -0,04 | +0,18 | 279 | 25 | ❌ |
| long | 1h protnutí 2 průměrů sma/50/200/confirm · none · opp | 1027 / +1,82 | 346 / +0,71 | +1,8 | +0,92 | 344 / +0,10 | +0,28 | 236 | 19 | ❌ |
| long | 1h protnutí 2 průměrů sma/30/200/cross · none · opp | 1109 / +1,54 | 407 / +0,53 | +1,6 | +0,97 | 420 / -0,02 | +0,29 | 242 | 22 | ❌ |
| long | 4h protnutí 2 průměrů sma/5/30/confirm · none · opp | 1686 / +0,59 | 600 / +0,28 | +2,5 | +0,38 | 632 / -0,01 | -0,05 | 134 | 32 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/60/confirm · none · opp | 2201 / +0,67 | 775 / +0,33 | +2,4 | +0,58 | 805 / +0,01 | +0,05 | 202 | 42 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/50/cross · none · opp | 2572 / +0,56 | 905 / +0,26 | +2,5 | +0,36 | 939 / +0,02 | +0,09 | 213 | 49 | ❌ |
| long | 2h protnutí 2 průměrů sma/10/60/cross · none · opp | 1777 / +0,82 | 631 / +0,40 | +2,3 | +0,77 | 673 / -0,05 | +0,01 | 210 | 34 | ❌ |
| long | 2h protnutí 2 průměrů sma/10/60/confirm · none · opp | 1699 / +0,85 | 592 / +0,44 | +2,4 | +0,59 | 634 / -0,03 | +0,13 | 201 | 33 | ❌ |
| long | 4h protnutí 2 průměrů ema/20/30/cross · none · opp | 925 / +1,15 | 338 / +0,69 | +2,0 | +1,25 | 343 / -0,05 | -0,21 | 139 | 18 | ❌ |
| long | 1h protnutí 2 průměrů ema/50/60/cross · none · opp | 1621 / +1,27 | 582 / +0,56 | +2,2 | +0,90 | 636 / -0,00 | +0,25 | 288 | 32 | ❌ |
| long | 2h protnutí 2 průměrů sma/5/50/confirm · none · opp | 2445 / +0,59 | 859 / +0,27 | +2,5 | +0,33 | 897 / +0,01 | +0,02 | 210 | 47 | ❌ |
| long | 12h MACD 19/39/9/signal · none · opp | 698 / +0,78 | 240 / +0,65 | +2,9 | +0,74 | 234 / +0,05 | -0,08 | 49 | 13 | ❌ |
| short | 4h průraz s objemem 20/2.5 · none · target | 549 / +0,24 | 261 / +0,19 | +2,6 | +0,09 | 263 / +0,12 | +0,13 | 49 | 12 | ❌ |
| short | 6h MACD 19/39/9/signal · d50 · opp_stop | 585 / +0,30 | 224 / +0,12 | +1,2 | +0,05 | 333 / +0,14 | +0,20 | 45 | 13 | ❌ |
| short | 4h průraz s objemem 55/2.5 · d50 · target | 270 / +0,28 | 137 / +0,00 | +0,0 | +0,05 | 171 / +0,13 | +0,29 | 23 | 6 | ❌ |
| short | 6h MACD 12/26/9/signal · d50 · opp_stop | 755 / +0,23 | 310 / +0,03 | +0,3 | -0,01 | 438 / +0,02 | +0,20 | 70 | 17 | ❌ |
| short | 4h průraz s objemem 20/1.5 · d200 · target | 526 / +0,19 | 188 / -0,01 | -0,1 | +0,02 | 338 / +0,03 | +0,19 | 44 | 12 | ❌ |
| short | 4h průraz s objemem 55/2.5 · none · target | 363 / +0,23 | 179 / +0,08 | +0,9 | +0,03 | 204 / +0,11 | +0,23 | 36 | 8 | ❌ |
| short | 4h průraz s objemem 20/2.5 · d200 · target | 283 / +0,26 | 115 / +0,07 | +0,6 | +0,07 | 200 / +0,06 | +0,18 | 38 | 7 | ❌ |
| short | 1h protnutí 2 průměrů sma/50/60/pullback · d50 · trail | 1481 / +0,18 | 597 / -0,11 | -1,7 | +0,09 | 666 / +0,06 | +0,10 | 121 | 31 | ❌ |
| short | 4h průraz s objemem 20/2.5 · d50 · target | 324 / +0,23 | 169 / +0,02 | +0,2 | +0,02 | 198 / +0,10 | +0,23 | 32 | 8 | ❌ |
| short | 4h průraz s objemem 55/2.5 · d200 · target | 219 / +0,28 | 91 / +0,02 | +0,1 | +0,17 | 167 / +0,09 | +0,25 | 26 | 5 | ❌ |
| short | 2h Bollinger průraz 50/2.5 · d50 · target | 725 / +0,15 | 291 / +0,11 | +1,5 | +0,09 | 364 / +0,06 | +0,13 | 44 | 15 | ❌ |
| short | 4h MACD 19/39/9/signal · d50 · opp_stop | 916 / +0,20 | 362 / +0,07 | +0,9 | +0,03 | 518 / -0,03 | +0,21 | 82 | 20 | ❌ |
| short | 6h MACD 19/39/9/signal · d50 · opp | 585 / +0,20 | 224 / +0,07 | +0,8 | +0,05 | 333 / +0,06 | +0,16 | 45 | 13 | ❌ |
| short | 1h protnutí 2 průměrů ema/40/100/cross · d50 · opp_stop | 602 / +0,62 | 245 / +0,05 | +0,3 | +0,11 | 335 / +0,19 | +0,56 | 91 | 13 | ❌ |
| short | 1h protnutí 2 průměrů sma/50/100/confirm · d50 · trail | 2117 / +0,13 | 869 / -0,02 | -0,3 | +0,09 | 1014 / +0,01 | +0,15 | 110 | 45 | ❌ |
| short | 6h MACD 19/39/9/signal · d200 · opp_stop | 620 / +0,24 | 178 / +0,04 | +0,4 | -0,02 | 388 / +0,11 | +0,23 | 57 | 13 | ❌ |
| short | 1h protnutí 2 průměrů sma/40/50/pullback · d50 · trail | 1678 / +0,15 | 626 / -0,07 | -1,0 | +0,07 | 732 / +0,15 | +0,11 | 112 | 34 | ❌ |
| short | 6h protnutí 2 průměrů ema/50/100/cross · none · target | 178 / +0,27 | 74 / -0,16 | -1,2 | +0,10 | 57 / +0,28 | +0,22 | 26 | 3 | ❌ |
| short | 1h Bollinger průraz 50/2.0 · d50 · trail | 1557 / +0,16 | 656 / +0,07 | +0,9 | +0,09 | 809 / +0,09 | +0,15 | 102 | 34 | ❌ |
| short | 2h protnutí 2 průměrů ema/30/200/cross · none · target | 482 / +0,17 | 202 / +0,21 | +2,5 | +0,11 | 180 / +0,03 | +0,12 | 30 | 10 | ❌ |
| short | 1h protnutí 2 průměrů ema/20/100/cross · d50 · opp_stop | 785 / +0,46 | 327 / +0,15 | +0,9 | -0,03 | 445 / +0,14 | +0,51 | 116 | 17 | ❌ |
| short | 12h protnutí 2 průměrů ema/5/150/cross · none · trail | 162 / +0,37 | 86 / -0,24 | -2,2 | +0,08 | 53 / +1,27 | +0,68 | 33 | 3 | ❌ |
| short | 4h Bollinger průraz 50/2.5 · d200 · target | 302 / +0,21 | 98 / +0,16 | +1,3 | +0,12 | 185 / +0,18 | +0,21 | 23 | 7 | ❌ |
| short | 2h protnutí 2 průměrů sma/30/100/cross · d50 · target | 414 / +0,18 | 164 / +0,31 | +3,4 | +0,10 | 206 / -0,02 | +0,18 | 27 | 9 | ❌ |
| short | 1h protnutí 2 průměrů sma/30/50/pullback · d50 · trail | 1797 / +0,14 | 706 / +0,04 | +0,6 | +0,09 | 859 / +0,13 | +0,13 | 77 | 37 | ❌ |
| short | 1h protnutí 2 průměrů sma/50/60/confirm · d50 · trail | 2278 / +0,12 | 902 / -0,01 | -0,2 | +0,07 | 1042 / +0,10 | +0,13 | 85 | 47 | ❌ |
| short | 1h Bollinger průraz 50/2.0 · d200 · trail | 1419 / +0,15 | 469 / +0,07 | +0,9 | +0,12 | 865 / +0,06 | +0,07 | 101 | 31 | ❌ |
| short | 2h protnutí 2 průměrů sma/20/30/pullback · d50 · trail | 1045 / +0,17 | 373 / -0,02 | -0,2 | +0,13 | 454 / +0,11 | +0,20 | 58 | 21 | ❌ |
| short | 1h protnutí 2 průměrů ema/50/60/confirm · d50 · trail | 2341 / +0,12 | 963 / +0,02 | +0,3 | +0,08 | 1207 / +0,07 | +0,10 | 108 | 50 | ❌ |
| short | 1h protnutí 2 průměrů sma/5/200/cross · d50 · opp_stop | 1016 / +0,36 | 423 / -0,02 | -0,2 | -0,03 | 542 / +0,15 | +0,44 | 143 | 22 | ❌ |
| short | 6h MACD 12/26/9/signal · d200 · opp_stop | 790 / +0,17 | 244 / +0,04 | +0,5 | +0,03 | 504 / +0,04 | +0,17 | 69 | 17 | ❌ |
| short | 1h cena × průměr ema/50 · d50 · trail | 2984 / +0,10 | 1190 / +0,04 | +0,7 | +0,04 | 1532 / +0,09 | +0,10 | 114 | 63 | ❌ |
| short | 2h protnutí 2 průměrů ema/40/150/cross · none · target | 496 / +0,15 | 203 / +0,09 | +1,1 | +0,17 | 194 / -0,05 | +0,13 | 38 | 10 | ❌ |
| short | 2h protnutí 2 průměrů sma/30/100/cross · d200 · target | 398 / +0,17 | 120 / +0,14 | +1,2 | +0,05 | 231 / -0,04 | +0,13 | 33 | 8 | ❌ |
| short | 6h protnutí 2 průměrů ema/20/200/cross · none · target | 178 / +0,25 | 91 / -0,06 | -0,5 | +0,18 | 64 / +0,04 | +0,29 | 25 | 4 | ❌ |
| short | 2h protnutí 2 průměrů sma/5/60/pullback · d50 · trail | 1551 / +0,13 | 637 / -0,01 | -0,1 | +0,13 | 811 / +0,00 | +0,21 | 124 | 33 | ❌ |
| short | 6h MACD 12/26/9/signal · d50 · opp | 755 / +0,14 | 310 / +0,00 | +0,0 | +0,12 | 438 / -0,00 | +0,17 | 67 | 17 | ❌ |
| short | 12h MACD 5/35/5/signal · d50 · opp_stop | 622 / +0,13 | 256 / -0,03 | -0,5 | -0,01 | 350 / +0,08 | +0,20 | 33 | 14 | ❌ |
| short | 1h protnutí 2 průměrů sma/10/200/cross · d50 · opp_stop | 728 / +0,45 | 312 / +0,06 | +0,4 | +0,02 | 399 / +0,05 | +0,50 | 145 | 16 | ❌ |
| short | 2h protnutí 2 průměrů sma/40/50/cross · d50 · opp_stop | 995 / +0,24 | 407 / -0,01 | -0,1 | +0,03 | 495 / +0,19 | +0,16 | 87 | 21 | ❌ |
| short | 2h protnutí 2 průměrů sma/10/60/pullback · d50 · opp | 786 / +0,25 | 312 / -0,10 | -1,0 | +0,02 | 378 / +0,07 | +0,33 | 100 | 16 | ❌ |
| short | 1h protnutí 2 průměrů sma/50/100/pullback · d50 · trail | 1638 / +0,14 | 673 / -0,10 | -1,6 | +0,12 | 736 / +0,00 | +0,14 | 148 | 34 | ❌ |
| short | 6h Supertrend 20/3.0 · d200 · opp | 198 / +0,42 | 70 / +0,21 | +1,3 | -0,25 | 122 / +0,22 | +0,71 | 48 | 4 | ❌ |
| short | 4h průraz s objemem 20/1.5 · none · target | 1021 / +0,10 | 423 / +0,09 | +1,6 | +0,10 | 435 / +0,04 | +0,17 | 61 | 21 | ❌ |
| short | 1h protnutí 2 průměrů ema/50/60/confirm · d50 · opp | 915 / +0,35 | 385 / -0,13 | -0,9 | -0,12 | 477 / +0,14 | +0,52 | 169 | 20 | ❌ |
| short | 1h protnutí 2 průměrů ema/30/150/cross · d50 · opp_stop | 551 / +0,52 | 233 / +0,14 | +0,7 | +0,06 | 293 / +0,07 | +0,72 | 116 | 12 | ❌ |
| short | 6h protnutí 2 průměrů sma/5/200/cross · none · target | 253 / +0,20 | 134 / +0,09 | +0,9 | +0,13 | 90 / +0,05 | +0,21 | 17 | 5 | ❌ |
| short | 12h MACD 5/35/5/signal · d200 · opp_stop | 652 / +0,13 | 198 / +0,05 | +0,7 | +0,02 | 413 / +0,06 | +0,19 | 39 | 14 | ❌ |
| short | 1h protnutí 2 průměrů ema/30/60/pullback · d50 · trail | 2032 / +0,12 | 849 / -0,02 | -0,3 | +0,07 | 984 / +0,05 | +0,08 | 106 | 43 | ❌ |
| short | 6h protnutí 2 průměrů ema/30/150/cross · none · target | 178 / +0,24 | 84 / +0,03 | +0,2 | +0,09 | 58 / +0,25 | +0,25 | 20 | 4 | ❌ |

## 5. Všechny kombinace, které splní kritéria (bez pořadí v IS) – kandidáti, ne důkaz

Splní je **246** z 33870 způsobilých kombinací. Čistou náhodou by to bylo řádově 25 (OOS i HOLDOUT nad p95 ≈ 0,25 %, k tomu t ≥ 2 a kladné IS). Kombinace v rámci rodiny jsou si podobné, takže skutečně nezávislých nálezů je méně.

| Směr | Kombinace | IS Ø R | OOS n / Ø R / t | HOLDOUT n / Ø R | Max. propad R | Obch./měs. | Ø % na obchod (OOS) |
|---|---|---|---|---|---|---|---|
| short | 2h protnutí 2 průměrů sma/5/200/cross · none · target | +0,08 | 321 / +0,24 / +3,6 | 345 / +0,10 | 41 | 17 | +0,78 |
| short | 2h Keltner průraz 2.5 · none · target | +0,03 | 430 / +0,20 / +3,5 | 457 / +0,16 | 55 | 22 | +0,44 |
| long | 1h Bollinger průraz 50/2.5 · none · opp_stop | +0,40 | 733 / +0,57 / +3,2 | 752 / +0,27 | 135 | 43 | +0,78 |
| long | 2h RSI momentum 60 · none · opp | +0,32 | 927 / +0,24 / +3,2 | 970 / +0,02 | 156 | 51 | +0,67 |
| long | 1h Bollinger průraz 50/2.5 · none · opp | +0,43 | 645 / +0,49 / +3,1 | 655 / +0,17 | 141 | 37 | +0,91 |
| long | 1h protnutí 2 průměrů ema/20/30/confirm · none · opp | +0,39 | 1281 / +0,31 / +3,0 | 1361 / +0,01 | 277 | 72 | +0,56 |
| long | 1h protnutí 2 průměrů ema/20/30/cross · none · opp | +0,38 | 1281 / +0,31 / +3,0 | 1361 / +0,01 | 277 | 72 | +0,56 |
| long | 1h Keltner průraz 2.5 · d200 · target | +0,06 | 539 / +0,16 / +3,0 | 294 / +0,04 | 44 | 24 | +0,35 |
| long | 2h RSI momentum 55 · none · opp_stop | +0,24 | 1524 / +0,19 / +3,0 | 1592 / +0,02 | 226 | 86 | +0,37 |
| long | 1h Bollinger průraz 50/2.0 · none · opp | +0,37 | 906 / +0,37 / +3,0 | 916 / +0,07 | 182 | 50 | +0,67 |
| long | 2h RSI momentum 60 · none · opp_stop | +0,36 | 984 / +0,28 / +3,0 | 1020 / +0,08 | 169 | 55 | +0,56 |
| short | 2h protnutí 2 průměrů sma/20/50/cross · none · target | +0,02 | 561 / +0,15 / +2,9 | 591 / +0,09 | 49 | 31 | +0,36 |
| long | 1h protnutí 2 průměrů ema/10/150/cross · none · trail | +0,07 | 734 / +0,25 / +2,9 | 779 / +0,01 | 94 | 39 | +0,37 |
| long | 2h protnutí 2 průměrů ema/5/50/cross · none · trail | +0,18 | 797 / +0,22 / +2,9 | 856 / +0,04 | 111 | 43 | +0,50 |
| short | 2h cena × průměr sma/200 · none · target | +0,00 | 457 / +0,16 / +2,9 | 446 / +0,15 | 67 | 24 | +0,42 |
| short | 1h protnutí 2 průměrů sma/50/100/cross · none · trail | +0,03 | 575 / +0,23 / +2,9 | 591 / +0,10 | 103 | 31 | +0,37 |
| long | 1h Bollinger průraz 50/2.0 · none · opp_stop | +0,36 | 1067 / +0,38 / +2,9 | 1096 / +0,11 | 201 | 60 | +0,48 |
| long | 6h Bollinger průraz 50/2.5 · d50 · target | +0,19 | 122 / +0,31 / +2,8 | 88 / +0,07 | 34 | 7 | +1,84 |
| short | 4h Supertrend 10/3.0 · d50 · trail | +0,06 | 116 / +0,40 / +2,8 | 183 / +0,36 | 36 | 7 | +1,71 |
| long | 1h protnutí 2 průměrů sma/5/60/confirm · none · opp | +0,31 | 1542 / +0,24 / +2,8 | 1593 / +0,00 | 263 | 87 | +0,39 |
| long | 6h MACD 5/35/5/signal · none · opp_stop | +0,16 | 1140 / +0,13 / +2,7 | 1160 / +0,03 | 120 | 64 | +0,45 |
| long | 1h průraz s objemem 55/1.5 · none · opp | +0,78 | 553 / +0,57 / +2,7 | 525 / +0,30 | 195 | 29 | +0,95 |
| long | 1h protnutí 2 průměrů ema/10/50/confirm · none · opp | +0,42 | 1392 / +0,27 / +2,7 | 1419 / +0,02 | 290 | 77 | +0,44 |
| long | 2h MACD 19/39/9/signal · none · opp | +0,15 | 1528 / +0,12 / +2,7 | 1561 / +0,01 | 174 | 84 | +0,42 |
| long | 2h protnutí 2 průměrů ema/5/60/cross · none · trail | +0,16 | 739 / +0,21 / +2,7 | 780 / +0,05 | 98 | 40 | +0,44 |
| short | 6h protnutí 2 průměrů ema/50/150/pullback · none · target | +0,02 | 174 / +0,24 / +2,6 | 194 / +0,15 | 41 | 9 | +1,56 |
| long | 1h protnutí 2 průměrů ema/10/100/cross · none · opp_stop | +0,57 | 957 / +0,37 / +2,6 | 1034 / +0,14 | 249 | 52 | +0,48 |
| long | 1h protnutí 2 průměrů sma/10/60/cross · none · opp | +0,39 | 1255 / +0,28 / +2,6 | 1294 / +0,07 | 258 | 70 | +0,53 |
| long | 2h Bollinger průraz 50/2.0 · none · opp | +0,77 | 448 / +0,46 / +2,6 | 426 / +0,24 | 120 | 24 | +1,21 |
| long | 2h protnutí 2 průměrů sma/5/150/cross · none · trail | +0,20 | 434 / +0,28 / +2,6 | 444 / +0,20 | 60 | 23 | +0,69 |
| long | 6h protnutí 2 průměrů ema/50/60/cross · none · target | +0,05 | 88 / +0,34 / +2,6 | 84 / +0,40 | 29 | 5 | +1,80 |
| long | 6h Bollinger průraz 50/2.5 · none · target | +0,20 | 170 / +0,25 / +2,6 | 138 / +0,05 | 35 | 10 | +1,41 |
| long | 1h Bollinger průraz 50/2.5 · none · trail | +0,20 | 738 / +0,22 / +2,5 | 744 / +0,09 | 94 | 43 | +0,44 |
| long | 4h cena × průměr sma/20 · none · opp_stop | +0,21 | 1518 / +0,13 / +2,5 | 1544 / +0,01 | 177 | 84 | +0,36 |
| long | 6h RSI momentum 60 · none · opp | +0,76 | 310 / +0,52 / +2,5 | 303 / +0,15 | 77 | 17 | +2,28 |
| long | 1h protnutí 2 průměrů ema/10/100/confirm · none · opp_stop | +0,64 | 1237 / +0,36 / +2,5 | 1355 / +0,09 | 343 | 70 | +0,47 |
| long | 6h Bollinger průraz 20/2.0 · none · opp | +0,61 | 322 / +0,42 / +2,5 | 286 / +0,23 | 60 | 17 | +1,69 |
| short | 1h protnutí 2 průměrů sma/20/30/pullback · d200 · trail | +0,01 | 537 / +0,20 / +2,5 | 974 / +0,11 | 82 | 37 | +0,25 |
| short | 1h protnutí 2 průměrů sma/40/50/cross · none · trail | +0,02 | 1251 / +0,13 / +2,5 | 1276 / +0,09 | 119 | 70 | +0,09 |
| long | 6h RSI momentum 60 · none · opp_stop | +0,87 | 325 / +0,64 / +2,5 | 322 / +0,22 | 93 | 18 | +2,13 |

Podle rodiny a timeframu: protnutí 2 průměrů 1h long: 25; protnutí 2 průměrů 2h long: 22; protnutí 2 průměrů 4h long: 19; protnutí 2 průměrů 6h long: 17; Bollinger průraz 6h long: 12; Bollinger průraz 2h long: 10; Bollinger průraz 4h long: 9; protnutí 2 průměrů 12h long: 9; protnutí 2 průměrů 1h short: 9; Bollinger průraz 1h long: 8; Bollinger průraz 12h long: 7; Keltner průraz 2h long: 6; Keltner průraz 4h long: 6; Keltner průraz 6h long: 6; Keltner průraz 1h long: 6.

## Závěr

✅ **Předem stanovené pravidlo splnilo 1 kombinací:** long 2h MACD 12/26/9/zero · none · opp. Další krok je papírové ověření vedle skeneru, ne ostré zapnutí.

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