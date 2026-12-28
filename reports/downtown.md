# Downtown – divoké strategie (jen papír)

Aktualizováno 2026-12-28 06:06 UTC skriptem `research/downtown.py` (pravidla stanovená předem v hlavičce).
Oddělené od desku: na skener, registr, riziko ani peníze nesahá. Každá strategie má papírový účet 1 000 USDT,
páku, reinvestici a skutečnou likvidaci; po bankrotu se vloží nových 1 000 USDT. Nejde o finanční poradenství.

## Zpětný test od 2023-01-01 (Kronos ×10 až od 1. 9. 2025)

| Strategie | Páka | Vloženo | Účet teď | Max. účet | Čistě | Max propad | Likvidace | Bankroty | Obchodů | Výher | Nejlepší měsíc | Nejhorší měsíc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Scalper 15m ×20 | 20× | 198 000 | 124 | 1 677 | -197 876 (-99.9 %) | -94.2 % | 0 | 197 | 14049 | 38.6 % | -78.2 % | -98.1 % |
| Průraz ×25 | 25× | 142 000 | 2 891 | 37 939 | -139 109 (-98.0 %) | -100.0 % | 11 | 141 | 2511 | 24.7 % | 150.8 % | -98.7 % |
| Knock-out ×50 | 50× | 229 000 | 608 | 71 135 | -228 392 (-99.7 %) | -99.9 % | 0 | 228 | 2042 | 23.1 % | -23.6 % | -98.1 % |
| Martingale ×10 | 10× | 1 000 | 218 | 1 013 | -782 (-78.2 %) | -80.0 % | 0 | 0 | 1839 | 46.0 % | 1.9 % | -23.8 % |
| Lovec propadů ×15 | 15× | 12 000 | 218 | 3 249 | -11 782 (-98.2 %) | -100.0 % | 2 | 11 | 284 | 42.3 % | 73.1 % | -83.9 % |
| Rotace hybnosti ×5 | 5× | 13 000 | 120 | 314 458 | -12 880 (-99.1 %) | -100.0 % | 1 | 12 | 2585 | 40.5 % | 3991.9 % | -99.7 % |
| Kronos ×10 | 10× | 34 000 | 979 | 1 905 | -33 021 (-97.1 %) | -100.0 % | 3 | 33 | 4723 | 43.3 % | -69.9 % | -96.1 % |
| Týdenní hybnost ×3 | 3× | 3 000 | 285 | 14 270 | -2 715 (-90.5 %) | -100.0 % | 1 | 2 | 224 | 45.5 % | 848.9 % | -94.6 % |
| Squeeze průraz ×10 | 10× | 11 000 | 1 307 | 13 899 | -9 693 (-88.1 %) | -99.3 % | 0 | 10 | 889 | 27.8 % | 362.2 % | -84.6 % |
| BTC ×3, jen drž | 3× | 1 000 | 5 496 | 19 821 | 4 496 (449.6 %) | -78.0 % | 0 | 0 | 0 | – | 116.3 % | -30.3 % |

Roky (čistá křivka, % za rok):

- **Scalper 15m ×20**: 2023: -97.7 %, 2024: -99.3 %, 2025: -99.4 %, 2026: -99.7 %
- **Průraz ×25**: 2023: -97.7 %, 2024: -99.8 %, 2025: -95.1 %, 2026: -89.2 %
- **Knock-out ×50**: 2023: -99.2 %, 2024: -98.6 %, 2025: -99.7 %, 2026: -98.2 %
- **Martingale ×10**: 2023: -19.8 %, 2024: -40.9 %, 2025: -21.0 %, 2026: -41.6 %
- **Lovec propadů ×15**: 2023: -80.8 %, 2024: -87.9 %, 2025: -96.3 %, 2026: -93.0 %
- **Rotace hybnosti ×5**: 2023: 2391.3 %, 2024: -89.7 %, 2025: -98.6 %, 2026: -97.1 %
- **Kronos ×10**: 2025: -97.3 %, 2026: -96.0 %
- **Týdenní hybnost ×3**: 2023: 270.2 %, 2024: -7.2 %, 2025: -79.8 %, 2026: -74.1 %
- **Squeeze průraz ×10**: 2023: -91.4 %, 2024: -91.7 %, 2025: -59.9 %, 2026: -69.4 %
- **BTC ×3, jen drž**: 2023: 433.4 %, 2024: 168.2 %, 2025: -9.8 %, 2026: -57.4 %

## Živý papír od 2026-11-07

| Strategie | Účet | Čistě | Obchodů | Likvidace | Otevřená pozice |
|---|---:|---:|---:|---:|---|
| Scalper 15m ×20 | 146 | -9 854 | 581 | 0 | – |
| Průraz ×25 | 2 891 | -1 109 | 63 | 1 | LINK short od 2026-12-27T23:00 |
| Knock-out ×50 | 325 | -3 675 | 38 | 0 | – |
| Martingale ×10 | 962 | -38 | 146 | 0 | BTC long od 2026-12-28T03:00 |
| Lovec propadů ×15 | 214 | -786 | 10 | 0 | – |
| Rotace hybnosti ×5 | 1 133 | -867 | 94 | 0 | – |
| Kronos ×10 | 979 | -4 021 | 594 | 1 | – |
| Týdenní hybnost ×3 | 976 | -24 | 0 | 0 | ETH long od 2026-12-26T00:00 |
| Squeeze průraz ×10 | 1 318 | -682 | 32 | 0 | – |
| BTC ×3, jen drž | 642 | -1 358 | 1 | 1 | BTC long od 2026-12-03T16:00 |

## Dispečer fází

Agent, který strategie nasazuje jen ve fázích trhu, kde dřív vydělávaly: [reports/downtown_dispatch.md](downtown_dispatch.md), výzkum v [reports/downtown_regimes.md](downtown_regimes.md).
