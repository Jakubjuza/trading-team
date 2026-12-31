# Vyhodnocení skeneru 2026-12-31 08:12 UTC

Náklady: poplatek 0.1 % + skluz 0.05 % na stranu (≈ 0.30 % ceny za celý obchod). Výsledky v R po nákladech.

## Odeslané signály (11)

- BTC/USDT 1h short 2026-10-24T16:00 (stop 0.21 %): T2, +7.93 R za 1 svíček
- ETH/USDT 1d short 2026-10-29T00:00 (stop 8.03 %): stop, -1.04 R za 6 svíček
- SOL/USDT 1d short 2026-10-29T00:00 (stop 8.68 %): time, +2.29 R za 20 svíček
- XRP/USDT 1d short 2026-10-29T00:00 (stop 13.56 %): time, +1.78 R za 20 svíček
- DOGE/USDT 1d short 2026-10-29T00:00 (stop 8.48 %): time, +2.27 R za 20 svíček
- SOL/USDT 1d short 2026-11-05T00:00 (stop 10.49 %): time, +1.99 R za 20 svíček
- LINK/USDT 1d short 2026-11-28T00:00 (stop 7.95 %): time, +1.81 R za 20 svíček
- LINK/USDT 1d short 2026-12-01T00:00 (stop 6.12 %): time, +2.10 R za 20 svíček
- AVAX/USDT 1d short 2026-12-20T00:00 (stop 4.52 %): open, +0.90 R za 11 svíček
- SOL/USDT 1d short 2026-12-21T00:00 (stop 6.56 %): stop, -1.05 R za 1 svíček
- SOL/USDT 1d short 2026-12-26T00:00 (stop 5.03 %): open, -0.32 R za 5 svíček

Uzavřené: {'n': 9, 'win': 77.8, 'avg_r': 2.01, 'ci': 1.696, 'sum_r': 18.09, 'max_dd_r': 1.05}

## Verdikty desku vs. výsledek

| Skupina | Uzavřené obchody | Win % | Ø R | Σ R |
|---|---|---|---|---|
| schváleno (A/B) | 0 | 0.0 | +0.000 | +0.00 |
| zamítnuto (C/NO_TRADE) | 8 | 75.0 | +1.270 | +10.16 |
| neanalyzováno (SKIPPED) | 1 | 100.0 | +7.929 | +7.93 |
| bez verdiktu | 0 | 0.0 | +0.000 | +0.00 |

Desk přidává hodnotu, jen když „schváleno (A/B)“ dlouhodobě vychází lépe než „zamítnuto“.

## Backtest aktuálního nastavení (BTC/USDT 17291 svíček, ETH/USDT 17289 svíček, SOL/USDT 17291 svíček, XRP/USDT 17291 svíček, ADA/USDT 17289 svíček, LINK/USDT 17289 svíček, AVAX/USDT 17291 svíček, DOGE/USDT 17291 svíček)

| | Obchody | Win % | Ø R (95% CI) | Σ R | Max DD (R) | Náhodné Ø R | Výhoda |
|---|---|---|---|---|---|---|---|
| BTC/USDT | 104 | 41.3 | +0.025 ± 0.298 | +2.6 | 12.92 | -0.233 | +0.258 |
| ETH/USDT | 113 | 37.2 | +0.058 ± 0.330 | +6.5 | 15.57 | -0.199 | +0.257 |
| SOL/USDT | 143 | 35.7 | +0.072 ± 0.311 | +10.3 | 16.05 | -0.206 | +0.278 |
| XRP/USDT | 116 | 35.3 | -0.015 ± 0.309 | -1.7 | 14.03 | -0.140 | +0.125 |
| ADA/USDT | 115 | 35.7 | -0.001 ± 0.341 | -0.2 | 19.46 | -0.169 | +0.168 |
| LINK/USDT | 105 | 39.0 | +0.122 ± 0.368 | +12.8 | 12.08 | -0.154 | +0.276 |
| AVAX/USDT | 113 | 33.6 | +0.134 ± 0.381 | +15.2 | 21.46 | -0.119 | +0.253 |
| DOGE/USDT | 120 | 29.2 | -0.023 ± 0.352 | -2.8 | 22.21 | -0.120 | +0.097 |
| **celkem** | 929 | 35.7 | +0.046 ± 0.119 | +42.8 | 77.84 | -0.168 | +0.214 |
| in-sample 70 % | 684 | 34.2 | +0.017 ± 0.139 | +11.9 | 77.84 | -0.144 | +0.161 |
| out-of-sample 30 % | 246 | 39.8 | +0.121 ± 0.228 | +29.7 | 19.63 | -0.173 | +0.294 |

