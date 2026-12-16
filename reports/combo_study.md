# 🧩 Studie kombinací ukazatelů, signálů a spouštěčů

Průběžná studie: spouštěč z atlasu + 1–2 potvrzení/filtry z jiných rodin nebo kontextu. Metoda, filtry a pravidla jsou stanoveny předem v hlavičce `research/experiments/combo_study.py`; data, náklady (MEXC 0,05 %/stranu), simulace a dělení IS (do 12/2023) / OOS (1/2024–6/2025) / HOLDOUT (7/2025–) jsou stejné jako v atlasu. Papírově, nic nejde na skutečné peníze. Nejde o finanční poradenství.

- Hotových dílů: **26**, testovaných kombinací celkem (vč. samotných spouštěčů): **4393** – při tolika testech projde pravidlem i něco čistě náhodou, proto jen papír.
- Poslední díl 26: **pair 1H** (skupiny volatilita, momentum, sentiment), 252 kombinací + 12 spouštěčů samotných, 5 s; základní pravidlo splnilo 7, prošlo vč. citlivosti a režimů 6.
- Mřížka (stanovena před výpočtem): spouštěče ma_cross sma/30/200/confirm · opp · long; macd 19/39/9/zero · opp · long; donchian 100 · opp · long; boll_break 20/2.5 · opp · long; price_ma sma/100 · opp_stop · long; supertrend 20/3.0 · opp · long; ma_cross sma/50/100/pullback · trail · short; boll_break 50/2.0 · target · short; price_ma sma/100 · trail · short; macd 19/39/9/zero · trail · short; vol_break 55/2.5 · target · short; donchian 100 · trail · short × filtry atrlo:0.3, atrlo:0.5, atrlo:0.7, atrhi:0.3, atrhi:0.5, atrhi:0.7, rsi:45, rsi:50, rsi:55, rsi:60, rsix:60, rsix:70, rsix:80, macd:sig, macd:zero, fng:30, fng:45, fng:60, fngg:40, fngg:55, fngg:70.
- Další díl: **pair 2H** (skupiny trend, režim, objem).

## Změny v registru v tomto běhu

- 🆕 Kombinace: Bollinger průraz 20 2.5 + ATR pctl ≥ 0,5 · 1H long → papír (combo_study: díl 26, OOS +0.28 R (t +3.7), HOLDOUT +0.27 R (t +2.5), spouštěč sám OOS +0.11 R); režimy: býčí, medvědí, boční, panika; nahradila Kombinace: Průraz s objemem 55 2.5 + režim side · 1H short

## Combo strategie v registru (10 aktivních, limit 10)

| Strategie | Stav | OOS Ø R (t) | HOLDOUT Ø R (t) | Spouštěč sám OOS | Režimy | Papír |
|---|---|---|---|---|---|---|
| Kombinace: Bollinger průraz 20 2.5 + trend EMA100 · 1H long | papír | +0,18 (+2,6) | +0,33 (+2,3) | +0,11 | býčí, medvědí, boční | 0 obch., Ø – R |
| Kombinace: Bollinger průraz 20 2.5 + ATR pctl ≥ 0,3 · 1H long | papír | +0,22 (+3,4) | +0,32 (+2,8) | +0,11 | býčí, medvědí, boční, panika | 14 obch., Ø -0,07 R |
| Kombinace: Bollinger průraz 20 2.5 + ATR pctl ≥ 0,7 · 1H long | papír | +0,26 (+2,7) | +0,38 (+2,7) | +0,11 | býčí, medvědí, boční, panika | 0 obch., Ø – R |
| Kombinace: Bollinger průraz 50 2.5 + trend EMA200 · 2H long | papír | +0,58 (+2,2) | +0,75 (+2,3) | +0,46 | býčí, medvědí, boční, panika | 0 obch., Ø – R |
| Kombinace: Bollinger průraz 50 2.5 + denní 50 · 2H long | papír | +0,60 (+2,2) | +1,25 (+2,8) | +0,46 | býčí, boční, panika | 0 obch., Ø – R |
| Kombinace: Bollinger průraz 50 2.5 + F&G ≥ 40 · 2H long | papír | +0,52 (+2,2) | +1,47 (+3,3) | +0,46 | býčí, medvědí, boční, panika | 0 obch., Ø – R |
| Kombinace: Bollinger průraz 50 2.5 + režim notpanic · 4H short | papír | +0,33 (+3,3) | +0,24 (+2,7) | +0,20 | býčí, medvědí, boční | 0 obch., Ø – R |
| Kombinace: Bollinger průraz 20 2.0 + trend EMA200 · 1H long | papír | +0,15 (+2,7) | +0,20 (+2,3) | +0,09 | býčí, medvědí, boční, panika | 0 obch., Ø – R |
| Kombinace: Bollinger průraz 20 2.5 + trend EMA200 · 4H long | papír | +0,48 (+2,2) | +0,67 (+2,5) | +0,33 | býčí, medvědí, boční, panika | 0 obch., Ø – R |
| Kombinace: Bollinger průraz 20 2.5 + ATR pctl ≥ 0,5 · 1H long | papír | +0,28 (+3,7) | +0,27 (+2,5) | +0,11 | býčí, medvědí, boční, panika | 0 obch., Ø – R |

