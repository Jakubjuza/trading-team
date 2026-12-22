# 🤖 AI Lab – strategie vymyšlené AI

Přepočet 2026-12-22T08:51+00:00. Pravidla stanovená předem jsou v hlavičce `research/ai_lab.py`. Jen papír, odděleno od desku; nejde o finanční poradenství.

| Strategie | Typ | IS | OOS | HOLDOUT | Výsledek | Účet od 2024 |
|---|---|---|---|---|---|---|
| Ozvěna BTC | vlastní nápad | -0,038 R (t -1,92, n 2487) | 0,127 R (t 2,61, n 644) | -0,117 R (t -2,33, n 319) | ❌ neprojde | 303,15 USDT |
| Tichý průraz | vlastní nápad | 0,113 R (t 1,3, n 459) | 0,185 R (t 1,07, n 137) | -0,108 R (t -0,78, n 163) | ❌ neprojde | -39,51 USDT |
| Hodiny trhu | vlastní nápad | Sharpe -1,06 | Sharpe -3,74 | Sharpe -6,43 | ❌ neprojde | -810,44 USDT |
| Rotace síly | vlastní nápad | Sharpe 1,05 | Sharpe -0,69 | Sharpe -2,33 | ❌ neprojde | -647,37 USDT |
| Evoluce · vítěz | evoluce | 0,202 R (t 6,77, n 2499) | 0,117 R (t 2,62, n 844) | 0,052 R (t 0,9, n 721) | ✅ projde | 1126,9 USDT |
| AI #3 · rychlé obchody 2–8 h | evoluce · kolo 3 | 0,078 R (t 6,05, n 2233) | 0,068 R (t 2,95, n 599) | 0,069 R (t 2,34, n 392) | ✅ projde | 866,0 USDT |
| AI #6 · vše | evoluce · kolo 6 | 0,179 R (t 6,72, n 3551) | 0,115 R (t 2,87, n 1149) | 0,058 R (t 1,17, n 943) | ✅ projde | 1836,67 USDT |
| AI #8 · rychlé obchody 2–8 h | evoluce · kolo 8 | 0,089 R (t 7,07, n 2467) | 0,065 R (t 2,52, n 610) | 0,057 R (t 1,85, n 396) | ✅ projde | 762,1 USDT |
| AI #10 · jen long | evoluce · kolo 10 | 0,113 R (t 7,06, n 4602) | 0,098 R (t 4,13, n 1484) | 0,037 R (t 1,28, n 1168) | ✅ projde | 3288,48 USDT |
| AI #14 · pomalé obchody 16–32 h | evoluce · kolo 14 | 0,183 R (t 6,72, n 3452) | 0,126 R (t 3,08, n 1099) | 0,059 R (t 1,19, n 915) | ✅ projde | 2133,79 USDT |
| AI #15 · jen long | evoluce · kolo 15 | 0,207 R (t 7,48, n 3374) | 0,112 R (t 2,74, n 1098) | 0,051 R (t 1,01, n 923) | ✅ projde | 1488,22 USDT |
| AI #16 · vše | evoluce · kolo 16 | 0,212 R (t 6,91, n 3093) | 0,134 R (t 3,08, n 993) | 0,087 R (t 1,62, n 831) | ✅ projde | 2687,48 USDT |
| AI #18 · rychlé obchody 2–8 h | evoluce · kolo 18 | 0,092 R (t 6,97, n 2269) | 0,07 R (t 2,57, n 541) | 0,066 R (t 2,04, n 377) | ✅ projde | 780,07 USDT |
| AI #24 · pomalé obchody 16–32 h | evoluce · kolo 24 | 0,22 R (t 7,02, n 2589) | 0,138 R (t 3,19, n 860) | 0,065 R (t 1,19, n 753) | ✅ projde | 1937,81 USDT |
| AI #35 · jen long | evoluce · kolo 35 | 0,126 R (t 7,34, n 3801) | 0,073 R (t 3,01, n 1270) | 0,039 R (t 1,32, n 976) | ✅ projde | 1651,01 USDT |

## Evoluce

Vyzkoušeno 4340 pravidel (populace 200, 30 generací, fitness jen z let 2019–2023). Z 30 nejlepších v učení prošlo ověřením 6; z 30 náhodných pravidel stejné stavby 0.

Vítěz: LONG když stažení ATR14/200 > 60. percentil (0.99) a od EMA200 (ATR) > 70. percentil (2.54) a den v týdnu < 80. percentil (5.00) · stop 3,0 ATR · držení 32 h

