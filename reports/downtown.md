# Downtown – divoké strategie (jen papír)

Aktualizováno 2027-01-02 15:17 UTC skriptem `research/downtown.py` (pravidla stanovená předem v hlavičce).
Oddělené od desku: na skener, registr, riziko ani peníze nesahá. Každá strategie má papírový účet 1 000 USDT,
páku, reinvestici a skutečnou likvidaci; po bankrotu se vloží nových 1 000 USDT. Nejde o finanční poradenství.

## Zpětný test od 2023-01-01 (Kronos ×10 až od 1. 9. 2025)

| Strategie | Páka | Vloženo | Účet teď | Max. účet | Čistě | Max propad | Likvidace | Bankroty | Obchodů | Výher | Nejlepší měsíc | Nejhorší měsíc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Scalper 15m ×20 | 20× | 199 000 | 139 | 1 677 | -198 861 (-99.9 %) | -94.2 % | 0 | 198 | 14103 | 38.6 % | -54.1 % | -97.9 % |
| Průraz ×25 | 25× | 142 000 | 2 204 | 37 939 | -139 796 (-98.4 %) | -100.0 % | 11 | 141 | 2519 | 24.7 % | 150.8 % | -98.7 % |
| Knock-out ×50 | 50× | 230 000 | 1 400 | 71 135 | -228 600 (-99.4 %) | -99.9 % | 0 | 229 | 2047 | 23.1 % | 0.0 % | -98.1 % |
| Martingale ×10 | 10× | 1 000 | 216 | 1 013 | -784 (-78.4 %) | -80.0 % | 0 | 0 | 1851 | 45.9 % | 1.9 % | -23.8 % |
| Lovec propadů ×15 | 15× | 12 000 | 175 | 3 249 | -11 825 (-98.5 %) | -100.0 % | 2 | 11 | 285 | 42.1 % | 73.1 % | -83.9 % |
| Rotace hybnosti ×5 | 5× | 14 000 | 847 | 314 458 | -13 153 (-93.9 %) | -100.0 % | 1 | 13 | 2593 | 40.5 % | 3991.9 % | -99.7 % |
| Kronos ×10 | 10× | 34 000 | 509 | 1 905 | -33 491 (-98.5 %) | -100.0 % | 3 | 33 | 4783 | 43.2 % | 11.9 % | -96.1 % |
| Týdenní hybnost ×3 | 3× | 3 000 | 268 | 14 270 | -2 732 (-91.1 %) | -100.0 % | 1 | 2 | 224 | 45.5 % | 848.9 % | -94.6 % |
| Squeeze průraz ×10 | 10× | 11 000 | 1 190 | 13 899 | -9 810 (-89.2 %) | -99.3 % | 0 | 10 | 890 | 27.8 % | 362.2 % | -84.6 % |
| BTC ×3, jen drž | 3× | 1 000 | 5 234 | 19 821 | 4 234 (423.4 %) | -78.0 % | 0 | 0 | 0 | – | 116.3 % | -30.3 % |

Roky (čistá křivka, % za rok):

- **Scalper 15m ×20**: 2023: -97.7 %, 2024: -99.3 %, 2025: -99.4 %, 2026: -99.4 %, 2027: -54.1 %
- **Průraz ×25**: 2023: -97.7 %, 2024: -99.8 %, 2025: -95.1 %, 2026: -95.3 %, 2027: 73.2 %
- **Knock-out ×50**: 2023: -99.2 %, 2024: -98.6 %, 2025: -99.7 %, 2026: -95.9 %, 2027: 0.0 %
- **Martingale ×10**: 2023: -19.8 %, 2024: -40.9 %, 2025: -21.0 %, 2026: -41.3 %, 2027: -1.5 %
- **Lovec propadů ×15**: 2023: -80.8 %, 2024: -87.9 %, 2025: -96.3 %, 2026: -93.0 %, 2027: -19.7 %
- **Rotace hybnosti ×5**: 2023: 2391.3 %, 2024: -89.7 %, 2025: -98.6 %, 2026: -97.6 %, 2027: -23.0 %
- **Kronos ×10**: 2025: -97.3 %, 2026: -98.1 %, 2027: 11.9 %
- **Týdenní hybnost ×3**: 2023: 270.2 %, 2024: -7.2 %, 2025: -79.8 %, 2026: -73.1 %, 2027: -9.3 %
- **Squeeze průraz ×10**: 2023: -91.4 %, 2024: -91.7 %, 2025: -59.9 %, 2026: -69.4 %, 2027: -9.0 %
- **BTC ×3, jen drž**: 2023: 433.4 %, 2024: 168.2 %, 2025: -9.8 %, 2026: -56.3 %, 2027: -7.1 %

## Živý papír od 2026-11-07

| Strategie | Účet | Čistě | Obchodů | Likvidace | Otevřená pozice |
|---|---:|---:|---:|---:|---|
| Scalper 15m ×20 | 175 | -10 825 | 635 | 0 | – |
| Průraz ×25 | 2 204 | -1 796 | 71 | 1 | DOGE short od 2027-01-01T21:00 |
| Knock-out ×50 | 748 | -4 252 | 43 | 0 | – |
| Martingale ×10 | 953 | -47 | 158 | 0 | – |
| Lovec propadů ×15 | 172 | -828 | 11 | 0 | – |
| Rotace hybnosti ×5 | 713 | -1 287 | 102 | 0 | – |
| Kronos ×10 | 509 | -4 491 | 654 | 1 | – |
| Týdenní hybnost ×3 | 918 | -82 | 0 | 0 | ETH long od 2026-12-26T00:00 |
| Squeeze průraz ×10 | 1 199 | -801 | 33 | 0 | – |
| BTC ×3, jen drž | 559 | -1 441 | 1 | 1 | BTC long od 2026-12-03T16:00 |

## Dispečer fází

Agent, který strategie nasazuje jen ve fázích trhu, kde dřív vydělávaly: [reports/downtown_dispatch.md](downtown_dispatch.md), výzkum v [reports/downtown_regimes.md](downtown_regimes.md).
