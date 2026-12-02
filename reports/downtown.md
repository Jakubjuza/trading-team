# Downtown – divoké strategie (jen papír)

Aktualizováno 2026-12-02 13:50 UTC skriptem `research/downtown.py` (pravidla stanovená předem v hlavičce).
Oddělené od desku: na skener, registr, riziko ani peníze nesahá. Každá strategie má papírový účet 1 000 USDT,
páku, reinvestici a skutečnou likvidaci; po bankrotu se vloží nových 1 000 USDT. Nejde o finanční poradenství.

## Zpětný test od 2023-01-01 (Kronos ×10 až od 1. 9. 2025)

| Strategie | Páka | Vloženo | Účet teď | Max. účet | Čistě | Max propad | Likvidace | Bankroty | Obchodů | Výher | Nejlepší měsíc | Nejhorší měsíc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Scalper 15m ×20 | 20× | 192 000 | 189 | 1 677 | -191 811 (-99.9 %) | -93.8 % | 0 | 191 | 13734 | 38.8 % | -58.9 % | -97.9 % |
| Průraz ×25 | 25× | 139 000 | 2 692 | 37 939 | -136 308 (-98.1 %) | -99.6 % | 10 | 138 | 2476 | 24.6 % | 193.4 % | -98.7 % |
| Knock-out ×50 | 50× | 228 000 | 730 | 71 135 | -227 270 (-99.7 %) | -99.8 % | 0 | 227 | 2019 | 22.9 % | -23.6 % | -98.1 % |
| Martingale ×10 | 10× | 1 000 | 215 | 1 013 | -785 (-78.5 %) | -80.3 % | 0 | 0 | 1763 | 46.2 % | 1.9 % | -23.8 % |
| Lovec propadů ×15 | 15× | 12 000 | 1 042 | 3 249 | -10 958 (-91.3 %) | -96.8 % | 2 | 11 | 279 | 42.3 % | 73.1 % | -83.9 % |
| Rotace hybnosti ×5 | 5× | 13 000 | 200 | 314 458 | -12 800 (-98.5 %) | -99.8 % | 1 | 12 | 2532 | 40.7 % | 3991.9 % | -99.7 % |
| Kronos ×10 | 10× | 30 000 | 142 | 1 626 | -29 858 (-99.5 %) | -93.1 % | 2 | 29 | 4422 | 43.2 % | -35.2 % | -96.1 % |
| Týdenní hybnost ×3 | 3× | 3 000 | 292 | 14 270 | -2 708 (-90.3 %) | -98.7 % | 1 | 2 | 224 | 45.5 % | 848.9 % | -94.6 % |
| Squeeze průraz ×10 | 10× | 10 000 | 385 | 13 899 | -9 615 (-96.1 %) | -99.3 % | 0 | 9 | 873 | 27.9 % | 362.2 % | -84.6 % |
| BTC ×3, jen drž | 3× | 1 000 | 7 590 | 19 821 | 6 590 (659.0 %) | -64.7 % | 0 | 0 | 0 | – | 116.3 % | -30.3 % |

Roky (čistá křivka, % za rok):

- **Scalper 15m ×20**: 2023: -97.7 %, 2024: -99.3 %, 2025: -99.4 %, 2026: -99.5 %
- **Průraz ×25**: 2023: -97.7 %, 2024: -99.8 %, 2025: -95.1 %, 2026: -88.7 %
- **Knock-out ×50**: 2023: -99.2 %, 2024: -98.6 %, 2025: -99.7 %, 2026: -97.7 %
- **Martingale ×10**: 2023: -19.8 %, 2024: -40.9 %, 2025: -21.0 %, 2026: -42.6 %
- **Lovec propadů ×15**: 2023: -80.8 %, 2024: -87.9 %, 2025: -96.3 %, 2026: -66.7 %
- **Rotace hybnosti ×5**: 2023: 2391.3 %, 2024: -89.7 %, 2025: -98.6 %, 2026: -95.2 %
- **Kronos ×10**: 2025: -97.3 %, 2026: -99.3 %
- **Týdenní hybnost ×3**: 2023: 270.2 %, 2024: -7.2 %, 2025: -79.8 %, 2026: -73.4 %
- **Squeeze průraz ×10**: 2023: -91.4 %, 2024: -91.7 %, 2025: -59.9 %, 2026: -88.2 %
- **BTC ×3, jen drž**: 2023: 433.4 %, 2024: 168.2 %, 2025: -9.8 %, 2026: -41.1 %

## Živý papír od 2026-11-07

| Strategie | Účet | Čistě | Obchodů | Likvidace | Otevřená pozice |
|---|---:|---:|---:|---:|---|
| Scalper 15m ×20 | 245 | -3 755 | 266 | 0 | BTC short od 2026-12-02T12:00 |
| Průraz ×25 | 549 | -451 | 30 | 0 | LINK short od 2026-12-01T22:00 |
| Knock-out ×50 | 388 | -2 612 | 15 | 0 | – |
| Martingale ×10 | 963 | -37 | 71 | 0 | – |
| Lovec propadů ×15 | 1 022 | 22 | 5 | 0 | – |
| Rotace hybnosti ×5 | 169 | -831 | 41 | 0 | DOGE long od 2026-12-02T08:00 |
| Kronos ×10 | 408 | -1 592 | 293 | 0 | – |
| Týdenní hybnost ×3 | 1 000 | 0 | 0 | 0 | – |
| Squeeze průraz ×10 | 366 | -634 | 16 | 0 | – |
| BTC ×3, jen drž | 349 | -651 | 0 | 0 | BTC long od 2026-11-07T00:00 |

## Dispečer fází

Agent, který strategie nasazuje jen ve fázích trhu, kde dřív vydělávaly: [reports/downtown_dispatch.md](downtown_dispatch.md), výzkum v [reports/downtown_regimes.md](downtown_regimes.md).