| Pravidlo | fitness IS | OOS Ø R (t) | HOLDOUT Ø R (t) |
|---|---|---|---|
| LONG když od EMA200 (ATR) > 50. percentil a stažení ATR14/200 > 70. percentil a stažení ATR14/200 > 50. percentil · stop 3,0 ATR · držení 32 h | 6,53 | 0,074 (2,05) | -0,005 (-0,12) |
| LONG když stažení ATR14/200 > 60. percentil a stažení ATR14/200 > 70. percentil a od EMA200 (ATR) > 50. percentil · stop 3,0 ATR · držení 32 h | 6,53 | 0,074 (2,05) | -0,005 (-0,12) |
| LONG když stažení ATR14/200 > 70. percentil a stažení ATR14/200 > 70. percentil a od EMA200 (ATR) > 50. percentil · stop 3,0 ATR · držení 32 h | 6,53 | 0,074 (2,05) | -0,005 (-0,12) |
| LONG když od EMA200 (ATR) > 30. percentil a stažení ATR14/200 > 70. percentil · stop 3,0 ATR · držení 32 h | 6,5 | 0,029 (0,97) | -0,025 (-0,75) |
| LONG když stažení ATR14/200 > 60. percentil a od EMA200 (ATR) > 70. percentil a den v týdnu < 80. percentil · stop 3,0 ATR · držení 32 h | 6,5 | 0,117 (2,62) | 0,058 (0,99) |
| LONG když od EMA200 (ATR) > 50. percentil a od EMA200 (ATR) > 50. percentil a stažení ATR14/200 > 70. percentil · stop 3,0 ATR · držení 16 h | 6,48 | 0,031 (1,47) | -0,019 (-0,84) |
| LONG když stažení ATR14/200 > 60. percentil a od EMA200 (ATR) > 50. percentil · stop 3,0 ATR · držení 32 h | 6,47 | 0,043 (1,31) | 0,003 (0,07) |
| LONG když RSI 14 > 40. percentil a výnos 4 h (σ) > 90. percentil a od EMA200 (ATR) > 70. percentil · stop 3,0 ATR · držení 32 h | 6,43 | 0,112 (2,53) | 0,065 (1,17) |
| LONG když stažení ATR14/200 > 70. percentil a od EMA200 (ATR) > 40. percentil · stop 3,0 ATR · držení 32 h | 6,42 | 0,053 (1,61) | -0,013 (-0,35) |
| LONG když stažení ATR14/200 > 70. percentil a od EMA200 (ATR) > 30. percentil a stažení ATR14/200 > 70. percentil · stop 3,0 ATR · držení 32 h | 6,4 | 0,029 (0,97) | -0,025 (-0,75) |

## Průběžný výzkum (kola evoluce)

Kol celkem 43, strategií z kol 10/10, další zaměření: pomalé obchody 16–32 h.

| Kolo | Datum | Zaměření | Vyzkoušeno | Prošlo ověřením (náhoda) | Výsledek |
|---|---|---|---|---|---|
| 43 | 2026-12-22 | rychlé obchody 2–8 h | 4589 | 12 (0) | žádné pravidlo neprošlo přísným testem |
| 42 | 2026-12-21 | jen short | 4568 | 2 (0) | žádné pravidlo neprošlo přísným testem |
| 41 | 2026-12-20 | vše | 4488 | 22 (1) | registr plný a kandidát není silnější než nejslabší |
| 40 | 2026-12-19 | jen long | 4177 | 26 (1) | registr plný a kandidát není silnější než nejslabší |
| 39 | 2026-12-18 | pomalé obchody 16–32 h | 4024 | 18 (1) | registr plný a kandidát není silnější než nejslabší |
| 38 | 2026-12-17 | rychlé obchody 2–8 h | 4207 | 16 (0) | žádné pravidlo neprošlo přísným testem |
| 37 | 2026-12-16 | jen short | 4570 | 9 (0) | žádné pravidlo neprošlo přísným testem |
| 36 | 2026-12-15 | vše | 4585 | 12 (0) | žádné pravidlo neprošlo přísným testem |
| 35 | 2026-12-14 | jen long | 4308 | 17 (0) | přidáno místo AI #5 · jen long |
| 34 | 2026-12-13 | pomalé obchody 16–32 h | 3877 | 17 (0) | žádné pravidlo neprošlo přísným testem |
| 33 | 2026-12-12 | rychlé obchody 2–8 h | 4110 | 8 (0) | žádné pravidlo neprošlo přísným testem |
| 32 | 2026-12-11 | jen short | 4677 | 3 (0) | žádné pravidlo neprošlo přísným testem |
| 31 | 2026-12-10 | vše | 4568 | 13 (0) | žádné pravidlo neprošlo přísným testem |
| 30 | 2026-12-09 | jen long | 4229 | 13 (0) | žádné pravidlo neprošlo přísným testem |
| 29 | 2026-12-08 | pomalé obchody 16–32 h | 4131 | 20 (1) | registr plný a kandidát není silnější než nejslabší |
