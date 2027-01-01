# Downtown – divoké strategie (jen papír)

Aktualizováno 2027-01-01 22:12 UTC skriptem `research/downtown.py` (pravidla stanovená předem v hlavičce).
Oddělené od desku: na skener, registr, riziko ani peníze nesahá. Každá strategie má papírový účet 1 000 USDT,
páku, reinvestici a skutečnou likvidaci; po bankrotu se vloží nových 1 000 USDT. Nejde o finanční poradenství.

## Zpětný test od 2023-01-01 (Kronos ×10 až od 1. 9. 2025)

| Strategie | Páka | Vloženo | Účet teď | Max. účet | Čistě | Max propad | Likvidace | Bankroty | Obchodů | Výher | Nejlepší měsíc | Nejhorší měsíc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Scalper 15m ×20 | 20× | 199 000 | 163 | 1 677 | -198 837 (-99.9 %) | -94.2 % | 0 | 198 | 14098 | 38.6 % | -45.9 % | -97.9 % |
| Průraz ×25 | 25× | 142 000 | 1 624 | 37 939 | -140 376 (-98.9 %) | -100.0 % | 11 | 141 | 2519 | 24.7 % | 150.8 % | -98.7 % |
| Knock-out ×50 | 50× | 230 000 | 1 400 | 71 135 | -228 600 (-99.4 %) | -99.9 % | 0 | 229 | 2047 | 23.1 % | 0.0 % | -98.1 % |
| Martingale ×10 | 10× | 1 000 | 218 | 1 013 | -782 (-78.2 %) | -80.0 % | 0 | 0 | 1846 | 46.0 % | 1.9 % | -23.8 % |
| Lovec propadů ×15 | 15× | 12 000 | 218 | 3 249 | -11 782 (-98.2 %) | -100.0 % | 2 | 11 | 284 | 42.3 % | 73.1 % | -83.9 % |
| Rotace hybnosti ×5 | 5× | 14 000 | 1 084 | 314 458 | -12 916 (-92.3 %) | -100.0 % | 1 | 13 | 2591 | 40.5 % | 3991.9 % | -99.7 % |
| Kronos ×10 | 10× | 34 000 | 485 | 1 905 | -33 515 (-98.6 %) | -100.0 % | 3 | 33 | 4776 | 43.2 % | 6.7 % | -96.1 % |
| Týdenní hybnost ×3 | 3× | 3 000 | 295 | 14 270 | -2 705 (-90.2 %) | -100.0 % | 1 | 2 | 224 | 45.5 % | 848.9 % | -94.6 % |
| Squeeze průraz ×10 | 10× | 11 000 | 1 190 | 13 899 | -9 810 (-89.2 %) | -99.3 % | 0 | 10 | 890 | 27.8 % | 362.2 % | -84.6 % |
| BTC ×3, jen drž | 3× | 1 000 | 5 581 | 19 821 | 4 581 (458.1 %) | -78.0 % | 0 | 0 | 0 | – | 116.3 % | -30.3 % |

Roky (čistá křivka, % za rok):

- **Scalper 15m ×20**: 2023: -97.7 %, 2024: -99.3 %, 2025: -99.4 %, 2026: -99.4 %, 2027: -45.9 %
- **Průraz ×25**: 2023: -97.7 %, 2024: -99.8 %, 2025: -95.1 %, 2026: -95.3 %, 2027: 27.7 %
- **Knock-out ×50**: 2023: -99.2 %, 2024: -98.6 %, 2025: -99.7 %, 2026: -95.9 %, 2027: 0.0 %
- **Martingale ×10**: 2023: -19.8 %, 2024: -40.9 %, 2025: -21.0 %, 2026: -41.3 %, 2027: -0.5 %
- **Lovec propadů ×15**: 2023: -80.8 %, 2024: -87.9 %, 2025: -96.3 %, 2026: -93.0 %, 2027: 0.0 %
- **Rotace hybnosti ×5**: 2023: 2391.3 %, 2024: -89.7 %, 2025: -98.6 %, 2026: -97.6 %, 2027: -1.5 %
- **Kronos ×10**: 2025: -97.3 %, 2026: -98.1 %, 2027: 6.7 %
- **Týdenní hybnost ×3**: 2023: 270.2 %, 2024: -7.2 %, 2025: -79.8 %, 2026: -73.1 %
- **Squeeze průraz ×10**: 2023: -91.4 %, 2024: -91.7 %, 2025: -59.9 %, 2026: -69.4 %, 2027: -9.0 %
- **BTC ×3, jen drž**: 2023: 433.4 %, 2024: 168.2 %, 2025: -9.8 %, 2026: -56.3 %, 2027: -1.0 %

## Živý papír od 2026-11-07

| Strategie | Účet | Čistě | Obchodů | Likvidace | Otevřená pozice |
|---|---:|---:|---:|---:|---|
| Scalper 15m ×20 | 206 | -10 794 | 630 | 0 | – |
| Průraz ×25 | 1 624 | -2 376 | 71 | 1 | DOGE short od 2027-01-01T21:00 |
| Knock-out ×50 | 748 | -4 252 | 43 | 0 | – |
| Martingale ×10 | 962 | -38 | 153 | 0 | – |
| Lovec propadů ×15 | 214 | -786 | 10 | 0 | – |
| Rotace hybnosti ×5 | 911 | -1 089 | 100 | 0 | AVAX long od 2027-01-01T16:00 |
| Kronos ×10 | 485 | -4 515 | 647 | 1 | – |
| Týdenní hybnost ×3 | 1 012 | 12 | 0 | 0 | ETH long od 2026-12-26T00:00 |
| Squeeze průraz ×10 | 1 199 | -801 | 33 | 0 | – |
| BTC ×3, jen drž | 665 | -1 335 | 1 | 1 | BTC long od 2026-12-03T16:00 |

## Dispečer fází

Agent, který strategie nasazuje jen ve fázích trhu, kde dřív vydělávaly: [reports/downtown_dispatch.md](downtown_dispatch.md), výzkum v [reports/downtown_regimes.md](downtown_regimes.md).