## Strategie (celá historie, in-sample 70 % / out-of-sample 30 %)

| Strategie | Obchody | Ø R celkem | IS Ø R | OOS Ø R (95% CI) | Náhodné (OOS) |
|---|---|---|---|---|---|
| donchian_1d | 635 | +0.391 | +0.468 | +0.181 ± 0.206 | +0.027 |
| pullback_1d | 655 | +0.308 | +0.386 | +0.153 ± 0.198 | +0.058 |

## Mince zvlášť (IS / OOS Ø R)

| Mince | donchian_1d | pullback_1d |
|---|---|---|
| BTC/USDT | +0.46 (n=75) / +0.23 (n=24) | +0.50 (n=67) / -0.21 (n=36) |
| ETH/USDT | +0.49 (n=60) / +0.63 (n=20) | +0.58 (n=59) / +0.36 (n=24) |
| SOL/USDT | +0.64 (n=43) / +0.21 (n=18) | +0.34 (n=46) / -0.10 (n=19) |
| XRP/USDT | +0.37 (n=61) / -0.07 (n=25) | +0.08 (n=50) / +0.45 (n=29) |
| ADA/USDT | +0.56 (n=58) / -0.05 (n=27) | +0.45 (n=61) / +0.11 (n=32) |
| LINK/USDT | +0.42 (n=62) / +0.28 (n=23) | +0.30 (n=62) / +0.15 (n=30) |
| AVAX/USDT | +0.55 (n=41) / +0.45 (n=12) | +0.50 (n=32) / +0.28 (n=24) |
| DOGE/USDT | +0.35 (n=64) / +0.01 (n=22) | +0.32 (n=55) / +0.25 (n=30) |

Žádná mince není ztrátová v IS i OOS → žádný ticker se neodebírá.

## Hypotézy (test 31. 12. 2026)

Stav „k testu v rutině“ má v main jen H3. H11, H13, H14 a H20 (stav „k testu“) testovala kontrola 24. 12., její větev ale není v main;
tady jsou přepočítané stejnými skripty (`research/experiments/h3_weekends.py`, `h14_shorts_after_drop.py`, `h11_h13_h20_ensemble.py`).

**H3 `skip_weekends` – neprošla** (IS horší u obou strategií)

| Strategie | Varianta | IS Ø R (n) | OOS Ø R (n) | Náhodné OOS | OOS 1. / 2. pol. |
|---|---|---|---|---|---|
| donchian_1d | dnes | +0,468 (464) | +0,181 ± 0,206 (171) | +0,027 | +0,046 / +0,394 |
| donchian_1d | skip_weekends | +0,459 (405) | +0,282 ± 0,220 (149) | +0,041 | +0,193 / +0,418 |
| pullback_1d | dnes | +0,386 (432) | +0,153 ± 0,198 (224) | +0,058 | +0,206 / +0,105 |
| pullback_1d | skip_weekends | +0,362 (390) | +0,219 ± 0,197 (201) | +0,061 | +0,251 / +0,186 |

