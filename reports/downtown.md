# Downtown – divoké strategie (jen papír)

Aktualizováno 2026-12-25 13:27 UTC skriptem `research/downtown.py` (pravidla stanovená předem v hlavičce).
Oddělené od desku: na skener, registr, riziko ani peníze nesahá. Každá strategie má papírový účet 1 000 USDT,
páku, reinvestici a skutečnou likvidaci; po bankrotu se vloží nových 1 000 USDT. Nejde o finanční poradenství.

## Zpětný test od 2023-01-01 (Kronos ×10 až od 1. 9. 2025)

| Strategie | Páka | Vloženo | Účet teď | Max. účet | Čistě | Max propad | Likvidace | Bankroty | Obchodů | Výher | Nejlepší měsíc | Nejhorší měsíc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Scalper 15m ×20 | 20× | 198 000 | 261 | 1 677 | -197 739 (-99.9 %) | -94.2 % | 0 | 197 | 14026 | 38.6 % | -78.2 % | -97.9 % |
| Průraz ×25 | 25× | 142 000 | 3 001 | 37 939 | -138 999 (-97.9 %) | -100.0 % | 11 | 141 | 2507 | 24.7 % | 150.8 % | -98.7 % |
| Knock-out ×50 | 50× | 229 000 | 3 398 | 71 135 | -225 602 (-98.5 %) | -99.9 % | 0 | 228 | 2039 | 23.1 % | 45.7 % | -98.1 % |
| Martingale ×10 | 10× | 1 000 | 219 | 1 013 | -781 (-78.1 %) | -80.0 % | 0 | 0 | 1837 | 46.0 % | 1.9 % | -23.8 % |
| Lovec propadů ×15 | 15× | 12 000 | 218 | 3 249 | -11 782 (-98.2 %) | -100.0 % | 2 | 11 | 284 | 42.3 % | 73.1 % | -83.9 % |
| Rotace hybnosti ×5 | 5× | 13 000 | 148 | 314 458 | -12 852 (-98.9 %) | -100.0 % | 1 | 12 | 2579 | 40.6 % | 3991.9 % | -99.7 % |
| Kronos ×10 | 10× | 34 000 | 1 205 | 1 905 | -32 795 (-96.5 %) | -100.0 % | 3 | 33 | 4692 | 43.3 % | -69.9 % | -96.1 % |
| Týdenní hybnost ×3 | 3× | 3 000 | 292 | 14 270 | -2 708 (-90.3 %) | -100.0 % | 1 | 2 | 224 | 45.5 % | 848.9 % | -94.6 % |
| Squeeze průraz ×10 | 10× | 11 000 | 1 461 | 13 899 | -9 539 (-86.7 %) | -99.3 % | 0 | 10 | 888 | 27.8 % | 362.2 % | -84.6 % |
| BTC ×3, jen drž | 3× | 1 000 | 5 815 | 19 821 | 4 815 (481.5 %) | -78.0 % | 0 | 0 | 0 | – | 116.3 % | -30.3 % |

Roky (čistá křivka, % za rok):

- **Scalper 15m ×20**: 2023: -97.7 %, 2024: -99.3 %, 2025: -99.4 %, 2026: -99.4 %
- **Průraz ×25**: 2023: -97.7 %, 2024: -99.8 %, 2025: -95.1 %, 2026: -88.8 %
- **Knock-out ×50**: 2023: -99.2 %, 2024: -98.6 %, 2025: -99.7 %, 2026: -89.7 %
- **Martingale ×10**: 2023: -19.8 %, 2024: -40.9 %, 2025: -21.0 %, 2026: -41.5 %
- **Lovec propadů ×15**: 2023: -80.8 %, 2024: -87.9 %, 2025: -96.3 %, 2026: -93.0 %
- **Rotace hybnosti ×5**: 2023: 2391.3 %, 2024: -89.7 %, 2025: -98.6 %, 2026: -96.5 %
- **Kronos ×10**: 2025: -97.3 %, 2026: -95.0 %
- **Týdenní hybnost ×3**: 2023: 270.2 %, 2024: -7.2 %, 2025: -79.8 %, 2026: -73.4 %
- **Squeeze průraz ×10**: 2023: -91.4 %, 2024: -91.7 %, 2025: -59.9 %, 2026: -65.8 %
- **BTC ×3, jen drž**: 2023: 433.4 %, 2024: 168.2 %, 2025: -9.8 %, 2026: -54.9 %

## Živý papír od 2026-11-07

| Strategie | Účet | Čistě | Obchodů | Likvidace | Otevřená pozice |
|---|---:|---:|---:|---:|---|
| Scalper 15m ×20 | 308 | -9 692 | 558 | 0 | – |
| Průraz ×25 | 3 001 | -999 | 59 | 1 | BTC long od 2026-12-25T10:00 |
| Knock-out ×50 | 1 816 | -2 184 | 35 | 0 | BTC long od 2026-12-25T10:00 |
| Martingale ×10 | 963 | -37 | 144 | 0 | – |
| Lovec propadů ×15 | 214 | -786 | 10 | 0 | – |
| Rotace hybnosti ×5 | 1 396 | -604 | 88 | 0 | BTC long od 2026-12-25T04:00 |
| Kronos ×10 | 1 205 | -3 795 | 563 | 1 | – |
| Týdenní hybnost ×3 | 1 000 | 0 | 0 | 0 | – |
| Squeeze průraz ×10 | 1 249 | -751 | 31 | 0 | – |
| BTC ×3, jen drž | 740 | -1 260 | 1 | 1 | BTC long od 2026-12-03T16:00 |

## Dispečer fází

Agent, který strategie nasazuje jen ve fázích trhu, kde dřív vydělávaly: [reports/downtown_dispatch.md](downtown_dispatch.md), výzkum v [reports/downtown_regimes.md](downtown_regimes.md).
