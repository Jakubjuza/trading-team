# Downtown – divoké strategie (jen papír)

Aktualizováno 2026-12-14 06:23 UTC skriptem `research/downtown.py` (pravidla stanovená předem v hlavičce).
Oddělené od desku: na skener, registr, riziko ani peníze nesahá. Každá strategie má papírový účet 1 000 USDT,
páku, reinvestici a skutečnou likvidaci; po bankrotu se vloží nových 1 000 USDT. Nejde o finanční poradenství.

## Zpětný test od 2023-01-01 (Kronos ×10 až od 1. 9. 2025)

| Strategie | Páka | Vloženo | Účet teď | Max. účet | Čistě | Max propad | Likvidace | Bankroty | Obchodů | Výher | Nejlepší měsíc | Nejhorší měsíc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Scalper 15m ×20 | 20× | 195 000 | 110 | 1 677 | -194 890 (-99.9 %) | -93.8 % | 0 | 194 | 13883 | 38.7 % | -78.2 % | -97.9 % |
| Průraz ×25 | 25× | 141 000 | 1 091 | 37 939 | -139 909 (-99.2 %) | -99.6 % | 11 | 140 | 2493 | 24.6 % | 193.4 % | -98.7 % |
| Knock-out ×50 | 50× | 228 000 | 269 | 71 135 | -227 731 (-99.9 %) | -99.8 % | 0 | 227 | 2023 | 22.9 % | -23.6 % | -98.1 % |
| Martingale ×10 | 10× | 1 000 | 210 | 1 013 | -790 (-79.0 %) | -81.0 % | 0 | 0 | 1814 | 46.1 % | 1.9 % | -23.8 % |
| Lovec propadů ×15 | 15× | 12 000 | 188 | 3 249 | -11 812 (-98.4 %) | -96.8 % | 2 | 11 | 282 | 41.8 % | 73.1 % | -83.9 % |
| Rotace hybnosti ×5 | 5× | 13 000 | 138 | 314 458 | -12 862 (-98.9 %) | -99.8 % | 1 | 12 | 2555 | 40.5 % | 3991.9 % | -99.7 % |
| Kronos ×10 | 10× | 32 000 | 340 | 2 225 | -31 660 (-98.9 %) | -93.1 % | 3 | 31 | 4562 | 43.3 % | -69.9 % | -96.1 % |
| Týdenní hybnost ×3 | 3× | 3 000 | 292 | 14 270 | -2 708 (-90.3 %) | -98.7 % | 1 | 2 | 224 | 45.5 % | 848.9 % | -94.6 % |
| Squeeze průraz ×10 | 10× | 10 000 | 183 | 13 899 | -9 817 (-98.2 %) | -99.3 % | 0 | 9 | 883 | 27.7 % | 362.2 % | -84.6 % |
| BTC ×3, jen drž | 3× | 1 000 | 5 285 | 19 821 | 4 285 (428.5 %) | -78.0 % | 0 | 0 | 0 | – | 116.3 % | -30.3 % |

Roky (čistá křivka, % za rok):

- **Scalper 15m ×20**: 2023: -97.7 %, 2024: -99.3 %, 2025: -99.4 %, 2026: -99.7 %
- **Průraz ×25**: 2023: -97.7 %, 2024: -99.8 %, 2025: -95.1 %, 2026: -95.8 %
- **Knock-out ×50**: 2023: -99.2 %, 2024: -98.6 %, 2025: -99.7 %, 2026: -99.2 %
- **Martingale ×10**: 2023: -19.8 %, 2024: -40.9 %, 2025: -21.0 %, 2026: -43.9 %
- **Lovec propadů ×15**: 2023: -80.8 %, 2024: -87.9 %, 2025: -96.3 %, 2026: -94.0 %
- **Rotace hybnosti ×5**: 2023: 2391.3 %, 2024: -89.7 %, 2025: -98.6 %, 2026: -96.7 %
- **Kronos ×10**: 2025: -97.3 %, 2026: -98.5 %
- **Týdenní hybnost ×3**: 2023: 270.2 %, 2024: -7.2 %, 2025: -79.8 %, 2026: -73.4 %
- **Squeeze průraz ×10**: 2023: -91.4 %, 2024: -91.7 %, 2025: -59.9 %, 2026: -94.4 %
- **BTC ×3, jen drž**: 2023: 433.4 %, 2024: 168.2 %, 2025: -9.8 %, 2026: -59.0 %

## Živý papír od 2026-11-07

| Strategie | Účet | Čistě | Obchodů | Likvidace | Otevřená pozice |
|---|---:|---:|---:|---:|---|
| Scalper 15m ×20 | 144 | -6 856 | 415 | 0 | – |
| Průraz ×25 | 1 091 | -1 909 | 47 | 1 | – |
| Knock-out ×50 | 143 | -2 857 | 19 | 0 | – |
| Martingale ×10 | 941 | -59 | 122 | 0 | – |
| Lovec propadů ×15 | 184 | -816 | 8 | 0 | – |
| Rotace hybnosti ×5 | 117 | -883 | 64 | 0 | LINK long od 2026-12-14T00:00 |
| Kronos ×10 | 340 | -2 660 | 433 | 1 | – |
| Týdenní hybnost ×3 | 1 000 | 0 | 0 | 0 | – |
| Squeeze průraz ×10 | 174 | -826 | 26 | 0 | – |
| BTC ×3, jen drž | 587 | -1 413 | 1 | 1 | BTC long od 2026-12-03T16:00 |

## Dispečer fází

Agent, který strategie nasazuje jen ve fázích trhu, kde dřív vydělávaly: [reports/downtown_dispatch.md](downtown_dispatch.md), výzkum v [reports/downtown_regimes.md](downtown_regimes.md).
