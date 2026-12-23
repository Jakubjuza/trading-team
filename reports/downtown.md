# Downtown – divoké strategie (jen papír)

Aktualizováno 2026-12-23 11:24 UTC skriptem `research/downtown.py` (pravidla stanovená předem v hlavičce).
Oddělené od desku: na skener, registr, riziko ani peníze nesahá. Každá strategie má papírový účet 1 000 USDT,
páku, reinvestici a skutečnou likvidaci; po bankrotu se vloží nových 1 000 USDT. Nejde o finanční poradenství.

## Zpětný test od 2023-01-01 (Kronos ×10 až od 1. 9. 2025)

| Strategie | Páka | Vloženo | Účet teď | Max. účet | Čistě | Max propad | Likvidace | Bankroty | Obchodů | Výher | Nejlepší měsíc | Nejhorší měsíc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Scalper 15m ×20 | 20× | 198 000 | 967 | 1 677 | -197 033 (-99.5 %) | -93.8 % | 0 | 197 | 14003 | 38.6 % | -78.2 % | -97.9 % |
| Průraz ×25 | 25× | 141 000 | 4 264 | 37 939 | -136 736 (-97.0 %) | -99.6 % | 11 | 140 | 2502 | 24.7 % | 193.4 % | -98.7 % |
| Knock-out ×50 | 50× | 229 000 | 1 266 | 71 135 | -227 734 (-99.4 %) | -99.8 % | 0 | 228 | 2036 | 23.0 % | -23.6 % | -98.1 % |
| Martingale ×10 | 10× | 1 000 | 209 | 1 013 | -791 (-79.1 %) | -81.0 % | 0 | 0 | 1836 | 46.0 % | 1.9 % | -23.8 % |
| Lovec propadů ×15 | 15× | 12 000 | 206 | 3 249 | -11 794 (-98.3 %) | -96.8 % | 2 | 11 | 283 | 42.0 % | 73.1 % | -83.9 % |
| Rotace hybnosti ×5 | 5× | 13 000 | 127 | 314 458 | -12 873 (-99.0 %) | -99.8 % | 1 | 12 | 2574 | 40.5 % | 3991.9 % | -99.7 % |
| Kronos ×10 | 10× | 33 000 | 250 | 2 225 | -32 750 (-99.2 %) | -93.9 % | 3 | 32 | 4669 | 43.3 % | -69.9 % | -96.1 % |
| Týdenní hybnost ×3 | 3× | 3 000 | 292 | 14 270 | -2 708 (-90.3 %) | -98.7 % | 1 | 2 | 224 | 45.5 % | 848.9 % | -94.6 % |
| Squeeze průraz ×10 | 10× | 10 000 | 120 | 13 899 | -9 880 (-98.8 %) | -99.3 % | 0 | 9 | 888 | 27.7 % | 362.2 % | -84.6 % |
| BTC ×3, jen drž | 3× | 1 000 | 5 290 | 19 821 | 4 290 (429.0 %) | -78.0 % | 0 | 0 | 0 | – | 116.3 % | -30.3 % |

Roky (čistá křivka, % za rok):

- **Scalper 15m ×20**: 2023: -97.7 %, 2024: -99.3 %, 2025: -99.4 %, 2026: -97.9 %
- **Průraz ×25**: 2023: -97.7 %, 2024: -99.8 %, 2025: -95.1 %, 2026: -83.5 %
- **Knock-out ×50**: 2023: -99.2 %, 2024: -98.6 %, 2025: -99.7 %, 2026: -96.2 %
- **Martingale ×10**: 2023: -19.8 %, 2024: -40.9 %, 2025: -21.0 %, 2026: -44.1 %
- **Lovec propadů ×15**: 2023: -80.8 %, 2024: -87.9 %, 2025: -96.3 %, 2026: -93.4 %
- **Rotace hybnosti ×5**: 2023: 2391.3 %, 2024: -89.7 %, 2025: -98.6 %, 2026: -97.0 %
- **Kronos ×10**: 2025: -97.3 %, 2026: -98.9 %
- **Týdenní hybnost ×3**: 2023: 270.2 %, 2024: -7.2 %, 2025: -79.8 %, 2026: -73.4 %
- **Squeeze průraz ×10**: 2023: -91.4 %, 2024: -91.7 %, 2025: -59.9 %, 2026: -96.3 %
- **BTC ×3, jen drž**: 2023: 433.4 %, 2024: 168.2 %, 2025: -9.8 %, 2026: -59.0 %

## Živý papír od 2026-11-07

| Strategie | Účet | Čistě | Obchodů | Likvidace | Otevřená pozice |
|---|---:|---:|---:|---:|---|
| Scalper 15m ×20 | 119 | -8 881 | 535 | 0 | ETH long od 2026-12-23T11:00 |
| Průraz ×25 | 4 264 | 1 264 | 56 | 1 | – |
| Knock-out ×50 | 677 | -3 323 | 32 | 0 | – |
| Martingale ×10 | 937 | -63 | 144 | 0 | – |
| Lovec propadů ×15 | 202 | -798 | 9 | 0 | – |
| Rotace hybnosti ×5 | 1 244 | -756 | 83 | 0 | BTC long od 2026-12-23T04:00 |
| Kronos ×10 | 250 | -3 750 | 540 | 1 | – |
| Týdenní hybnost ×3 | 1 000 | 0 | 0 | 0 | – |
| Squeeze průraz ×10 | 114 | -886 | 31 | 0 | – |
| BTC ×3, jen drž | 583 | -1 417 | 1 | 1 | BTC long od 2026-12-03T16:00 |

## Dispečer fází

Agent, který strategie nasazuje jen ve fázích trhu, kde dřív vydělávaly: [reports/downtown_dispatch.md](downtown_dispatch.md), výzkum v [reports/downtown_regimes.md](downtown_regimes.md).
