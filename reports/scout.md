# 🔭 Lovec talentů – o čem se mluví, unlocky a supply

Aktualizováno 2026-12-16T09:15:08+00:00 · zdroje 12/17 · Agentown: Draft City (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8). Kód `research/scout.py`, AI část agent `talent-scout`.

Je to popis a seznam kandidátů ke sledování, ne vstupní signál. Pravidlo kandidáta „o čem se mluví“ (předem): ≥ 5 zmínek za 24 h z ≥ 3 zdrojů a ≥ 3× víc než průměr 7 dní. Každý kandidát se měří po 7 a 30 dnech proti BTC; měřítkem je náhodná mince z top 100.

## Úspěšnost kandidátů (proti BTC)

| druh | kandidátů | 7 d: změřeno | 7 d: lepší než BTC | 7 d: Ø proti BTC | 30 d: změřeno | 30 d: úspěšnost | 30 d: Ø |
|---|---:|---:|---:|---:|---:|---:|---:|
| 📣 o čem se mluví | 6 | 4 | 0,0 % | -4,98 % | 0 | – % | – |
| 🔥 CoinGecko trending | 29 | 13 | 15,4 % | -25,47 % | 0 | – % | – |
| 🤖 kandidáti AI lovce | 29 | 17 | 52,9 % | +3,85 % | 0 | – % | – |
| 🐒 náhodná kontrola | 14 | 7 | 57,1 % | -0,64 % | 0 | – % | – |

Pod 30 změřenými kandidáty je to malý vzorek – nic z toho neplatí jako ověřené.

## O čem se mluví (24 h)

| mince | zmínek 24 h | obvykle/den | × | zdrojů | témata | 24 h |
|---|---:|---:|---:|---:|---|---:|
| 📣 BNB (BNB) | 7 | 1,3 | 5,4 | 7 | listing, upgrade | +0,9 % |
| ETH (Ethereum) | 12 | 6,7 | 1,8 | 8 | upgrade, partnership, hack | +0,3 % |
| BTC (Bitcoin) | 37 | 44,9 | 0,8 | 14 | etf, upgrade, hack | -1,2 % |
| LINK (Chainlink) | 3 | 0,7 | 4,2 | 3 | etf, partnership | +1,0 % |
| WLFI (World Liberty Financial) | 2 | 0,3 | 4,0 | 1 | – | -3,9 % |
| AVAX (Avalanche) | 2 | 0,1 | 4,0 | 2 | partnership | +1,8 % |
| ZEC (Zcash) | 3 | 1,3 | 2,3 | 3 | upgrade | -2,2 % |
| XRP (XRP) | 3 | 3,9 | 0,8 | 3 | etf | -0,2 % |
| FLR (Flare) | 1 | 0,0 | 2,0 | 1 | upgrade | +0,9 % |
| ARB (Arbitrum) | 1 | 0,3 | 2,0 | 1 | unlock | -0,6 % |
| SHIB (Shiba Inu) | 1 | 0,3 | 2,0 | 1 | – | -0,1 % |
| CRO (Cronos) | 1 | 0,3 | 2,0 | 1 | unlock | -2,9 % |
| BTW (Bitway) | 1 | 0,4 | 2,0 | 1 | – | -5,8 % |
| AAVE (Aave) | 1 | 0,4 | 2,0 | 1 | – | -2,2 % |
| XLM (Stellar) | 1 | 0,0 | 2,0 | 1 | – | -2,6 % |

## Průzkum AI lovce (2026-12-15)

