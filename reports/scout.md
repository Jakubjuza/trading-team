# 🔭 Lovec talentů – o čem se mluví, unlocky a supply

Aktualizováno 2026-12-27T20:48:50+00:00 · zdroje 13/18 · Agentown: Draft City (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8). Kód `research/scout.py`, AI část agent `talent-scout`.

Je to popis a seznam kandidátů ke sledování, ne vstupní signál. Pravidlo kandidáta „o čem se mluví“ (předem): ≥ 5 zmínek za 24 h z ≥ 3 zdrojů a ≥ 3× víc než průměr 7 dní. Každý kandidát se měří po 7 a 30 dnech proti BTC; měřítkem je náhodná mince z top 100.

## Úspěšnost kandidátů (proti BTC)

| druh | kandidátů | 7 d: změřeno | 7 d: lepší než BTC | 7 d: Ø proti BTC | 30 d: změřeno | 30 d: úspěšnost | 30 d: Ø |
|---|---:|---:|---:|---:|---:|---:|---:|
| 📣 o čem se mluví | 9 | 8 | 25,0 % | -1,75 % | 0 | – % | – |
| 🔥 CoinGecko trending | 61 | 41 | 22,0 % | -16,31 % | 0 | – % | – |
| 🤖 kandidáti AI lovce | 45 | 35 | 62,9 % | -1,91 % | 0 | – % | – |
| 🐒 náhodná kontrola | 25 | 18 | 44,4 % | -5,34 % | 0 | – % | – |

Pod 30 změřenými kandidáty je to malý vzorek – nic z toho neplatí jako ověřené.

## O čem se mluví (24 h)

| mince | zmínek 24 h | obvykle/den | × | zdrojů | témata | 24 h |
|---|---:|---:|---:|---:|---|---:|
| BTC (Bitcoin) | 22 | 43,3 | 0,5 | 16 | etf, unlock | +1,1 % |
| PIEVERSE (Pieverse) | 2 | 0,0 | 4,0 | 2 | – | +4,0 % |
| LDO (Lido DAO) | 2 | 0,1 | 4,0 | 2 | hack | +1,6 % |
| BAT (Basic Attention) | 2 | 0,0 | 4,0 | 1 | – | +0,8 % |
| ETH (Ethereum) | 7 | 9,3 | 0,8 | 6 | hack | +1,2 % |
| ZEC (Zcash) | 3 | 3,3 | 0,9 | 3 | etf | +0,3 % |
| STRK (Starknet) | 1 | 0,4 | 2,0 | 1 | – | -1,2 % |
| WLFI (World Liberty Financial) | 1 | 0,4 | 2,0 | 1 | – | +0,4 % |
| LTC (Litecoin) | 1 | 0,0 | 2,0 | 1 | – | +0,1 % |
| GRAM (Gram (prev. Toncoin)) | 1 | 0,1 | 2,0 | 1 | – | -0,1 % |
| XMR (Monero) | 1 | 0,0 | 2,0 | 1 | – | +1,6 % |
| NEO (NEO) | 1 | 0,0 | 2,0 | 1 | listing | +1,1 % |
| ADA (Cardano) | 1 | 1,0 | 1,0 | 1 | – | -1,9 % |
| DOGE (Dogecoin) | 1 | 1,1 | 0,9 | 1 | – | -1,0 % |
| HYPE (Hyperliquid) | 1 | 1,1 | 0,9 | 1 | – | +0,3 % |

## Průzkum AI lovce (2026-12-25)

