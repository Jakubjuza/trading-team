# Downtown – divoké strategie (jen papír)

Aktualizováno 2026-12-21 05:22 UTC skriptem `research/downtown.py` (pravidla stanovená předem v hlavičce).
Oddělené od desku: na skener, registr, riziko ani peníze nesahá. Každá strategie má papírový účet 1 000 USDT,
páku, reinvestici a skutečnou likvidaci; po bankrotu se vloží nových 1 000 USDT. Nejde o finanční poradenství.

## Zpětný test od 2023-01-01 (Kronos ×10 až od 1. 9. 2025)

| Strategie | Páka | Vloženo | Účet teď | Max. účet | Čistě | Max propad | Likvidace | Bankroty | Obchodů | Výher | Nejlepší měsíc | Nejhorší měsíc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Scalper 15m ×20 | 20× | 197 000 | 416 | 1 677 | -196 584 (-99.8 %) | -93.8 % | 0 | 196 | 13970 | 38.6 % | -78.2 % | -97.9 % |
| Průraz ×25 | 25× | 141 000 | 2 204 | 37 939 | -138 796 (-98.4 %) | -99.6 % | 11 | 140 | 2500 | 24.6 % | 193.4 % | -98.7 % |
| Knock-out ×50 | 50× | 229 000 | 973 | 71 135 | -228 027 (-99.6 %) | -99.8 % | 0 | 228 | 2034 | 23.0 % | -23.6 % | -98.1 % |
| Martingale ×10 | 10× | 1 000 | 210 | 1 013 | -790 (-79.0 %) | -81.0 % | 0 | 0 | 1832 | 46.1 % | 1.9 % | -23.8 % |
| Lovec propadů ×15 | 15× | 12 000 | 206 | 3 249 | -11 794 (-98.3 %) | -96.8 % | 2 | 11 | 283 | 42.0 % | 73.1 % | -83.9 % |
| Rotace hybnosti ×5 | 5× | 13 000 | 131 | 314 458 | -12 869 (-99.0 %) | -99.8 % | 1 | 12 | 2571 | 40.5 % | 3991.9 % | -99.7 % |
| Kronos ×10 | 10× | 33 000 | 941 | 2 225 | -32 059 (-97.1 %) | -93.9 % | 3 | 32 | 4643 | 43.3 % | -69.9 % | -96.1 % |
| Týdenní hybnost ×3 | 3× | 3 000 | 292 | 14 270 | -2 708 (-90.3 %) | -98.7 % | 1 | 2 | 224 | 45.5 % | 848.9 % | -94.6 % |
| Squeeze průraz ×10 | 10× | 10 000 | 118 | 13 899 | -9 882 (-98.8 %) | -99.3 % | 0 | 9 | 887 | 27.6 % | 362.2 % | -84.6 % |
| BTC ×3, jen drž | 3× | 1 000 | 4 955 | 19 821 | 3 955 (395.5 %) | -78.0 % | 0 | 0 | 0 | – | 116.3 % | -34.1 % |

Roky (čistá křivka, % za rok):

- **Scalper 15m ×20**: 2023: -97.7 %, 2024: -99.3 %, 2025: -99.4 %, 2026: -99.1 %
- **Průraz ×25**: 2023: -97.7 %, 2024: -99.8 %, 2025: -95.1 %, 2026: -91.5 %
- **Knock-out ×50**: 2023: -99.2 %, 2024: -98.6 %, 2025: -99.7 %, 2026: -97.1 %
- **Martingale ×10**: 2023: -19.8 %, 2024: -40.9 %, 2025: -21.0 %, 2026: -43.9 %
- **Lovec propadů ×15**: 2023: -80.8 %, 2024: -87.9 %, 2025: -96.3 %, 2026: -93.4 %
- **Rotace hybnosti ×5**: 2023: 2391.3 %, 2024: -89.7 %, 2025: -98.6 %, 2026: -96.9 %
- **Kronos ×10**: 2025: -97.3 %, 2026: -96.0 %
- **Týdenní hybnost ×3**: 2023: 270.2 %, 2024: -7.2 %, 2025: -79.8 %, 2026: -73.4 %
- **Squeeze průraz ×10**: 2023: -91.4 %, 2024: -91.7 %, 2025: -59.9 %, 2026: -96.4 %
- **BTC ×3, jen drž**: 2023: 433.4 %, 2024: 168.2 %, 2025: -9.8 %, 2026: -61.6 %

## Živý papír od 2026-11-07

| Strategie | Účet | Čistě | Obchodů | Likvidace | Otevřená pozice |
|---|---:|---:|---:|---:|---|
| Scalper 15m ×20 | 565 | -8 435 | 502 | 0 | SOL short od 2026-12-21T05:00 |
| Průraz ×25 | 2 204 | -796 | 54 | 1 | XRP short od 2026-12-20T23:00 |
| Knock-out ×50 | 520 | -3 480 | 30 | 0 | – |
| Martingale ×10 | 940 | -60 | 140 | 0 | BTC long od 2026-12-21T03:00 |
| Lovec propadů ×15 | 202 | -798 | 9 | 0 | – |
| Rotace hybnosti ×5 | 1 287 | -713 | 80 | 0 | – |
| Kronos ×10 | 941 | -3 059 | 514 | 1 | – |
| Týdenní hybnost ×3 | 1 000 | 0 | 0 | 0 | – |
| Squeeze průraz ×10 | 112 | -888 | 30 | 0 | ETH short od 2026-12-20T23:00 |
| BTC ×3, jen drž | 483 | -1 517 | 1 | 1 | BTC long od 2026-12-03T16:00 |

## Dispečer fází

Agent, který strategie nasazuje jen ve fázích trhu, kde dřív vydělávaly: [reports/downtown_dispatch.md](downtown_dispatch.md), výzkum v [reports/downtown_regimes.md](downtown_regimes.md).