## Top 10 kombinací (podle min(OOS t, HOLDOUT t), všechny díly)

| Díl | TF | Kombinace | Výstup · směr | IS Ø R (t) | OOS Ø R (t) | HOLDOUT Ø R (t) | p95 náhody OOS / HOLD | Spouštěč sám OOS | Obchodů IS/OOS/HOLD | Výsledek |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 1H | Bollinger průraz 20 2.5 + ATR pctl ≥ 0,3 | opp · long | +0,19 (+4,3) | +0,22 (+3,4) | +0,32 (+2,8) | +0,04 / +0,04 | +0,11 | 2462/773/779 | ✅ prošlo |
| 17 | 12H | MACD 5 35 5 signal + RSI ≥ 45 + ATR pctl ≤ 0,3 | opp · long | +0,52 (+4,5) | +0,35 (+2,7) | +0,45 (+2,7) | +0,44 / +0,54 | +0,16 | 451/156/152 | ❌ pod p95 náhody |
| 5 | 4H | Bollinger průraz 50 2.5 + režim notpanic | target · short | +0,14 (+2,5) | +0,33 (+3,3) | +0,24 (+2,7) | +0,14 / +0,16 | +0,20 | 452/154/188 | ✅ prošlo |
| 2 | 1H | Bollinger průraz 20 2.5 + ATR pctl ≥ 0,7 | opp · long | +0,24 (+3,9) | +0,26 (+2,7) | +0,38 (+2,7) | +0,13 / +0,05 | +0,11 | 1116/349/393 | ✅ prošlo |
| 2 | 1H | Bollinger průraz 20 2.5 + ATR pctl ≥ 0,5 | opp · long | +0,27 (+5,0) | +0,29 (+3,7) | +0,29 (+2,6) | +0,09 / +0,04 | +0,11 | 1738/533/588 | ✅ prošlo |
| 5 | 4H | Bollinger průraz 50 2.5 + trend EMA50 | target · short | +0,11 (+2,1) | +0,23 (+2,6) | +0,25 (+2,8) | +0,10 / +0,21 | +0,20 | 535/192/189 | ❌ neporáží spouštěč o 0,05 R |
| 16 | 6H | Cena × průměr sma 20 + RSI ≥ 50 + ATR pctl ≤ 0,3 | opp · long | +0,38 (+4,4) | +0,26 (+2,5) | +0,43 (+2,9) | +0,11 / +0,44 | +0,15 | 807/297/318 | ❌ pod p95 náhody |
| 2 | 1H | Bollinger průraz 20 2.5 + MACD zero | opp · long | +0,23 (+5,5) | +0,15 (+2,5) | +0,25 (+2,5) | +0,08 / +0,05 | +0,11 | 3130/1018/926 | ❌ neporáží spouštěč o 0,05 R |
| 16 | 6H | Cena × průměr sma 20 + RSI ≥ 45 + ATR pctl ≤ 0,3 | opp · long | +0,33 (+4,6) | +0,21 (+2,6) | +0,29 (+2,5) | +0,12 / +0,35 | +0,15 | 1128/409/416 | ❌ pod p95 náhody |
| 6 | 4H | Průraz s objemem 20 2.5 + F&G ≤ 30 | target · short | +0,31 (+2,5) | +0,29 (+2,5) | +0,53 (+2,4) | +0,25 / +0,19 | +0,19 | 90/110/32 | ❌ málo obchodů |

