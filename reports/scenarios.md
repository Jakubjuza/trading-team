# Scénáře na delších timeframech (2026-12-10)

Denní svíčky 8 mincí (BTC, ETH, SOL, XRP, ADA, LINK, AVAX, DOGE). Scénáře = percentily historických výnosů normovaných volatilitou, přenesené na dnešní volatilitu mince. Kalibrace: percentily jen z dat do konce roku 2021, porovnané se skutečností od roku 2022 (data, která model neviděl).

Jednorázový test (empirický střed, data do 2021 → od 2022):

| Horizont | Pod medvědím (cíl 10 %) | Nad mediánem (cíl 50 %) | Nad býčím (cíl 10 %) | V pásmu (cíl 80 %) | Dní testu |
|---|---|---|---|---|---|
| 4 týdny | 14 % | 41 % | 6 % | 80 % | 14208 |
| 13 týdnů | 19 % | 36 % | 5 % | 76 % | 13704 |
| 26 týdnů | 22 % | 29 % | 5 % | 73 % | 12976 |

**Kalibrace po letech 2022–2026** (každý rok jen z dat před ním) – dvě varianty středu:

| Varianta | Horizont | Pod medvědím (10 %) | Nad mediánem (50 %) | Nad býčím (10 %) | V pásmu (80 %) |
|---|---|---|---|---|---|
| empirický střed | 4 týdny | 13 % | 45 % | 7 % | 80 % |
| empirický střed | 13 týdnů | 14 % | 43 % | 6 % | 79 % |
| empirický střed | 26 týdnů | 17 % | 38 % | 6 % | 77 % |
| neutrální střed | 4 týdny | 12 % | 45 % | 7 % | 80 % |
| neutrální střed | 13 týdnů | 13 % | 44 % | 6 % | 81 % |
| neutrální střed | 26 týdnů | 11 % | 46 % | 6 % | 83 % |

Chyba kalibrace (součet odchylek od cílů, menší = lepší): empirický střed 0.477, neutrální střed 0.305. Skener používá: neutrální střed.

Směr podle režimu (týden nad/pod EMA21 × měsíc nad/pod SMA10) – P(růst) v datech do 2021 vs. od 2022:

| Horizont | Režim | Do 2021 | Od 2022 | Dní testu |
|---|---|---|---|---|
| 4 týdny | týden ↑ · měsíc ↑ | 55 % | 39 % | 4275 |
| 4 týdny | týden ↑ · měsíc ↓ | 54 % | 51 % | 1163 |
| 4 týdny | týden ↓ · měsíc ↑ | 55 % | 43 % | 1612 |
| 4 týdny | týden ↓ · měsíc ↓ | 61 % | 48 % | 7158 |
| 13 týdnů | týden ↑ · měsíc ↑ | 65 % | 41 % | 3977 |
| 13 týdnů | týden ↑ · měsíc ↓ | 49 % | 45 % | 1100 |
| 13 týdnů | týden ↓ · měsíc ↑ | 69 % | 46 % | 1534 |
| 13 týdnů | týden ↓ · měsíc ↓ | 56 % | 46 % | 7093 |
| 26 týdnů | týden ↑ · měsíc ↑ | 73 % | 42 % | 3941 |
| 26 týdnů | týden ↑ · měsíc ↓ | 66 % | 43 % | 1021 |
| 26 týdnů | týden ↓ · měsíc ↑ | 66 % | 54 % | 1534 |
| 26 týdnů | týden ↓ · měsíc ↓ | 65 % | 46 % | 6480 |

Čtení: rozpětí jsou použitelná, když skutečnost padá pod medvědí a nad býčí scénář zhruba v 10 % případů. Směr podle režimu se mezi obdobími neudržel (do 2021 býčí historie), proto ho desk nepoužívá jako pravděpodobnost. Okna se překrývají → nezávislých období je mnohem méně než dní.

Nejde o finanční poradenství.