OOS je lepší v obou polovinách a na 8/8, resp. 6/8 mincích, ale rozdíl (+0,10 a +0,07 R) je menší než nejistota.
Hypotéza navíc vznikla pohledem na tento OOS úsek, takže to není nezávislý důkaz. H3 už testovalo 17 předchozích kontrol
na téměř stejných datech; výsledek se nedostal do main, proto se test opakoval. Rozhodnout můžou až nové obchody od 26. 10. 2026.

**H14 shorty po propadu BTC ≥ 15 % / 20 dní – neprošla**

| Strategie | IS po propadu / ostatní | OOS po propadu / ostatní | OOS celé strategie dnes → bez nich |
|---|---|---|---|
| donchian_1d | +0,13 (38) / +0,16 (182) | +0,72 (6) / +0,21 (98) | +0,181 → +0,154 |
| pullback_1d | −0,42 (25) / +0,24 (200) | +0,17 (12) / +0,19 (140) | +0,153 → +0,155 |

Vynechání při prazích −10 a −20 % zlepšilo OOS nejvýš o 0,02 R. V OOS je takových shortů málo.

**Ensemble – H11, H13, H20** (Sharpe; H13 a H20 přepočtené na stejnou Ø expozici 17 %)

| Varianta | Celé období | IS | OOS (propad) | Odložený rok (výnos) |
|---|---|---|---|---|
| dnešní ensemble | 1,19 | 1,41 | 1,47 (−15 %) | −1,03 (−10,7 %) |
| H13 pevná váha 1/8 | 1,34 | 1,57 | 1,31 (−18 %) | −1,11 (−9,1 %) |
| H20 škálované držení bez signálu | 0,73 | 0,94 | 1,46 (−9 %) | −1,37 (−17,8 %) |
| H11 kanály 5–360 dní | 1,23 | 1,51 | 1,46 (−15 %) | −1,30 (−12,3 %) |

- H11 neprošla: potřebovala OOS ≥ 1,57.
- H13 prošla podle předem daného OOS kritéria (+0,16), v IS i celém období je ale lepší pevná váha. Ensemble už škáluje, nic se nemění.
- H20 neprošla podle OOS kritéria (+0,01, větší propad); v IS a celém období signál přidává hodně.
- Všechny varianty včetně dnešní jsou v odloženém roce ztrátové.

Netestováno: H15, H16, H17, H18, H21 a H22 (stav jen „k testu“; chtějí jiná data nebo samostatný výzkum). „Čeká na data“ přeskočeno.

## Závěr

- **Config beze změny.** donchian_1d má OOS +0,181 R (nad náhodou +0,154), pullback_1d +0,153 R (nad náhodou +0,095); 95% CI obou zahrnuje nulu.
- brh_1h zůstává vypnutá: OOS +0,121 ± 0,228 R, IS jen +0,017 R.
- **Skutečné signály** (`research/outcomes.jsonl`): denní uzavřené 8, Σ +10,17 R, Ø +1,27 R, 6 v zisku. Vstupy +mtf 10, Σ +26,52 R, jen 3 v zisku;
  zisk nesou tři obchody. Otevřené denní: AVAX 20. 12. a SOL 26. 12. Tabulka signálů nahoře má navíc starý BTC 1h (+7,93 R), který desk přeskočil.
- **Desk:** žádný verdikt A/B, srovnání s C/NO_TRADE zatím nejde. C/NO_TRADE: n=8, Ø +1,27 R; všechno shorty z jednoho klesajícího trhu.
- **Kalibrace scénářů** (neutrální střed; cíl 10 / 50 / 10 %): 4 týdny 13 / 45 / 7, 13 týdnů 14 / 44 / 6, 26 týdnů 11 / 45 / 6 %.
  Zhruba v pásmu, ale posunutá dolů a pomalu se zhoršuje: chyba 0,262 (25. 10.) → 0,328 (24. 12.) → 0,338.

Nejde o finanční poradenství.
