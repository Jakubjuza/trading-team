# Downtown – divoké strategie (jen papír)

Aktualizováno 2026-12-04 10:15 UTC skriptem `research/downtown.py` (pravidla stanovená předem v hlavičce).
Oddělené od desku: na skener, registr, riziko ani peníze nesahá. Každá strategie má papírový účet 1 000 USDT,
páku, reinvestici a skutečnou likvidaci; po bankrotu se vloží nových 1 000 USDT. Nejde o finanční poradenství.

## Zpětný test od 2023-01-01 (Kronos ×10 až od 1. 9. 2025)

| Strategie | Páka | Vloženo | Účet teď | Max. účet | Čistě | Max propad | Likvidace | Bankroty | Obchodů | Výher | Nejlepší měsíc | Nejhorší měsíc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Scalper 15m ×20 | 20× | 192 000 | 114 | 1 677 | -191 886 (-99.9 %) | -93.8 % | 0 | 191 | 13749 | 38.8 % | -75.3 % | -97.9 % |
| Průraz ×25 | 25× | 139 000 | 1 354 | 37 939 | -137 646 (-99.0 %) | -99.6 % | 10 | 138 | 2479 | 24.6 % | 193.4 % | -98.7 % |
| Knock-out ×50 | 50× | 228 000 | 730 | 71 135 | -227 270 (-99.7 %) | -99.8 % | 0 | 227 | 2019 | 22.9 % | -23.6 % | -98.1 % |
| Martingale ×10 | 10× | 1 000 | 214 | 1 013 | -786 (-78.6 %) | -80.3 % | 0 | 0 | 1780 | 46.2 % | 1.9 % | -23.8 % |
| Lovec propadů ×15 | 15× | 12 000 | 464 | 3 249 | -11 536 (-96.1 %) | -96.8 % | 2 | 11 | 281 | 42.0 % | 73.1 % | -83.9 % |
| Rotace hybnosti ×5 | 5× | 13 000 | 199 | 314 458 | -12 801 (-98.5 %) | -99.8 % | 1 | 12 | 2533 | 40.7 % | 3991.9 % | -99.7 % |
| Kronos ×10 | 10× | 31 000 | 465 | 1 626 | -30 535 (-98.5 %) | -93.1 % | 2 | 30 | 4444 | 43.2 % | -61.9 % | -96.1 % |
| Týdenní hybnost ×3 | 3× | 3 000 | 292 | 14 270 | -2 708 (-90.3 %) | -98.7 % | 1 | 2 | 224 | 45.5 % | 848.9 % | -94.6 % |
| Squeeze průraz ×10 | 10× | 10 000 | 621 | 13 899 | -9 379 (-93.8 %) | -99.3 % | 0 | 9 | 875 | 28.0 % | 362.2 % | -84.6 % |
| BTC ×3, jen drž | 3× | 1 000 | 5 885 | 19 821 | 4 885 (488.5 %) | -70.3 % | 0 | 0 | 0 | – | 116.3 % | -30.3 % |

Roky (čistá křivka, % za rok):

- **Scalper 15m ×20**: 2023: -97.7 %, 2024: -99.3 %, 2025: -99.4 %, 2026: -99.7 %
- **Průraz ×25**: 2023: -97.7 %, 2024: -99.8 %, 2025: -95.1 %, 2026: -94.3 %
- **Knock-out ×50**: 2023: -99.2 %, 2024: -98.6 %, 2025: -99.7 %, 2026: -97.7 %
- **Martingale ×10**: 2023: -19.8 %, 2024: -40.9 %, 2025: -21.0 %, 2026: -42.8 %
- **Lovec propadů ×15**: 2023: -80.8 %, 2024: -87.9 %, 2025: -96.3 %, 2026: -85.2 %
- **Rotace hybnosti ×5**: 2023: 2391.3 %, 2024: -89.7 %, 2025: -98.6 %, 2026: -95.2 %
- **Kronos ×10**: 2025: -97.3 %, 2026: -97.8 %
- **Týdenní hybnost ×3**: 2023: 270.2 %, 2024: -7.2 %, 2025: -79.8 %, 2026: -73.4 %
- **Squeeze průraz ×10**: 2023: -91.4 %, 2024: -91.7 %, 2025: -59.9 %, 2026: -81.1 %
- **BTC ×3, jen drž**: 2023: 433.4 %, 2024: 168.2 %, 2025: -9.8 %, 2026: -54.4 %

## Živý papír od 2026-11-07

| Strategie | Účet | Čistě | Obchodů | Likvidace | Otevřená pozice |
|---|---:|---:|---:|---:|---|
| Scalper 15m ×20 | 147 | -3 853 | 281 | 0 | – |
| Průraz ×25 | 276 | -724 | 33 | 0 | BTC short od 2026-12-04T08:00 |
| Knock-out ×50 | 388 | -2 612 | 15 | 0 | – |
| Martingale ×10 | 960 | -40 | 88 | 0 | – |
| Lovec propadů ×15 | 455 | -545 | 7 | 0 | – |
| Rotace hybnosti ×5 | 168 | -832 | 42 | 0 | – |
| Kronos ×10 | 112 | -1 888 | 315 | 0 | – |
| Týdenní hybnost ×3 | 1 000 | 0 | 0 | 0 | – |
| Squeeze průraz ×10 | 590 | -410 | 18 | 0 | – |
| BTC ×3, jen drž | 775 | -1 225 | 1 | 1 | BTC long od 2026-12-03T16:00 |

## Dispečer fází

Agent, který strategie nasazuje jen ve fázích trhu, kde dřív vydělávaly: [reports/downtown_dispatch.md](downtown_dispatch.md), výzkum v [reports/downtown_regimes.md](downtown_regimes.md).