- **risk** Binance – Monitoring Tag : Binance 24. 12. přidal Monitoring Tag 8 mincím: BB, JOE, OM (MANTRA), RVN, SAGA, STRAX, TNSR, WAXP – [Binance Square – #MonitoringTag (24. 12.)](https://www.binance.com/en/square/hashtag/monitoringtag)
- **upgrade** SCR 2027-01-06: Scroll mění L2 na permissioned síť pro AI: konec podpory DeFi, upgrade 6. 1. 2027; SCR se přesune na Ethereum (1:1) – [Crypto Briefing – Scroll plans to migrate SCR to Ethereum mainnet](https://cryptobriefing.com/scroll-migrates-scr-ethereum-mainnet/)
- **risk** Butter Network – exploit schválení : Butter Network (24. 12.): útočník přes stará schválení Router V3 vybral ≈ 3,2 M$ z ≈ 179+ peněženek (ETH, BNB Chain, Arbitrum, Base, Tron) – [GNcrypto – Butter Network urges token revocations after $3.2M exploit](https://www.gncrypto.news/news/butter-network-token-revocations-3-2-million-exploit/)
- **risk** Paribu – hack burzy : Turecká burza Paribu (22. 12.): z hot walletů za 12 minut ≈ 13,6 M$, z toho ≈ 2,08 M$ ve fan tokenech (GAL, AFC, BAR, PSG) prodaných na DEX Kayen (Chiliz) – [Blockonomi – Paribu hack drains $13.6 million in 12 minutes](https://blockonomi.com/paribu-hack-drains-13-6-million-from-turkish-exchange-in-12-minutes/)
- **risk** BTC : 24. 12.: pět navazujících transakcí přesunulo za < 2 h 40 457 BTC (≈ 1,94 mld. $); cílová adresa 38 407 BTC, vlastník neznámý – [The Crypto Basic – What happened in crypto on December 24, 2026](https://thecryptobasic.com/2026/12/24/tcb-daily-edition-what-happened-in-crypto-on-december-24-2026/)
- **partnership** AAVE : Aave App (23. 12.) spustila pro uživatele v USA virtuální bankovní účty (číslo účtu a routing, ACH, wire, FedNow) přes Bridge (Stripe) – [crypto.news – Aave App US direct deposit and virtual accounts](https://crypto.news/aave-app-us-direct-deposit-virtual-accounts/)
- **listing** NOT : Bithumb 24. 12. otevřel trh NOT/KRW (Notcoin) – [ChainCatcher – Bithumb will launch Notcoin KRW market](https://www.chaincatcher.com/en/article/2315170)
- **buzz** ZEC : ZEC: po skoku 22. 12. (588 → 845 $, Binance) 23. 12. vrácení ≈ 63 % růstu na 684–700 $; měřené zmínky 6,3× (scout.py) – [AirdropAlert – ZEC quantum retrace: Zcash gives back 63 % of the pump](https://airdropalert.com/blogs/zec-quantum-retrace/)
- **buzz** BTC : BTC 25. 12. poprvé od 9. 12. nad 50 tis. $ (OKX max 50 289,70 $ těsně před expirací opcí); ETF 24. 12. +281,7 M$ – [TokenPost – Bitcoin tops $50,000, more than two-week high (25. 12.)](https://www.tokenpost.com/news/investing/82221)
- **partnership** ALGO : ALGO +12 % (24 h) po spuštění World Chess Passport na Algorandu (22. 12.) – [DailyCoin – Algorand up 12 % on World Chess Passport news](https://dailycoin.com/algorand-surges-12-on-world-chess-passport-news)
- **buzz** ZIL : ZIL +20,6 % (24 h) po integraci ověřování identity firem (pilot v Japonsku, export použitých autodílů) – [KuCoin – Crypto Daily Market Report Dec 24, 2026](https://www.kucoin.com/news/articles/crypto-daily-market-report-december-24-2026)
- **buzz** Regulace USA: CFTC perpy a GENIUS Act : CFTC (Selig, 22. 12.) nařídila připravit pravidla pro krypto perpetual kontrakty a tokenizovaný collateral; Treasury vydalo finální pravidla GENIUS Act – [TokenPost – CFTC seeks rules for crypto perpetual contracts under existing authority](https://www.tokenpost.com/news/regulation/80901)
- **risk** DOGE : Exploit mostu doge.gay (20. 12.): ≈ 2 septiliony nekrytých DOGE na Ethereu a BNB Chain, útočník získal ≈ 4,9 M$ – [FinanceFeeds – Dogecoin bridge exploit: fake DOGE nets an attacker about $4.9 million](https://financefeeds.com/dogecoin-bridge-exploit-fake-doge-nets-an-attacker-about-4-9-million/)
- **risk** Coinbase – ukončení obchodování 2027-01-22: Coinbase 22. 1. 2027 (≈ 14:00 ET) pozastaví obchodování BLUR, DOLO, PNUT, A8 a HIGH – [crypto.news – Coinbase to halt trading in Blur, Dolomite and three others](https://crypto.news/coinbase-blur-dolomite-five-token-trading-suspension)
- **listing** DAWN : Coinbase zařadil Dawn (DAWN) do roadmapy listingů (23. 12., @CoinbaseAssets) – [ChainCatcher – Coinbase has included DAWN in its listing roadmap](https://www.chaincatcher.com/en/article/2315068)
- **upgrade** ZRO 2027-03-31: LayerZero přesune governance na blockchain Zero hard forkem 31. 3. 2027; hard fork odemkne stakované ZRO – [Crypto Briefing – LayerZero plans to move governance to the Zero blockchain after March 2027 hard fork](https://cryptobriefing.com/layerzero-governance-zero-blockchain-hard-fork/)
- **upgrade** XRP : XRP Ledger: postkvantový upgrade, hlasování validátorů plánováno na Q1 2027 – [KuCoin – Crypto Daily Market Report Dec 24, 2026](https://www.kucoin.com/news/articles/crypto-daily-market-report-december-24-2026)
- **upgrade** CRO 2027-01-12: Upgrade sítě 12. 1. 2027: konec nové emise CRO a start pálení 50 mld. CRO ze strategické rezervy (1,25 mld./měsíc do března 2030) – [Coinpaper – Why is Cronos down despite its biggest tokenomics overhaul](https://coinpaper.com/40860/why-is-cronos-cro-down-today-despite-its-biggest-tokenomics-overhaul-in-years)
- **partnership** SOL : Solana Foundation a Stage Five (Jižní Korea): blockchainové služby v mobilních tarifech a platby stablecoiny – [PrimeXBT – Solana and Stage Five plan blockchain services for South Korean mobile plans - PrimeXBT](https://news.google.com/rss/articles/CBMipgFBVV95cUxOUjM3a3EyX1N5ZHlXQUpGalV2NXJjSmZpWHNkYUF1UEE0Y280YUpHdllCdnlIWkFWeWJwT0tGU1FxTGM0ZmlSRko4bkUxek90UHZWRFpoSGdQUF92WW5MSUQzM2dwanAxZG1YeXQ3TVlvUlNtTUdUcUE0RzM1cDNkWmhncFdTSkVKc0U1Rm1DNklGSWxnTnhmXzVzY2dDcWgzRmRHUW53?oc=5)
- **risk** ONDO : ONDO 21.–22. 12. −16 až −23 % po rozhodnutí soudu v Delaware: Kathleen Allman (matka zesnulého zakladatele) se platně jmenovala CEO a sestavila board – [Cointelegraph – Ondo founder's mother wins battle for control](https://cointelegraph.com/news/ondo-founder-mother-win-battle-control)

## 🎟️ Pre-market a pre-IPO × skutečnost

Prémie jen při ověřené stejné jednotce kontraktu, jinak „nesrovnatelné“.

| aktivum | burza | kotace | reference | prémie | stav | po listingu |
|---|---|---|---|---:|---|---|
| DeepSeek (ipo) | Polymarket Perps DEEPSEEK (+ LBank, MEXC; Bybit DEEPSEEKUSDT od 22. 12.) | 334.86 mld. USD plně zředěné valuace (1 $ = 1 mld. $), ne cena akcie | 90.0 mld. USD valuace (soukromé kolo, říjen 2026) (last_round) | +272 % | před listingem | – |
| Anduril (ipo) | Polymarket Perps (pre-IPO perp) | 129.96 mld. USD plně zředěné valuace (1 $ = 1 mld. $), ne cena akcie | 61.0 mld. USD valuace (Series H, 5 mld. $) (last_round) | +113 % | před listingem | – |
| Predict.fun (PREDICT) (token) | Aspecta Pre-Market (V3) | 1.1 USD za token (≈ FDV 1,1 mld. $ při 1 mld. supply) | 0.692 USD za token (listing_price) | +59 % | listováno | Kotace 1,10 $ = konec listopadu (rg.org); pre-market start říjen při FDV 800 M$, vrchol ≈ 1,90 $ 28. 10. Debut 0,692 $ (−37 % pod pre-marketem), ≈ 15 h po startu 0,894 $ (scout.py/CoinGecko). Poslední kotaci pre-marketu těsně před TGE jsem neviděl. ≈ 1 den po debutu 0,82 $ (−25 % pod pre-marketem 1,10 $, +18 % nad debutem), 7 dní −19,6 %, oběh 160 mil. (16 %), MC ≈ 131 M$ (DropsTab, jeden zdroj). 13. 12. 12:14 UTC 0,858 $ (+9,1 % za 24 h), ATH 0,946 $, ATL 0,550 $, MC ≈ 137 M$ – stále ≈ 22 % pod pre-marketem 1,10 $, +24 % nad debutem (CoinGecko). |
| Anthropic (ANT) (ipo) | MEXC ANTUSDT Pre-IPO Futures | 100.6 USD za akcii (po rebase 17. 11.) | 83.0 USD za akcii (ipo_price) | +21 % | listováno | Kotace 100,60 $ v 02:50 UTC 19. 11. (před prvním obchodem). Perp zavřel 1. den na 98,33 $ (+18 % nad IPO), ≈ 1 % od uzávěru akcie 97,17 $. Po 7 dnech cenu kontraktu nemám; akcie 24. 11. pod 83 $, 27. 11. uzávěr 91,88 $. |
| Anthropic (ANT) (ipo) | Bybit ANTHROPICUSDT → ANTUSDT Pre-IPO perpetual | 1340.0 USD za 1/1 000 000 000 odhadované tržní kapitalizace (≈ implikovaná valuace v mld. $) | 83.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Nesrovnatelné – jiná jednotka (1 340 = ≈ 1,34 bil. $ valuace, ne cena akcie). Kotaci Bybitu po rebase a po listingu jsem nenašel. |
| Anthropic (ANT) (ipo) | Hyperliquid – trade.xyz xyz:ANT (HIP-3) | 110.48 USD za akcii třídy A | 83.0 USD za akcii (ipo_price) | +33 % | listováno | Kotace 110,48 $ v ≈ 16:44 UTC 19. 11., o 0,91 % pod otevírací cenou akcie 111,50 $. 11. 11. mark 103,93 $ (+33 % nad horní hranici rozpětí 78 $). Cenu kontraktu po 1 a 7 dnech nemám; akcie zavřela 1. den 97,17 $, 27. 11. 91,88 $. Akcie 14. 12. intradenně rekord 131,18 $, uzávěr 123,21 $ (+48 % nad IPO); 15. 12. konec lock-upu až 303 mil. akcií (≈ 2,2 %), další 5. 1. (303 mil.) a 19. 1. 2027 (353 mil.) – riziko i pro equity perpy. Robinhood stock token ANT na Uniswapu 15. 12. ≈ 129–130 $ (mcap jen ≈ 3,5 M$). 21. 12.: akcie ANT −4,24 % první den v Nasdaq-100 (KuCoin 22. 12.). |
| SpaceX (SPCX) (ipo) | Hyperliquid SPCX pre-IPO perps | None USD za akcii (podle titulků, specifikaci kontraktu jsem neověřil) | 135.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Perps večer před IPO 162–180 $ za akcii (≈ +20 až +33 % nad IPO 135 $, Yahoo Finance/Barchart); akcie 1. den +19 % (Morningstar). Závěr 4. 12.: 132,01 $ – pod IPO i pod kotací perpů. Poslední 180denní lock-up skončil po závěru 8. 12.: až 797,6 mil. akcií (≈ 105 mld. $) volných od 9. 12. Po konci lock-upu: xyz:SPCX (trade.xyz, převedený na listovanou akcii) mark 144,05 $ k 14. 12. (Castle Labs) – ≈ +6,7 % nad IPO, pod kotací pre-IPO perpů. |
| OpenAI (ipo) | Hyperliquid – Entropy io:OAI (HIP-3) | 1500.8 mld. USD plně zředěné valuace (1 175 = 1,175 bil. $), ne cena akcie | 1250.0 mld. USD valuace (last_round) | +20 % | před listingem | – |
| Unitree Robotics (688836) (ipo) | Hyperliquid – trade.xyz xyz:UNITREE (HIP-3) | 93.0 USD za akcii (odvozeno: 92–94 $ ≈ 38 mld. $ valuace, Allium) | 22.37 USD za akcii (150,80 CNY) (ipo_price) | +316 % | listováno | Akcie otevřela na 1 100 CNY (163,12 $, +629 % nad IPO) – o ≈ 75 % výš než pre-market; kontrakt pak ≈ 121 $ (krátce > 140 $). Pre-market tedy výrazně PODCENIL debut. Cenu po 7 dnech nemám. |
| Moonshot AI (ipo) | Aster MOONSHOTUSD1 | 52.66 neověřeno (snad mld. USD valuace) | 50.0 mld. USD valuace (last_round) | nesrovnatelné | před listingem | – |
| OpenAI (ipo) | tokenizované pre-IPO (Bitget PREOPAI/USDT, Gate OPENAI/USDT) a perpy (Gate, Binance, Bitget, Hyperliquid) | 863.22 USD za tokenizovaný podíl (spot); perpy ≈ 1 274–1 343 $ | 1250 mld. $ valuace (jednání o kole ≈ 30 mld. $, 22. 10. 2026, neuzavřeno) (last_round) | nesrovnatelné | před listingem | – |
| Extended (XTEN) (token) | Hyperliquid pre-launch perp | 0.15966 USD za token (mark 29. 11. 05:20 UTC) | None USD za token (listing_price) | nesrovnatelné | listováno | Cenu prvního obchodu jsem nenašel. 1. 12. 04:23 UTC 0,1415 $ (rozpětí 24 h 0,1086–0,151 $) – ≈ 11 % pod markem pre-launch perpu (můj výpočet, jednotka shodná jen předpokladem). Před TGE perp: vrchol 0,2998 $ 27. 10., minimum 0,1585 $ 15. 11. (CoinGabbar). 1. 12. 04:23 UTC 0,1415 $ (+9,5 % za den, CoinGecko přes CoinGabbar) ≈ 11 % pod markem pre-launch perpu 0,15966 $ (29. 11.). Cena 1. obchodu stále nevím. |

## Titulky o airdropech a unlockech (7 dní, měřeno)

- unlock · BTC · [Attention: Significant Token Unlocks Expected in 38 Altcoins This Week! Here's the List, Day by Day, Hour by Hour - Bitcoin Sistemi](https://news.google.com/rss/articles/CBMiywFBVV95cUxQbVYxWl9HTzJxNFI5LWdmVzNvVDFaTkxZei1tWkF1Yjh3Wm9fTGNKX3NQNG5QN0RSTWtkMGN4Z0xZYkJvRnQ1WWhhRlVuYlhIZWQzNnhEV2Q0Wm1yWkpjRl9HSk9lbFRoRTZDUnN1Nk55QW91V2N0S25PN3QwMmxQZnJwcENrLU9MS3FabmRhSzkxQ19Oa0tCa2hwX05kdHA2X2F5cGJfb29TU202eWJiMVRla3o1ZUlZeHNPaVM2RDVBV3V6S1FUQXJINA?oc=5) (Bitcoin Sistemi)
- airdrop · nový projekt · [Bullieverse TGE 2027: What the Token Launch Means for Players - CoinGabbar](https://news.google.com/rss/articles/CBMilAFBVV95cUxQWjF0d1BwcDhrei1SLVotMmJqX2ZhQnEtdW5vZGdla0dMb2hxWTA4ck1zZ2dEQ1FIS202NlRnbzZMSGRKam1TeTU0ZFg2dVVLV3k5REU2ZVpSZTNSNTNhVTRtbHpyNWFqOFkyZGdzbFlsUlBKTkZ5ZG83TUxpQWp6ZkJBU0Qxc2gtNFFUMUhMN0lEV3ZP?oc=5) (CoinGabbar)
- unlock · nový projekt · [0G Delays Team, Early Investor Token Unlock by One Year to Oct. 22, 2027 - bloomingbit](https://news.google.com/rss/articles/CBMiVEFVX3lxTE95UHJDMTdzTG9SbFRIZ01kYUtqWlphQ1dqOUxmRlQxYm9nT3p4d25aVTBISjJxR3BDX25kN0VmNVJEbDRFTmhOc1JIbVJxTk1WRVpkTg?oc=5) (bloomingbit)
- unlock · nový projekt · [0G Token Unlock Delay: Team Releases Pushed to 2027 - CoinGabbar](https://news.google.com/rss/articles/CBMigwFBVV95cUxNbVpfN08tdzRmY0NPYmk1T1hvZXhfd1NDV0R6empxbW5FblJyMGVGWW1UQXFWdVNqU0N0T1o5ZkdSWk9UUVk4ZXBkci1IbjNWd0I2dFdsS19md18wRXU4MzZsTlZ0NDlhNklpdmVHczY1MmlhX2pyNVJYd0hrTUtjc1loaw?oc=5) (CoinGabbar)
- airdrop · nový projekt · [Selected Airdrop Claim Deadlines in January 2027: Key Dates - CoinGabbar](https://news.google.com/rss/articles/CBMijAFBVV95cUxQNG1YVGtRVmlMRHhlbHg5d0lfOHYtb0lCR1BSLU4xUHhvWGtrblNEREhwbkFreWRsWWFRODE3R1NFZUxuSXF0dF9zTGxDTnVRY1Y2aHk5NklXdXVfaURqRXpsSmtyR01QY2xPUjhsY2RtNnhHMDUyTzJyUnRMTkpYOXBIWjVGVkdDRGFuaA?oc=5) (CoinGabbar)
- unlock · nový projekt · [0G: Delays the start of team and private sale vesting by 12 months - 22 Oct 2027 - TradingView](https://news.google.com/rss/articles/CBMi2AFBVV95cUxQV3dxdmxIX21yMmhCZFZPV0sxcUxobUF6clpUUUIySjkzbVVrMVdrLWxrYkdFbVp4Y3pnYmplYXJPN3A4cHhSV0YweVl1OFNtWUVtNkVPODVGYlhjUHotbVd0ZTFkdXdkellhZ0wzdjNZQldzQUxzTzA5NHJPMkVBYkppRlc2Y21ZN2owc1NVX0ozVV9BSVB0akdEcVlmMHlDaHowYUJ3VjI2THVQV0pua0NXT3BhNWJPa2RXVHluRnhVYTk5UmZTNk1vZnNTMVRMTWRhaHRKV3U?oc=5) (TradingView)
- airdrop · nový projekt · [Flop Labs Provides FLOP Token Support to Nearly 3,000 Miners and Clarifies Airdrop Rewards - Kriptofoni](https://news.google.com/rss/articles/CBMidkFVX3lxTE1pdmY4VzRoZlJMaGRpS0xFR0pURnVOeHBIWDZPUDdKV19EZ0FPS1dObGVnQXVfV1dUUjZsdXNsYUc2WWY4eDBnY1B5dGdwVEMtVm03aXZDdnlJdkxfc3RkME1QeHE2SUpoZmxZTG5yQ29oTnFCQXc?oc=5) (Kriptofoni)
- unlock · ADI · [ADI: Token unlock releases at least 4.44 million tokens - Dec 2027 - TradingView](https://news.google.com/rss/articles/CBMixgFBVV95cUxQaUd1OXI2d1o0OTUyb0V0bTNydjZJQmJDU3RkTXlqNHhZUEtVSkNEanFpRWZhcTRYWi1iX1dhcGhtc1FpS3UxNHRzamVmQWZwR091SERlYnRhd1hsR0stT3dOUVlLaXE5OFN3c2xFeTNHNHBtX2x6M3dRS1B2Zm51ekpldXFRempEREFXS2xsRkNCUWdMaFRSV1otUTJXaTNPaGgzOVdqRy1odVVyS000UGM1eUhKcVNlb0ZjNGF2c2xsYUJhZHc?oc=5) (TradingView)
- unlock · ADI · [ADI: Supply unlock releases at least 4.44 million tokens - Oct 2027 - TradingView](https://news.google.com/rss/articles/CBMixwFBVV95cUxPUmhIVXE2V1lDYnM3VWtzdUhjc0pZVVd5UTJtYzRJMjZraXVDemVPeUFndERYX0J6OUtRdWxYdmMzZ3pYU1J5QzZKREpnMmxreXhFMkJITTFxMjFVQ0xfMnpvZXRaZGRBemY2dUhGVTQyNnptX3J6Y1A4UWxUQmt3T3RTc20zVWV4ei1TYVAyOHVrckk0ZjE5N3RmWUoxbjI5ZDd6Nnp6d0lBN1NQVndhQXB1d0RVb0lSZVI1R3A4R05CeVNGeV93?oc=5) (TradingView)
- unlock · ADI · [ADI: Token unlock releases at least 4.44 million tokens - Aug 2027 - TradingView](https://news.google.com/rss/articles/CBMixgFBVV95cUxOQ3BaMklsTHpjSXdweWFESHR0alotbVdEWldnZE1BVHJyNnNhM0k4TTRaUl8zekJwX1hCYTJGYzkwU09BTDBrSTRCYkd0ZGhXQ3MwempzOUxCdEJWVHY5SS1YTHFQYVdNdnA5T04zOHJieE4xOEJEb0xDd2JOVS0tTmtxV2Y5YkJ4dVVaZEdKRzNzbWVManRSb2E3NjZYQUh6bmczMGdkR1lmR1ZBQnpTeGNRdGZERVo4bllWNGJTYVJfaWFZREE?oc=5) (TradingView)
- unlock · ADI · [ADI: At least 4.44 million tokens unlock - Jul 2027 - TradingView](https://news.google.com/rss/articles/CBMisgFBVV95cUxOYi03enpoVWxKZEh1ZkVPLW9kMWktWmhLVmlWZnpvMXFzVVZJWWtzNUpSX3NYTWoxZ0d1RzRjVHdfLVR0VnBDMmNwUzVuQXhxVTRyRGIyVEpsekszS01iZ1RGcGVPWktFTDE4NGkyWnhZUG9qbFRFRXd6S3g0d09paWJWQXE5cVUtbW96TVdpUjZWMnFCYVJTUEUxN21IeWhPRmVWNWhUX3FZYk9XX0h3bzhR?oc=5) (TradingView)
- unlock · ADI · [ADI: At least 4.44 million tokens unlock - Jun 2027 - TradingView](https://news.google.com/rss/articles/CBMisgFBVV95cUxPNk1vUEQxWFFOWkhVN19ncmdkYzQ2WnVDQ0V2cExOTzhGR1VmMDlzZ0drZFdTaGhCMFV3OXVzTTNyeFlKVDVFbzdzNWp0QnlWNTJlakZLT1BsNU5RTTlJZ3pQcE1rcTRMUkJGMlNWY0hpQWRDdXRKZDBKM1NtbEZFX3U3NDhTd25WY1BiSVNINWlwRklYZDFDYmM5aEdNcXJwOFBrT3dhdmNGdlpoaWxHVGhn?oc=5) (TradingView)

## Supply (150 největších mincí)

Plně v oběhu (≥ 99 % max. supply): OKB, QNT, PEPE, 币安人生, NEXO, VET, ETHFI, APEPE, BEAM, BONK, KOGE, NFT

Nejvíc tokenů teprve přijde (v oběhu < 60 % max. supply): ADI 4 %, BTW 7 %, PI 12 %, STABLE 18 %, PEARL 20 %, SENT 21 %, M 23 %, HYPE 24 %, BP 25 %, LIT 25 %, WLFI 27 %, PIEVERSE 28 %, WBT 30 %, KITE 30 %, ASTER 32 %

## Zdroje

- CoinGecko trhy: ok (228)
- CoinGecko trending: ok (15)
- CoinDesk: chyba: HTTPError
- Cointelegraph: ok (30)
- The Block: ok (19)
- Decrypt: ok (36)
- CryptoSlate: ok (10)
- Blockworks: ok (40)
- Bitcoin Magazine: ok (10)
- Google News: altcoiny: ok (34)
- Google News: airdropy: ok (19)
- Google News: unlocky: ok (14)
- Google News: partnerství: ok (40)
- Google News: listingy: ok (40)
- Reddit r/CryptoCurrency: chyba: HTTPError
- Reddit r/CryptoMarkets: chyba: HTTPError
- Reddit r/altcoin: chyba: HTTPError
- CoinGecko ceny: chyba: HTTPError

Nejde o finanční poradenství.
