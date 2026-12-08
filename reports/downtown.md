# Downtown – divoké strategie (jen papír)

Aktualizováno 2026-12-08 23:29 UTC skriptem `research/downtown.py` (pravidla stanovená předem v hlavičce).
Oddělené od desku: na skener, registr, riziko ani peníze nesahá. Každá strategie má papírový účet 1 000 USDT,
páku, reinvestici a skutečnou likvidaci; po bankrotu se vloží nových 1 000 USDT. Nejde o finanční poradenství.

## Zpětný test od 2023-01-01 (Kronos ×10 až od 1. 9. 2025)

| Strategie | Páka | Vloženo | Účet teď | Max. účet | Čistě | Max propad | Likvidace | Bankroty | Obchodů | Výher | Nejlepší měsíc | Nejhorší měsíc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Scalper 15m ×20 | 20× | 194 000 | 203 | 1 677 | -193 797 (-99.9 %) | -93.8 % | 0 | 193 | 13825 | 38.7 % | -78.2 % | -97.9 % |
| Průraz ×25 | 25× | 140 000 | 217 | 37 939 | -139 783 (-99.8 %) | -99.6 % | 11 | 139 | 2485 | 24.6 % | 193.4 % | -98.7 % |
| Knock-out ×50 | 50× | 228 000 | 730 | 71 135 | -227 270 (-99.7 %) | -99.8 % | 0 | 227 | 2019 | 22.9 % | -23.6 % | -98.1 % |
| Martingale ×10 | 10× | 1 000 | 209 | 1 013 | -791 (-79.1 %) | -81.0 % | 0 | 0 | 1803 | 46.1 % | 1.9 % | -23.8 % |
| Lovec propadů ×15 | 15× | 12 000 | 188 | 3 249 | -11 812 (-98.4 %) | -96.8 % | 2 | 11 | 282 | 41.8 % | 73.1 % | -83.9 % |
| Rotace hybnosti ×5 | 5× | 13 000 | 171 | 314 458 | -12 829 (-98.7 %) | -99.8 % | 1 | 12 | 2542 | 40.6 % | 3991.9 % | -99.7 % |
| Kronos ×10 | 10× | 32 000 | 1 347 | 2 225 | -30 653 (-95.8 %) | -93.1 % | 3 | 31 | 4498 | 43.3 % | -39.3 % | -96.1 % |
| Týdenní hybnost ×3 | 3× | 3 000 | 292 | 14 270 | -2 708 (-90.3 %) | -98.7 % | 1 | 2 | 224 | 45.5 % | 848.9 % | -94.6 % |
| Squeeze průraz ×10 | 10× | 10 000 | 387 | 13 899 | -9 613 (-96.1 %) | -99.3 % | 0 | 9 | 877 | 27.9 % | 362.2 % | -84.6 % |
| BTC ×3, jen drž | 3× | 1 000 | 5 347 | 19 821 | 4 347 (434.7 %) | -78.0 % | 0 | 0 | 0 | – | 116.3 % | -30.3 % |

Roky (čistá křivka, % za rok):

- **Scalper 15m ×20**: 2023: -97.7 %, 2024: -99.3 %, 2025: -99.4 %, 2026: -99.5 %
- **Průraz ×25**: 2023: -97.7 %, 2024: -99.8 %, 2025: -95.1 %, 2026: -99.1 %
- **Knock-out ×50**: 2023: -99.2 %, 2024: -98.6 %, 2025: -99.7 %, 2026: -97.7 %
- **Martingale ×10**: 2023: -19.8 %, 2024: -40.9 %, 2025: -21.0 %, 2026: -44.2 %
- **Lovec propadů ×15**: 2023: -80.8 %, 2024: -87.9 %, 2025: -96.3 %, 2026: -94.0 %
- **Rotace hybnosti ×5**: 2023: 2391.3 %, 2024: -89.7 %, 2025: -98.6 %, 2026: -95.9 %
- **Kronos ×10**: 2025: -97.3 %, 2026: -94.0 %
- **Týdenní hybnost ×3**: 2023: 270.2 %, 2024: -7.2 %, 2025: -79.8 %, 2026: -73.4 %
- **Squeeze průraz ×10**: 2023: -91.4 %, 2024: -91.7 %, 2025: -59.9 %, 2026: -88.2 %
- **BTC ×3, jen drž**: 2023: 433.4 %, 2024: 168.2 %, 2025: -9.8 %, 2026: -58.5 %

## Živý papír od 2026-11-07

| Strategie | Účet | Čistě | Obchodů | Likvidace | Otevřená pozice |
|---|---:|---:|---:|---:|---|
| Scalper 15m ×20 | 268 | -5 732 | 357 | 0 | – |
| Průraz ×25 | 217 | -1 783 | 39 | 1 | – |
| Knock-out ×50 | 388 | -2 612 | 15 | 0 | – |
| Martingale ×10 | 936 | -64 | 111 | 0 | – |
| Lovec propadů ×15 | 184 | -816 | 8 | 0 | – |
| Rotace hybnosti ×5 | 144 | -856 | 51 | 0 | – |
| Kronos ×10 | 1 347 | -1 653 | 369 | 1 | – |
| Týdenní hybnost ×3 | 1 000 | 0 | 0 | 0 | – |
| Squeeze průraz ×10 | 368 | -632 | 20 | 0 | SOL long od 2026-12-08T19:00 |
| BTC ×3, jen drž | 609 | -1 391 | 1 | 1 | BTC long od 2026-12-03T16:00 |

## Dispečer fází

Agent, který strategie nasazuje jen ve fázích trhu, kde dřív vydělávaly: [reports/downtown_dispatch.md](downtown_dispatch.md), výzkum v [reports/downtown_regimes.md](downtown_regimes.md).