## Co filtry dělají se spouštěči (páry, průměr přes spouštěče)

| TF | Filtr | Spouštěčů | Ø zlepšení IS | Ø zlepšení OOS | Podíl OOS zlepšení > 0 | Splnilo základní pravidlo |
|---|---|---|---|---|---|---|
| 12H | atrhi:0.3 | 10 | -0,10 | -0,02 | 33% | 0 |
| 12H | atrhi:0.5 | 10 | -0,06 | -0,01 | 17% | 0 |
| 12H | atrhi:0.7 | 10 | -0,01 | -0,05 | 17% | 0 |
| 12H | atrlo:0.3 | 10 | +0,17 | +0,15 | 100% | 0 |
| 12H | atrlo:0.5 | 10 | +0,07 | +0,06 | 83% | 0 |
| 12H | atrlo:0.7 | 10 | +0,03 | +0,06 | 92% | 0 |
| 12H | d:200 | 10 | +0,11 | -0,08 | 33% | 0 |
| 12H | d:50 | 10 | +0,08 | +0,04 | 50% | 0 |
| 12H | ema:100 | 10 | +0,05 | +0,01 | 50% | 0 |
| 12H | ema:200 | 10 | +0,09 | -0,08 | 33% | 0 |
| 12H | ema:50 | 10 | +0,09 | +0,07 | 67% | 0 |
| 12H | fng:30 | 10 | -0,28 | -0,25 | 50% | 0 |
| 12H | fng:45 | 10 | -0,21 | -0,26 | 50% | 0 |
| 12H | fng:60 | 10 | -0,09 | -0,20 | 50% | 0 |
| 12H | fngg:40 | 10 | +0,12 | -0,02 | 42% | 0 |
| 12H | fngg:55 | 10 | +0,15 | +0,02 | 58% | 0 |
| 12H | fngg:70 | 10 | +0,30 | +0,06 | 58% | 0 |
| 12H | macd:sig | 12 | +0,03 | +0,01 | 43% | 1 |
| 12H | macd:zero | 11 | +0,09 | +0,07 | 69% | 2 |
| 12H | reg:notpanic | 10 | -0,00 | +0,17 | 100% | 2 |
| 12H | reg:side | 10 | +0,01 | +0,27 | 67% | 0 |
| 12H | reg:trend | 10 | +0,08 | +0,07 | 58% | 0 |
| 12H | rsi:45 | 10 | +0,02 | +0,01 | 42% | 0 |
| 12H | rsi:50 | 10 | +0,06 | +0,03 | 67% | 0 |
| 12H | rsi:55 | 10 | +0,13 | +0,12 | 67% | 0 |
| 12H | rsi:60 | 10 | +0,26 | +0,11 | 58% | 0 |
| 12H | rsix:60 | 10 | -0,24 | -0,13 | 42% | 0 |
| 12H | rsix:70 | 10 | -0,03 | -0,03 | 33% | 0 |
| 12H | rsix:80 | 10 | +0,00 | +0,00 | 17% | 0 |
| 12H | vol:1 | 10 | +0,08 | +0,14 | 83% | 0 |
| 12H | vol:1.5 | 10 | +0,22 | +0,20 | 58% | 0 |
| 12H | vol:2 | 10 | +0,41 | +0,36 | 50% | 0 |
| 1D | atrhi:0.3 | 8 | -0,08 | -0,11 | 22% | 0 |
| 1D | atrhi:0.5 | 8 | -0,23 | -0,23 | 22% | 0 |
| 1D | atrhi:0.7 | 8 | -0,19 | -0,38 | 11% | 0 |
| 1D | atrlo:0.3 | 8 | +0,11 | +0,22 | 67% | 0 |
| 1D | atrlo:0.5 | 8 | +0,11 | +0,22 | 56% | 0 |
| 1D | atrlo:0.7 | 8 | +0,04 | +0,16 | 89% | 0 |
| 1D | d:200 | 8 | +0,10 | -0,19 | 11% | 0 |
| 1D | d:50 | 8 | +0,00 | -0,13 | 11% | 0 |
| 1D | ema:100 | 8 | +0,02 | -0,17 | 11% | 0 |
| 1D | ema:200 | 8 | +0,11 | -0,19 | 0% | 0 |
| 1D | ema:50 | 8 | +0,00 | -0,07 | 33% | 0 |
| 1D | fng:30 | 8 | -0,27 | -0,28 | 44% | 0 |
| 1D | fng:45 | 8 | -0,16 | -0,21 | 44% | 0 |
| 1D | fng:60 | 8 | -0,09 | -0,13 | 44% | 0 |
| 1D | fngg:40 | 10 | +0,14 | +0,00 | 55% | 1 |
| 1D | fngg:55 | 10 | +0,13 | +0,07 | 64% | 0 |
| 1D | fngg:70 | 8 | +0,28 | +0,18 | 56% | 0 |
| 1D | macd:sig | 8 | +0,04 | -0,01 | 56% | 0 |
| 1D | macd:zero | 8 | -0,03 | -0,03 | 44% | 0 |
| 1D | reg:notpanic | 8 | -0,00 | +0,18 | 100% | 0 |
| 1D | reg:side | 8 | +0,09 | +0,02 | 56% | 0 |
| 1D | reg:trend | 8 | +0,02 | -0,01 | 44% | 0 |
| 1D | rsi:45 | 8 | +0,05 | -0,00 | 11% | 0 |
| 1D | rsi:50 | 8 | +0,07 | +0,06 | 44% | 0 |
| 1D | rsi:55 | 8 | +0,11 | +0,11 | 33% | 0 |
| 1D | rsi:60 | 8 | +0,29 | -0,10 | 33% | 0 |
| 1D | rsix:60 | 8 | -0,08 | +0,03 | 67% | 0 |
| 1D | rsix:70 | 8 | -0,01 | -0,00 | 44% | 0 |
| 1D | rsix:80 | 8 | -0,00 | -0,00 | 11% | 0 |
| 1D | vol:1 | 8 | +0,12 | +0,17 | 56% | 0 |
| 1D | vol:1.5 | 8 | +0,14 | +0,49 | 78% | 0 |
| 1D | vol:2 | 8 | +0,22 | +1,16 | 89% | 0 |
| 1H | atrhi:0.3 | 10 | +0,00 | +0,03 | 69% | 4 |
| 1H | atrhi:0.5 | 11 | +0,05 | +0,04 | 63% | 5 |
| 1H | atrhi:0.7 | 11 | +0,06 | +0,12 | 70% | 7 |
| 1H | atrlo:0.3 | 9 | +0,05 | -0,06 | 42% | 0 |
| 1H | atrlo:0.5 | 9 | +0,00 | -0,05 | 33% | 1 |
| 1H | atrlo:0.7 | 9 | +0,02 | -0,05 | 42% | 0 |
| 1H | d:200 | 9 | +0,09 | -0,03 | 42% | 0 |
| 1H | d:50 | 9 | +0,18 | -0,04 | 25% | 0 |
| 1H | ema:100 | 11 | +0,09 | -0,00 | 44% | 3 |
| 1H | ema:200 | 11 | +0,12 | +0,03 | 48% | 5 |
| 1H | ema:50 | 10 | -0,01 | -0,01 | 38% | 2 |
| 1H | fng:30 | 9 | -0,27 | -0,07 | 42% | 0 |
| 1H | fng:45 | 9 | -0,17 | +0,04 | 83% | 0 |
| 1H | fng:60 | 9 | -0,13 | -0,06 | 58% | 0 |
| 1H | fngg:40 | 9 | +0,11 | -0,04 | 25% | 0 |
| 1H | fngg:55 | 9 | +0,26 | -0,11 | 33% | 1 |
| 1H | fngg:70 | 9 | +0,48 | -0,08 | 8% | 0 |
| 1H | macd:sig | 9 | -0,01 | -0,01 | 33% | 0 |
| 1H | macd:zero | 9 | -0,01 | +0,01 | 67% | 0 |
| 1H | reg:notpanic | 13 | -0,26 | +0,13 | 100% | 8 |
| 1H | reg:side | 10 | -0,05 | +0,05 | 60% | 3 |
| 1H | reg:trend | 9 | +0,17 | +0,15 | 83% | 0 |
| 1H | rsi:45 | 9 | -0,00 | -0,00 | 0% | 0 |
| 1H | rsi:50 | 9 | +0,00 | +0,00 | 42% | 0 |
| 1H | rsi:55 | 9 | -0,01 | -0,00 | 33% | 0 |
| 1H | rsi:60 | 9 | +0,03 | -0,03 | 25% | 0 |
| 1H | rsix:60 | 10 | -0,17 | +0,05 | 56% | 2 |
| 1H | rsix:70 | 10 | -0,02 | -0,04 | 40% | 0 |
| 1H | rsix:80 | 9 | -0,00 | +0,01 | 42% | 0 |
| 1H | vol:1 | 9 | +0,04 | -0,02 | 42% | 0 |
| 1H | vol:1.5 | 9 | +0,06 | -0,04 | 42% | 0 |
| 1H | vol:2 | 9 | +0,08 | -0,01 | 50% | 0 |
| 2H | atrhi:0.3 | 12 | +0,02 | +0,12 | 69% | 2 |
| 2H | atrhi:0.5 | 12 | -0,01 | +0,24 | 54% | 2 |
| 2H | atrhi:0.7 | 12 | +0,01 | +0,31 | 69% | 0 |
| 2H | atrlo:0.3 | 11 | +0,07 | -0,19 | 33% | 0 |
| 2H | atrlo:0.5 | 11 | +0,11 | -0,13 | 50% | 0 |
| 2H | atrlo:0.7 | 11 | +0,05 | -0,03 | 50% | 0 |
| 2H | d:200 | 12 | +0,11 | +0,03 | 46% | 1 |
| 2H | d:50 | 12 | +0,19 | -0,03 | 38% | 2 |
| 2H | ema:100 | 12 | +0,09 | -0,00 | 54% | 0 |
| 2H | ema:200 | 12 | +0,16 | +0,05 | 69% | 2 |
| 2H | ema:50 | 11 | +0,04 | +0,00 | 58% | 0 |
| 2H | fng:30 | 11 | -0,38 | -0,21 | 25% | 0 |
| 2H | fng:45 | 11 | -0,22 | -0,23 | 25% | 0 |
| 2H | fng:60 | 11 | -0,17 | -0,21 | 50% | 0 |
| 2H | fngg:40 | 12 | +0,16 | -0,03 | 46% | 1 |
| 2H | fngg:55 | 12 | +0,30 | -0,02 | 54% | 0 |
| 2H | fngg:70 | 11 | +0,64 | -0,01 | 50% | 0 |
| 2H | macd:sig | 11 | +0,01 | +0,05 | 83% | 0 |
| 2H | macd:zero | 11 | +0,01 | +0,02 | 58% | 0 |
| 2H | reg:notpanic | 14 | -0,03 | +0,16 | 100% | 4 |
| 2H | reg:side | 11 | -0,06 | +0,23 | 75% | 0 |
| 2H | reg:trend | 12 | +0,19 | +0,27 | 62% | 1 |
| 2H | rsi:45 | 11 | +0,00 | +0,00 | 8% | 0 |
| 2H | rsi:50 | 11 | +0,00 | +0,00 | 17% | 0 |
| 2H | rsi:55 | 11 | +0,02 | +0,03 | 58% | 1 |
| 2H | rsi:60 | 11 | +0,09 | +0,07 | 50% | 0 |
| 2H | rsix:60 | 11 | -0,49 | +0,25 | 33% | 0 |
| 2H | rsix:70 | 11 | -0,07 | -0,11 | 17% | 0 |
| 2H | rsix:80 | 11 | -0,02 | +0,01 | 50% | 0 |
| 2H | vol:1 | 11 | +0,05 | +0,04 | 50% | 0 |
| 2H | vol:1.5 | 11 | +0,11 | +0,05 | 50% | 0 |
| 2H | vol:2 | 11 | +0,15 | +0,05 | 67% | 0 |
| 4H | atrhi:0.3 | 11 | -0,05 | +0,09 | 42% | 0 |
| 4H | atrhi:0.5 | 11 | -0,06 | +0,14 | 50% | 0 |
| 4H | atrhi:0.7 | 11 | -0,06 | +0,38 | 42% | 0 |
| 4H | atrlo:0.3 | 11 | +0,06 | -0,08 | 50% | 0 |
| 4H | atrlo:0.5 | 11 | +0,05 | -0,08 | 50% | 0 |
| 4H | atrlo:0.7 | 11 | +0,04 | -0,09 | 58% | 0 |
| 4H | d:200 | 11 | +0,08 | -0,03 | 25% | 0 |
| 4H | d:50 | 11 | +0,09 | -0,07 | 25% | 0 |
| 4H | ema:100 | 12 | +0,10 | +0,08 | 57% | 1 |
| 4H | ema:200 | 12 | +0,14 | +0,06 | 50% | 3 |
| 4H | ema:50 | 11 | +0,09 | -0,01 | 50% | 0 |
| 4H | fng:30 | 13 | -0,25 | -0,13 | 50% | 1 |
| 4H | fng:45 | 15 | -0,17 | -0,15 | 62% | 0 |
| 4H | fng:60 | 13 | -0,10 | -0,09 | 50% | 1 |
| 4H | fngg:40 | 11 | +0,11 | -0,02 | 33% | 0 |
| 4H | fngg:55 | 11 | +0,17 | -0,10 | 58% | 0 |
| 4H | fngg:70 | 11 | +0,38 | +0,05 | 50% | 0 |
| 4H | macd:sig | 11 | +0,00 | +0,03 | 58% | 0 |
| 4H | macd:zero | 11 | +0,06 | +0,01 | 42% | 0 |
| 4H | reg:notpanic | 11 | -0,02 | +0,17 | 92% | 2 |
| 4H | reg:side | 11 | +0,04 | +0,15 | 75% | 0 |
| 4H | reg:trend | 11 | +0,09 | +0,10 | 58% | 0 |
| 4H | rsi:45 | 11 | +0,02 | +0,01 | 33% | 0 |
| 4H | rsi:50 | 11 | +0,03 | +0,04 | 50% | 0 |
| 4H | rsi:55 | 11 | +0,07 | +0,05 | 33% | 0 |
| 4H | rsi:60 | 11 | +0,12 | +0,13 | 58% | 0 |
| 4H | rsix:60 | 11 | -0,02 | -0,29 | 17% | 0 |
| 4H | rsix:70 | 11 | -0,05 | +0,07 | 75% | 0 |
| 4H | rsix:80 | 11 | +0,00 | +0,02 | 67% | 0 |
| 4H | vol:1 | 11 | +0,06 | +0,07 | 58% | 0 |
| 4H | vol:1.5 | 11 | +0,15 | +0,08 | 42% | 0 |
| 4H | vol:2 | 11 | +0,17 | +0,18 | 50% | 0 |
| 6H | atrhi:0.3 | 12 | -0,48 | +0,11 | 50% | 0 |
| 6H | atrhi:0.5 | 12 | -0,54 | +0,18 | 50% | 0 |
| 6H | atrhi:0.7 | 12 | -0,62 | +0,32 | 50% | 0 |
| 6H | atrlo:0.3 | 12 | +0,69 | -0,07 | 50% | 0 |
| 6H | atrlo:0.5 | 12 | +0,35 | -0,07 | 50% | 0 |
| 6H | atrlo:0.7 | 12 | +0,20 | -0,06 | 50% | 0 |
| 6H | d:200 | 12 | -0,12 | -0,08 | 25% | 0 |
| 6H | d:50 | 12 | +0,59 | -0,02 | 25% | 0 |
| 6H | ema:100 | 13 | +0,60 | +0,01 | 54% | 0 |
| 6H | ema:200 | 13 | +0,55 | -0,01 | 38% | 2 |
| 6H | ema:50 | 12 | -0,19 | +0,02 | 33% | 0 |
| 6H | fng:30 | 12 | -0,60 | -0,20 | 50% | 0 |
| 6H | fng:45 | 12 | -0,58 | -0,18 | 50% | 0 |
| 6H | fng:60 | 12 | -0,52 | -0,16 | 42% | 0 |
| 6H | fngg:40 | 12 | +0,27 | -0,01 | 42% | 0 |
| 6H | fngg:55 | 12 | +0,58 | -0,03 | 50% | 0 |
| 6H | fngg:70 | 12 | +1,36 | +0,09 | 67% | 0 |
| 6H | macd:sig | 12 | +0,15 | +0,00 | 42% | 0 |
| 6H | macd:zero | 12 | -0,20 | -0,00 | 25% | 0 |
| 6H | reg:notpanic | 12 | -0,29 | +0,14 | 83% | 1 |
| 6H | reg:side | 12 | -0,29 | -0,00 | 50% | 0 |
| 6H | reg:trend | 13 | -0,02 | +0,13 | 62% | 2 |
| 6H | rsi:45 | 14 | -0,26 | +0,00 | 21% | 0 |
| 6H | rsi:50 | 14 | -0,22 | +0,01 | 29% | 1 |
| 6H | rsi:55 | 14 | -0,12 | +0,04 | 36% | 0 |
| 6H | rsi:60 | 12 | -0,26 | +0,26 | 75% | 0 |
| 6H | rsix:60 | 12 | -0,15 | -0,23 | 25% | 0 |
| 6H | rsix:70 | 12 | -0,02 | +0,06 | 83% | 0 |
| 6H | rsix:80 | 12 | +0,00 | +0,01 | 67% | 0 |
| 6H | vol:1 | 12 | +0,50 | +0,13 | 75% | 0 |
| 6H | vol:1.5 | 12 | +1,22 | +0,20 | 92% | 1 |
| 6H | vol:2 | 12 | +2,34 | +0,29 | 75% | 0 |

## Proč neprošly (nejčastější důvody)

- pod p95 náhody: 3823×
- OOS t < 2: 3041×
- neporáží spouštěč o 0,05 R: 2584×
- HOLDOUT ≤ 0: 1530×
- OOS ≤ 0: 591×
- málo obchodů: 529×
- IS ≤ 0: 226×
- reg: bez zlepšení v IS: 7×

## Plán studie

Páry spouštěč + 1 filtr (každý TF ve dvou skupinách filtrů) → nejlepší páry podle IS + druhý filtr → citlivost sousedních parametrů spouštěče. Pak znovu na čerstvých datech. Funding/OI zatím chybí historická data.

Povyšování a vyřazování combo strategií dělá laboratoř (`research/lab.py`) podle papírových výsledků.
