# Downtown – divoké strategie (jen papír)

Aktualizováno 2026-12-27 15:17 UTC skriptem `research/downtown.py` (pravidla stanovená předem v hlavičce).
Oddělené od desku: na skener, registr, riziko ani peníze nesahá. Každá strategie má papírový účet 1 000 USDT,
páku, reinvestici a skutečnou likvidaci; po bankrotu se vloží nových 1 000 USDT. Nejde o finanční poradenství.

## Zpětný test od 2023-01-01 (Kronos ×10 až od 1. 9. 2025)

| Strategie | Páka | Vloženo | Účet teď | Max. účet | Čistě | Max propad | Likvidace | Bankroty | Obchodů | Výher | Nejlepší měsíc | Nejhorší měsíc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Scalper 15m ×20 | 20× | 198 000 | 133 | 1 677 | -197 867 (-99.9 %) | -94.2 % | 0 | 197 | 14045 | 38.6 % | -78.2 % | -98.0 % |
| Průraz ×25 | 25× | 142 000 | 2 655 | 37 939 | -139 345 (-98.1 %) | -100.0 % | 11 | 141 | 2510 | 24.7 % | 150.8 % | -98.7 % |
| Knock-out ×50 | 50× | 229 000 | 1 140 | 71 135 | -227 860 (-99.5 %) | -99.9 % | 0 | 228 | 2041 | 23.1 % | -23.6 % | -98.1 % |
| Martingale ×10 | 10× | 1 000 | 219 | 1 013 | -781 (-78.1 %) | -80.0 % | 0 | 0 | 1838 | 46.0 % | 1.9 % | -23.8 % |
| Lovec propadů ×15 | 15× | 12 000 | 218 | 3 249 | -11 782 (-98.2 %) | -100.0 % | 2 | 11 | 284 | 42.3 % | 73.1 % | -83.9 % |
| Rotace hybnosti ×5 | 5× | 13 000 | 128 | 314 458 | -12 872 (-99.0 %) | -100.0 % | 1 | 12 | 2584 | 40.6 % | 3991.9 % | -99.7 % |
| Kronos ×10 | 10× | 34 000 | 1 078 | 1 905 | -32 922 (-96.8 %) | -100.0 % | 3 | 33 | 4715 | 43.3 % | -69.9 % | -96.1 % |
| Týdenní hybnost ×3 | 3× | 3 000 | 286 | 14 270 | -2 714 (-90.5 %) | -100.0 % | 1 | 2 | 224 | 45.5 % | 848.9 % | -94.6 % |
| Squeeze průraz ×10 | 10× | 11 000 | 1 542 | 13 899 | -9 458 (-86.0 %) | -99.3 % | 0 | 10 | 888 | 27.8 % | 362.2 % | -84.6 % |
| BTC ×3, jen drž | 3× | 1 000 | 5 753 | 19 821 | 4 753 (475.3 %) | -78.0 % | 0 | 0 | 0 | – | 116.3 % | -30.3 % |

Roky (čistá křivka, % za rok):

- **Scalper 15m ×20**: 2023: -97.7 %, 2024: -99.3 %, 2025: -99.4 %, 2026: -99.7 %
- **Průraz ×25**: 2023: -97.7 %, 2024: -99.8 %, 2025: -95.1 %, 2026: -90.1 %
- **Knock-out ×50**: 2023: -99.2 %, 2024: -98.6 %, 2025: -99.7 %, 2026: -96.6 %
- **Martingale ×10**: 2023: -19.8 %, 2024: -40.9 %, 2025: -21.0 %, 2026: -41.5 %
- **Lovec propadů ×15**: 2023: -80.8 %, 2024: -87.9 %, 2025: -96.3 %, 2026: -93.0 %
- **Rotace hybnosti ×5**: 2023: 2391.3 %, 2024: -89.7 %, 2025: -98.6 %, 2026: -96.9 %
- **Kronos ×10**: 2025: -97.3 %, 2026: -95.6 %
- **Týdenní hybnost ×3**: 2023: 270.2 %, 2024: -7.2 %, 2025: -79.8 %, 2026: -74.0 %
- **Squeeze průraz ×10**: 2023: -91.4 %, 2024: -91.7 %, 2025: -59.9 %, 2026: -64.0 %
- **BTC ×3, jen drž**: 2023: 433.4 %, 2024: 168.2 %, 2025: -9.8 %, 2026: -55.4 %

## Živý papír od 2026-11-07

| Strategie | Účet | Čistě | Obchodů | Likvidace | Otevřená pozice |
|---|---:|---:|---:|---:|---|
| Scalper 15m ×20 | 158 | -9 842 | 577 | 0 | – |
| Průraz ×25 | 2 655 | -1 345 | 62 | 1 | – |
| Knock-out ×50 | 609 | -3 391 | 37 | 0 | – |
| Martingale ×10 | 964 | -36 | 145 | 0 | – |
| Lovec propadů ×15 | 214 | -786 | 10 | 0 | – |
| Rotace hybnosti ×5 | 1 209 | -791 | 93 | 0 | ETH long od 2026-12-27T04:00 |
| Kronos ×10 | 1 078 | -3 922 | 586 | 1 | – |
| Týdenní hybnost ×3 | 978 | -22 | 0 | 0 | ETH long od 2026-12-26T00:00 |
| Squeeze průraz ×10 | 1 555 | -445 | 31 | 0 | DOGE short od 2026-12-26T23:00 |
| BTC ×3, jen drž | 720 | -1 280 | 1 | 1 | BTC long od 2026-12-03T16:00 |

## Dispečer fází

Agent, který strategie nasazuje jen ve fázích trhu, kde dřív vydělávaly: [reports/downtown_dispatch.md](downtown_dispatch.md), výzkum v [reports/downtown_regimes.md](downtown_regimes.md).