- **upgrade** ZEC 2026-12-17: NU8 na mainnetu 17. 12. kolem 03:22 UTC (blok 3 685 000): postkvantové transparentní adresy Bonsai – [Crypto Briefing – Zcash plans December 17 NU8 mainnet upgrade](https://cryptobriefing.com/zcash-nu8-mainnet-upgrade-december-17/)
- **unlock** BR 2026-12-20: Velký unlock 70,83 mil. BR (7,1 % celkové supply, ≈ 11 M$, ≈ 13,5 % tržní kapitalizace) pro insidery a soukromé investory – [Tokenomics.com – Bedrock unlocks](https://app.tokenomics.com/tokenomics/bedrock/unlocks)
- **unlock** ONDO 2027-01-18: Velký unlock 1,94 mld. ONDO (36,4 % uvolněné supply, ≈ 388 M$) – vývoj protokolu, růst ekosystému, soukromé prodeje – [Tokenomist – Ondo Finance](https://tokenomist.ai/ondo-finance)
- **listing** BNB 2026-12-15: Upbit 15. 12. otevřel BNB na trzích KRW, BTC a USDT (04:00 UTC); BANK a ZEST jen BTC a USDT (04:30 UTC) – [Coin Insider – BNB, BANK and ZEST set for Upbit trading on Dec. 15](https://www.coininsider.org/news/upbit-adds-bnb-won-trading-and-lists-bank-and-zest/)
- **buzz** O : O 15. 12. z 0,57 na 1,08 $ (≈ +89 %) na korejských nákupech a short squeezu; objem 58×, Upbit O/KRW až 89,4 % objemu – [KuCoin – Crypto daily market report 15. 12. 2026](https://www.kucoin.com/news/articles/crypto-daily-market-report-december-15-2026)
- **risk** ETH : Hacker z říjnového útoku na Binance prodal za 24 h 26 487 ETH (≈ 38 M$); drží dál ≈ 158 872 ETH (≈ 219 M$) – [Coinfomania – Binance hacker offloads 26,487 ETH](https://coinfomania.com/massive-eth-dump-binance-hacker-offloads-26487-eth/)
- **risk** BTW : ZachXBT 12. 12. obvinil spoluzakladatele Shane Qiu z kontroly ≈ 99 % supply BTW a pump-and-dumpu; Gate spustil šetření a varování na spotu i perpech – [BeInCrypto – ZachXBT calls this altcoin a pump and dump. It rose 20 % anyway](https://beincrypto.com/btw-token-rises-zachxbt-pump-and-dump/)
- **risk** Coinbase stahuje 10 tokenů 2027-01-04: Coinbase končí obchodování AXIS, AST, NOICE, SHDW, HONEY 4. 1. a GFI, AERGO, VOXEL, 00, INV 7. 1. 2027 (≈ 14:00 ET) – [BitcoinWorld – Coinbase to delist ten tokens in first week of 2027](https://bitcoinworld.co.in/coinbase-2027-delisting-ten-tokens/)
- **risk** KCS : Evropská komise navrhla v 22. sankčním balíčku proti Rusku zákaz transakcí s KuCoin (Reuters, 8. 12.) – [Cointelegraph – EU proposes KuCoin transaction ban in Russia sanctions package](https://cointelegraph.com/news/eu-proposes-kucoin-transaction-ban-russia-sanctions-package)
- **risk** BTC : Od 2.–3. 12. se přesunulo ≈ 19 800 BTC z 396 odměn těžby z let 2009–2010 (Galaxy); nic zatím na identifikované burzy – [Crypto Briefing – Galaxy tracks 19,800 early-mined Bitcoin moved to new addresses](https://cryptobriefing.com/galaxy-tracks-19800-early-mined-bitcoin/)
- **risk** BTC : Výprodej 14.–15. 12.: BTC pod 45 tis. $ (intradenně ≈ 43,75 tis.), likvidace 729 M$ (647 M$ longy), BTC ETF 14. 12. odliv 289 M$ (IBIT −154 M$); Fear & Greed 5 – [FXStreet – Bitcoin bleeds below $44,000 as G20 shakes markets](https://www.fxstreet.com/analysis/bitcoin-bleeds-below-44-000-as-gold-holds-3-700-and-g20-shakes-markets-202612151009)
- **risk** CFX : Conflux: abnormální tvorba bloků (eSpace stál ≥ 2 h 44 min, 13. 12.); Upbit, Bithumb, Coinone pozastavily vklady/výběry, Conflux chystá nouzový hard fork bez data – [Crypto Briefing – Upbit and Bithumb suspend CFX deposits and withdrawals](https://cryptobriefing.com/upbit-bithumb-suspend-cfx-conflux-block-issues/)
- **buzz** UNI : UNI: měřený nárůst zmínek 6× (scout.py) – Uniswap v postkvantové skupině Tempo (Stripe, Coinbase, Chainlink, Aave…) – [CoinStats/CryptoDaily – UNI holds steady as Uniswap joins Stripe and Coinbase in Tempo's quantum alliance](https://coinstats.app/news/3ac74e236ed220bbd1ac2021fc929a60e5eaf88c6514740bbe956106b057c576_UNI-Holds-Steady-as-Uniswap-Joins-Stripe-and-Coinbase-in-Tempos-Quantum-Alliance/)
- **airdrop** XTEN 2026-12-31: Extended (XTEN): podpis podmínek airdropu (300 mil. XTEN = 30 % supply) do 31. 12. 23:59 UTC; nevyzvednuté jde do Ecosystem Fund – [CryptoTicker – Die profitabelsten Krypto-Airdrops der Woche (KW 50)](https://cryptoticker.io/de/die-profitabelsten-krypto-airdrops-der-woche-kw-50-2026/)
- **risk** BTC : Ledger 11. 12. potvrdil chybu ve starších verzích aplikace Bitcoin (Taproot, bc1p); ohroženo ≈ 52 tis. adres s ≈ 1 211 BTC (Galaxy) – [The Block – Ledger confirms flaw in older Bitcoin app versions, urges Taproot users to move funds](https://theblock.co/news/business/2026-12-11-ledger-confirms-flaw-in-older-bitcoin-app-versions-urges-affected-taproot-users-to-move-funds-today-454711)
- **risk** AT : APRO (AT) po pákové rally ≈ +266 % (12. 12.) spadl ≈ −49 % za 24 h (CoinGecko trending #10) – [CoinMarketCap AI – Latest APRO (AT) news update](https://coinmarketcap.com/cmc-ai/apro/latest-updates/)
- **risk** BTC : Fed 9. 12. zvýšil sazby na 4,00–4,25 %; CPI za listopad (10. 12.) 3,7 % r/r podle čekání, jádro 2,9 % – lednové zvýšení zůstává ve hře – [Crypto Briefing – Bitcoin gets little macro relief as inflation keeps January rate hike in play](https://cryptobriefing.com/inflation-effect-on-bitcoin/)
- **buzz** BTC : Kvantové vyprávění dál hýbe trhem: 83 firem (Coinbase, Ripple, a16z…) se 9. 12. zavázalo k postkvantovým plánům – [The Block – Coinbase, Ripple and 81 crypto firms commit to post-quantum security](https://theblock.co/news/regulation/2026-12-09-coinbase-ripple-81-crypto-firms-commit-post-quantum-security-joint-letter-452800)
- **unlock** SAHARA 2026-12-26: Velký unlock: první cliff týmu 26. 12. – ≥ 416 mil. SAHARA (≈ 9,3 % oběžné supply), pak měsíčně od ledna 2027 – [Sahara AI – $SAHARA Token Unlock and Lockup Calendar](https://saharaai.com/blog/sahara-token-unlock-and-lockup-calendar)
- **unlock** XDC 2027-01-01: Velký unlock 841,18 mil. XDC (4,22 % oběžné supply, ≈ 20,4 M$) 1. 1. 2027 pro zakladatele, tým a ekosystém – [DefiLlama – XDC Network unlocks](https://defillama.com/unlocks/xdc-network)

## 🎟️ Pre-market a pre-IPO × skutečnost

Prémie jen při ověřené stejné jednotce kontraktu, jinak „nesrovnatelné“.

| aktivum | burza | kotace | reference | prémie | stav | po listingu |
|---|---|---|---|---:|---|---|
| Predict.fun (PREDICT) (token) | Aspecta Pre-Market (V3) | 1.1 USD za token (≈ FDV 1,1 mld. $ při 1 mld. supply) | 0.692 USD za token (listing_price) | +59 % | listováno | Kotace 1,10 $ = konec listopadu (rg.org); pre-market start říjen při FDV 800 M$, vrchol ≈ 1,90 $ 28. 10. Debut 0,692 $ (−37 % pod pre-marketem), ≈ 15 h po startu 0,894 $ (scout.py/CoinGecko). Poslední kotaci pre-marketu těsně před TGE jsem neviděl. ≈ 1 den po debutu 0,82 $ (−25 % pod pre-marketem 1,10 $, +18 % nad debutem), 7 dní −19,6 %, oběh 160 mil. (16 %), MC ≈ 131 M$ (DropsTab, jeden zdroj). 13. 12. 12:14 UTC 0,858 $ (+9,1 % za 24 h), ATH 0,946 $, ATL 0,550 $, MC ≈ 137 M$ – stále ≈ 22 % pod pre-marketem 1,10 $, +24 % nad debutem (CoinGecko). |
| Anthropic (ANT) (ipo) | MEXC ANTUSDT Pre-IPO Futures | 100.6 USD za akcii (po rebase 17. 11.) | 83.0 USD za akcii (ipo_price) | +21 % | listováno | Kotace 100,60 $ v 02:50 UTC 19. 11. (před prvním obchodem). Perp zavřel 1. den na 98,33 $ (+18 % nad IPO), ≈ 1 % od uzávěru akcie 97,17 $. Po 7 dnech cenu kontraktu nemám; akcie 24. 11. pod 83 $, 27. 11. uzávěr 91,88 $. |
| Anthropic (ANT) (ipo) | Bybit ANTHROPICUSDT → ANTUSDT Pre-IPO perpetual | 1340.0 USD za 1/1 000 000 000 odhadované tržní kapitalizace (≈ implikovaná valuace v mld. $) | 83.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Nesrovnatelné – jiná jednotka (1 340 = ≈ 1,34 bil. $ valuace, ne cena akcie). Kotaci Bybitu po rebase a po listingu jsem nenašel. |
| Anthropic (ANT) (ipo) | Hyperliquid – trade.xyz xyz:ANT (HIP-3) | 110.48 USD za akcii třídy A | 83.0 USD za akcii (ipo_price) | +33 % | listováno | Kotace 110,48 $ v ≈ 16:44 UTC 19. 11., o 0,91 % pod otevírací cenou akcie 111,50 $. 11. 11. mark 103,93 $ (+33 % nad horní hranici rozpětí 78 $). Cenu kontraktu po 1 a 7 dnech nemám; akcie zavřela 1. den 97,17 $, 27. 11. 91,88 $. |
| SpaceX (SPCX) (ipo) | Hyperliquid SPCX pre-IPO perps | None USD za akcii (podle titulků, specifikaci kontraktu jsem neověřil) | 135.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Perps večer před IPO 162–180 $ za akcii (≈ +20 až +33 % nad IPO 135 $, Yahoo Finance/Barchart); akcie 1. den +19 % (Morningstar). Závěr 4. 12.: 132,01 $ – pod IPO i pod kotací perpů. Poslední 180denní lock-up skončil po závěru 8. 12.: až 797,6 mil. akcií (≈ 105 mld. $) volných od 9. 12. Po konci lock-upu: xyz:SPCX (trade.xyz, převedený na listovanou akcii) mark 144,05 $ k 14. 12. (Castle Labs) – ≈ +6,7 % nad IPO, pod kotací pre-IPO perpů. |
| OpenAI (ipo) | Hyperliquid – Entropy io:OAI (HIP-3) | 1355.5 mld. USD plně zředěné valuace (1 175 = 1,175 bil. $), ne cena akcie | 1250.0 mld. USD valuace (last_round) | +8 % | před listingem | – |
| Unitree Robotics (688836) (ipo) | Hyperliquid – trade.xyz xyz:UNITREE (HIP-3) | 93.0 USD za akcii (odvozeno: 92–94 $ ≈ 38 mld. $ valuace, Allium) | 22.37 USD za akcii (150,80 CNY) (ipo_price) | +316 % | listováno | Akcie otevřela na 1 100 CNY (163,12 $, +629 % nad IPO) – o ≈ 75 % výš než pre-market; kontrakt pak ≈ 121 $ (krátce > 140 $). Pre-market tedy výrazně PODCENIL debut. Cenu po 7 dnech nemám. |
| Moonshot AI (ipo) | Aster MOONSHOTUSD1 | 52.66 neověřeno (snad mld. USD valuace) | 50.0 mld. USD valuace (last_round) | nesrovnatelné | před listingem | – |
| OpenAI (ipo) | tokenizované pre-IPO (Bitget PREOPAI/USDT, Gate OPENAI/USDT) a perpy (Gate, Binance, Bitget, Hyperliquid) | 863.22 USD za tokenizovaný podíl (spot); perpy ≈ 1 274–1 343 $ | 1250 mld. $ valuace (jednání o kole ≈ 30 mld. $, 22. 10. 2026, neuzavřeno) (last_round) | nesrovnatelné | před listingem | – |
| Extended (XTEN) (token) | Hyperliquid pre-launch perp | 0.15966 USD za token (mark 29. 11. 05:20 UTC) | None USD za token (listing_price) | nesrovnatelné | listováno | Cenu prvního obchodu jsem nenašel. 1. 12. 04:23 UTC 0,1415 $ (rozpětí 24 h 0,1086–0,151 $) – ≈ 11 % pod markem pre-launch perpu (můj výpočet, jednotka shodná jen předpokladem). Před TGE perp: vrchol 0,2998 $ 27. 10., minimum 0,1585 $ 15. 11. (CoinGabbar). 1. 12. 04:23 UTC 0,1415 $ (+9,5 % za den, CoinGecko přes CoinGabbar) ≈ 11 % pod markem pre-launch perpu 0,15966 $ (29. 11.). Cena 1. obchodu stále nevím. |

## Titulky o airdropech a unlockech (7 dní, měřeno)

- airdrop · nový projekt · [Remittix Reveals RTX Airdrop Plans and Team Token Locks Ahead of December 20 X Spaces AMA - Nerdbot](https://news.google.com/rss/articles/CBMivgFBVV95cUxOWGRkejFVQm94MXJucGVISENCS3hHaVRoYTVhcFphUld2ZTQ0NG5QTDVkdFJHdWZ4eTRrTUtaU1JRdTN5NkV2Y3lNbWR3WHlHQU41d3V5b1dMZ093QU1mNWNGejZuS0UwOG5GNlpkaTRWLXdKZS1XRlBhRmhVZ1FLSXk4Z2txNU9idXJhZWpmdUx1MzRaRHFqVkprOHRMa2RsbnlBVGlzYU55U0NUSy1QeE03T0g5VFJFYzJoZGRn?oc=5) (Nerdbot)
- airdrop · nový projekt · [Crypto airdrops week 51/2026: Jumper, StandX, Extended, VAR - CryptoTicker.io](https://news.google.com/rss/articles/CBMihwFBVV95cUxNZjB3bGxfM3JwWnFLVFJnamRGMk5WQmswclBWZGpVMkNtRjFxREJaRjBXc3p0c1lLNC14UVpiTEU3aHZxOS1YUGZwYlFRQnI5Wjk1UC1fZTJhNWE3MmFmT0dzMV9jM2MtdXc2NU9MSXpVTmNuN1lOMDg4LUc1SXZlb2dPVFNxcW8?oc=5) (CryptoTicker.io)
- unlock · STRK · [Starknet Price Gains 15% After Token Unlock as Short Sellers Lose $2.35M - The Crypto Times](https://news.google.com/rss/articles/CBMirgFBVV95cUxQd2d4TlVnN0pZZl83bTlaMkFOeUlCb1I2eFB6OGZxcWg3MFdselZlX253ZGdiY3BvVjF0N082NHJGY1U5eXB1RkJDTFgweThoQ1dVaTljcFlTMmJOYlpzenJfSDRXSWpWdFhUR3RLTlJFZ0VSSWNYR21IZEN4UDNSbTFYQ1d1bUFEbFNENFY5UWRmbGpQMC1EZlNXeXA3aFFXSVM3dVNjamNSdkpBZWc?oc=5) (The Crypto Times)
- unlock · CRO · [Cronos to Unlock 1.17 Billion CRO on December 16 - TradingView](https://news.google.com/rss/articles/CBMiqgFBVV95cUxNQ0JodU43OHRSTUpGTVdEM0oxeGV4anNwc2dIa2lENHdSbURBZkJ3YzR6V244Tl9FYkZheGE0SjBTT3J3eVBwVWNFd1p6RVE0NldLSS1vMHJBOERqaWVWVjA5ZnI2RXlobDZ6aHVhdy0zaHVZbWI1RjgxR1V5cURDZ05mZXg4OFBEeEhhSk5WcGtKcW1IczZiOG9qa2lMTHpVR1JBM1VBWlBlZw?oc=5) (TradingView)
- unlock · ARB · [Arbitrum to Unlock 92.65 Million ARB Tokens in December - TradingView](https://news.google.com/rss/articles/CBMiswFBVV95cUxQN0VIY3U2Zk9qNVdERklfb2U5QmJBX3pHekZlMXRHcW1MS3FwdTB3cXV5ZHBlVkhWMUI0ZjlJUTlrU0xxRy1najBMYnFBeW0wZDUxN2NheXlqODZjZDhFckpMRk5Sdm90bk1PNGJJUUR6YVBKLVM2MG1RRGJCRTZhUEM5NjdpYWtXY1c2TTd3VTVqWUtTUU1MZ0RlOG9QRC0tQ1RkcHJMc0pJcFJhX2F2YkJkRQ?oc=5) (TradingView)
- unlock · nový projekt · [Six Token Unlocks Worth $23.3M Due at the Same Minute - Altcoin Buzz](https://news.google.com/rss/articles/CBMia0FVX3lxTE10OHlKLVVzOU94bktpZUgya0Y2SFFCeFJzM1cwVmZLMFh6NHlndkhTWmR6RDcxUWZEVF9Ib2lleG9Wc3NzeTJMUjA1UVV5TzlYUWY2X2ItN1RzT2FmQkxRb2VMb3psVXN0aXp3?oc=5) (Altcoin Buzz)
- unlock · STRK · [Starknet’s STRK Gains 4.34% Ahead of Dec. 15 Token Unlock - www.tokenpost.com](https://news.google.com/rss/articles/CBMiWkFVX3lxTE9lR1FpcXI3Sjl4Wk5qb3RSbkZwRzBhcDZEbVgySmNSbTg4N3JJUDFPNFFVdXhmWTRJRUxBZFVwcWlIZV9Ba0l5UDNwMS1Vb3hxNDBxZDZ6SUEwZw?oc=5) (www.tokenpost.com)
- unlock · STRK · [Starknet’s rally has no catalyst and a 127M token unlock ahead: Will STRK plummet? - AMBCrypto](https://news.google.com/rss/articles/CBMipAFBVV95cUxQYUkwczA5Qk9kanRuSXVUcURHZ2syeHJQTXNxMER0YXRVbHBQSmRFODRvZjltQWlrd2lYaU51M3prNkFYeVBsZ1FxS1lWSHFmQ3paVHZqNkdCdjF4VkNGNTlrMUI4Qkg4T0xucnJDa3p4dGFCYzFncjZIWjZfeS1XR29HVkZPOW1qODhqNUVvOFZ5WkF2TGxjMnZ4OVc1Y0xvLU0tVw?oc=5) (AMBCrypto)
- unlock · SENT · [RootData: SENT to Unlock 318.44 Million Tokens on December 22 - TradingView](https://news.google.com/rss/articles/CBMiwAFBVV95cUxNeHhfeUJXbUNtVE9oWmRmbDVnOF9aOVprOTQ3X01MY1k2YmxuNjdqWXJBOFN2eUdvTENyRU1yNk9KRHBVUEk2Qzdydmx5ejFyb3pFLXFVekkyejQyWEs2Y0VIeUdFM3JndHM4cGdUTkxEVUZXSkJaQWUxQXlIajNUVUh5a1A0c0Q5dVluMmVNYVJtUzNwN1hGX192NnJIMWc5NUk0c0hJbzFjNm9sbU1qTlphSjNoX3A1UVNjdWFQUkU?oc=5) (TradingView)
- unlock · PIEVERSE · [Weekly token unlocks: $301.81 million scheduled, led by PIEVERSE and PUMP - TOKENPOST](https://news.google.com/rss/articles/CBMiWkFVX3lxTFBGY18xVE5CZGxhZjBNaG9fWFRzWm9IWEJIdmdTUUZYbFB1REd6X0xBeVNLZmEyQm9wNUZidHdmMXRKa2xaQU1ZVGFfOVJTSy1ZT01BV20yQjdZQQ?oc=5) (TOKENPOST)
- unlock · nový projekt · [Regulation Alone Won’t Unlock Institutional Capital in the UAE’s Digital Asset Market, CertiK Says - CoinDesk](https://news.google.com/rss/articles/CBMi5AFBVV95cUxOUG5aQkp4Qmg1ZUNfdFl4aHIyMTJtUnlSYzZxUXotRmZQczRnaVF2QnpRRDl3Y3pFdzZDSUNnS01XQXprMW5ybjMtQzdSMjZpNHBmcEQwYllDZ2lFanAwTUljX094ZGdaNFBiNEUwbmk4ZUt5OG1icS1xb0JYMU01aE9qNDdmUFZjY05feVZMWTl2RzFWWGh3a0ZoejB0U0xobDd4NjJDMVBYdnZiYTNHbUxzSzRuRFJONlFLWjZVQzFPVlFvM29SN0hicWVlVkpYaVphLWNNdGdhM3VraGhFVkhaX04?oc=5) (CoinDesk)
- airdrop · nový projekt · [Ozak AI Update: What Does the Missing TGE Date Mean for OZ Price? - CoinGabbar](https://news.google.com/rss/articles/CBMifkFVX3lxTE15VmVSYmQydm8xZXRDclpTUExEYURNd1ZyZFFaYkNJbFhrSXlIRFYyR25fSUdVVzZPV1pBenZJQ0oxcUpCOGVvWUVIVEM3U1ZjdS0wUmpxMnR1QkJKSWJPYjRFSFR2MUVNWk1mbFd1WWtfa1Bld3F2bi1VYUkxZw?oc=5) (CoinGabbar)

## Supply (150 největších mincí)

Plně v oběhu (≥ 99 % max. supply): OKB, QNT, PEPE, SKY, NEXO, 币安人生, ETHFI, APEPE, VET, BEAM, NFT, BONK, KOGE, ZBCN

Nejvíc tokenů teprve přijde (v oběhu < 60 % max. supply): ADI 4 %, BTW 7 %, PI 11 %, CAP 16 %, O 16 %, STABLE 18 %, PEARL 20 %, SENT 21 %, M 23 %, HYPE 24 %, LIT 25 %, UB 25 %, WLFI 27 %, PIEVERSE 27 %, WBT 30 %

## Zdroje

- CoinGecko trhy: ok (228)
- CoinGecko trending: ok (15)
- CoinDesk: chyba: HTTPError
- Cointelegraph: ok (30)
- The Block: ok (20)
- Decrypt: ok (37)
- CryptoSlate: ok (10)
- Blockworks: ok (40)
- Bitcoin Magazine: ok (10)
- Google News: altcoiny: ok (40)
- Google News: airdropy: ok (31)
- Google News: unlocky: ok (9)
- Google News: partnerství: chyba: HTTPError
- Google News: listingy: ok (40)
- Reddit r/CryptoCurrency: chyba: HTTPError
- Reddit r/CryptoMarkets: chyba: HTTPError
- Reddit r/altcoin: chyba: HTTPError

Nejde o finanční poradenství.
