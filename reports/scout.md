# 🔭 Lovec talentů – o čem se mluví, unlocky a supply

Aktualizováno 2026-12-20T23:43:26+00:00 · zdroje 13/17 · Agentown: Draft City (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8). Kód `research/scout.py`, AI část agent `talent-scout`.

Je to popis a seznam kandidátů ke sledování, ne vstupní signál. Pravidlo kandidáta „o čem se mluví“ (předem): ≥ 5 zmínek za 24 h z ≥ 3 zdrojů a ≥ 3× víc než průměr 7 dní. Každý kandidát se měří po 7 a 30 dnech proti BTC; měřítkem je náhodná mince z top 100.

## Úspěšnost kandidátů (proti BTC)

| druh | kandidátů | 7 d: změřeno | 7 d: lepší než BTC | 7 d: Ø proti BTC | 30 d: změřeno | 30 d: úspěšnost | 30 d: Ø |
|---|---:|---:|---:|---:|---:|---:|---:|
| 📣 o čem se mluví | 8 | 5 | 20,0 % | -3,90 % | 0 | – % | – |
| 🔥 CoinGecko trending | 41 | 21 | 19,0 % | -24,15 % | 0 | – % | – |
| 🤖 kandidáti AI lovce | 35 | 25 | 60,0 % | +2,40 % | 0 | – % | – |
| 🐒 náhodná kontrola | 18 | 11 | 63,6 % | +0,00 % | 0 | – % | – |

Pod 30 změřenými kandidáty je to malý vzorek – nic z toho neplatí jako ověřené.

## O čem se mluví (24 h)

| mince | zmínek 24 h | obvykle/den | × | zdrojů | témata | 24 h |
|---|---:|---:|---:|---:|---|---:|
| BTC (Bitcoin) | 24 | 42,3 | 0,6 | 18 | etf, partnership, upgrade | -1,7 % |
| HYPE (Hyperliquid) | 2 | 0,7 | 2,8 | 1 | – | +0,2 % |
| KCS (KuCoin) | 2 | 1,0 | 2,0 | 1 | – | -6,1 % |
| XRP (XRP) | 4 | 4,4 | 0,9 | 4 | partnership | -2,3 % |
| EURCV (EUR CoinVertible) | 1 | 0,1 | 2,0 | 1 | – | +0,1 % |
| BGB (Bitget Token) | 1 | 0,6 | 1,8 | 1 | – | -1,8 % |
| ETH (Ethereum) | 4 | 10,7 | 0,4 | 4 | – | -1,8 % |
| ONDO (Ondo) | 1 | 0,7 | 1,4 | 1 | – | -14,4 % |
| ENA (Ethena) | 1 | 0,7 | 1,4 | 1 | – | -6,5 % |
| DOGE (Dogecoin) | 1 | 0,9 | 1,2 | 1 | – | -3,0 % |
| STRK (Starknet) | 1 | 1,0 | 1,0 | 1 | – | +21,2 % |
| CASH (CASH) | 1 | 2,3 | 0,4 | 1 | – | +0,0 % |
| BNB (BNB) | 1 | 2,3 | 0,4 | 1 | – | -0,8 % |
| SOL (Solana) | 1 | 2,4 | 0,4 | 1 | – | -1,8 % |

## Průzkum AI lovce (2026-12-20)

- **upgrade** CC 2026-12-19: Canton 19. 12. aktivoval na MainNetu postkvantové podpisy ML-DSA-65 (mimořádný upgrade, 11 dní po zrychlení plánu) – [Coinranking – Canton Network activates post-quantum ML-DSA signatures on mainnet December 19](https://coinranking.com/news/canton-network-activates-post-quantum-ml-dsa-signatures-mainnet-december-19)
- **upgrade** TAO 2026-12-18: Bittensor převedl klíče validátorů a governance na postkvantové podpisy ML-DSA (NIST), nouzové vypnutí starých podpisů do 5 minut – [Cointelegraph – Bittensor upgrades to quantum-resistant signatures with emergency kill switch](https://cointelegraph.com/news/bittensor-upgrades-to-quantum-resistant-signatures-with-emergency-kill-switch)
- **risk** WLFI : Justin Sun 18. 12.: „Držet USD1 prostě není bezpečné“ – vyzval k přesunu do jiných stablecoinů; oběh USD1 za 2 měsíce −51 % (> 2 mld. $) – [crypto.news – Justin Sun warns against holding USD1 as stablecoin supply falls 51%](https://crypto.news/justin-sun-warns-against-holding-usd1-as-stablecoin-supply-falls-51/)
- **buzz** ARB : Standard Chartered (Kendrick) potvrdil býčí výhled na Arbitrum i po výprodeji; cíl 10 $ do konce 2030 při ceně ≈ 0,10 $ – [The Block – Standard Chartered sticks with bullish Arbitrum outlook despite crypto selloff](https://theblock.co/news/markets/2026-12-18-standard-chartered-sticks-with-bullish-arbitrum-outlook-despite-crypto-selloff-456108)
- **upgrade** ETH : Vývojáři Etherea vyřadili 20 návrhů pro upgrade Hegota a dají přednost postkvantové bezpečnosti (18. 12.) – [The Block – Ethereum developers dump 20 Hegota proposals, prioritize post-quantum security](https://www.theblock.co/news/ecosystems/2026-12-18-ethereum-developers-dump-20-hegota-proposals-prioritize-post-quantum-security-456159)
- **buzz** AAVE : SEC (Corporation Finance) 16. 12.: permissionless lending pooly bez privilegovaných kontraktů nejsou nabídkou cenných papírů – [The Block – SEC clarifies certain lending pools fall outside securities registration requirements](https://theblock.co/news/regulation/2026-12-16-sec-clarifies-certain-lending-pools-fall-outside-securities-registration-requirements-455866)
- **upgrade** LDO 2026-12-21: Lido DAO hlasuje do 21. 12. o misi, cílech 2027 (GOOSE-4), grantovém rozpočtu 30 M$ a mandátu na správu až 21 M$ treasury – [Crypto Briefing – Lido DAO opens voting on mission, 2027 goals and funding until December 21](https://cryptobriefing.com/lido-dao-voting-mission-2027-goals/)
- **risk** 0G 2026-12-24: Upbit rozhodne 21.–24. 12. o 0G: zrušení varování, prodloužení, nebo delisting – [edgeX – Upbit suspends 0G deposits ahead of December delisting review](https://pro.edgex.exchange/en-US/news/article/upbit-suspends-0g-deposits)
- **risk** BNB 2027-01-31: Binance do konce ledna upgraduje vybraná spojení a správu klíčů; studené peněženky (BTC a top mince) přejdou na jednorázové adresy do konce Q1 2027 – [The Block – Binance lays out post-quantum plan with infrastructure upgrades, wallet migration and $10M funding](https://theblock.co/news/business/2026-12-17-binance-post-quantum-plan-infrastructure-upgrades-wallet-migration-10m-funding-456008)
- **buzz** PONS : PONS v CoinGecko trending (#6, +7,4 %) po spotovém listingu na Robinhood Crypto (9.–10. 12.) – [The Cryptonomist – Robinhood lists PONS token (11. 12. 2026)](https://en.cryptonomist.ch/2026/12/11/robinhood-pons-token/)
- **unlock** PIEVERSE 2027-01-14: Velký měsíční unlock 36,19 mil. PIEVERSE (≈ 146 M$, 8,96 % uvolněné supply, ≈ 13 % oběžné) pro nadaci, investory, tým a komunitu – [Tokenomist – Pieverse unlock events](https://tokenomist.ai/pieverse/unlock-events)
- **unlock** STRK 2027-01-15: Měsíční unlock 127 mil. STRK (1,27 % celkové supply; prosincová tranše = 3,15 % oběžné, ≈ 4,9 M$) – [CoinGabbar – Upcoming crypto token unlocks 2027](https://www.coingabbar.com/en/upcoming-crypto-token-unlocks-2027-verified-dates-and-gaps)
- **upgrade** SOL : SIMD-0550: rychlejší disinflace SOL (pokles inflace 15 % → 30 % ročně) čeká na aktivaci na mainnetu – [Solana.com – Faster SOL Disinflation (SIMD-0550)](https://solana.com/upgrades/faster-sol-disinflation)
- **partnership** ENA : Tether plánuje strategickou investici do Ethena Labs (8. 12.), opce na až 3 % supply ENA na 1 rok; ENA dnes CoinGecko trending #5 (+7,6 %) – [BYDFi – Tether Ethena investment plan (Dec 2026)](https://www.bydfi.com/market-intelligence/article/ethena-tether-investment-plans-institutional-lending-update-december-2026-1-2442)
- **buzz** EGLD : EGLD +30 % po zrušení varování Upbitu (trading caution od 21. 9. kvůli bezpečnostnímu incidentu, kontrola 14.–18. 12.) – [KuCoin – Crypto Market Report Dec 18 2026](https://www.kucoin.com/news/articles/crypto-daily-market-report-december-18-2026)
- **upgrade** EIGEN : Eigen navrhuje konec emisí přes Programmatic Incentives: 20 % poplatků z odměn AVS na zpětné odkupy; EIGEN +13 % – [KuCoin – Crypto Market Report Dec 18 2026](https://www.kucoin.com/news/articles/crypto-daily-market-report-december-18-2026)
- **risk** DRIFT 2026-12-31: Velocity (nástupce Driftu) končí: od 16. 12. jen zavírání pozic, aplikace se vypne 31. 12., zbylé pozice zavře 1.–7. 1. 2027 za vlastní ceny – [Unchained – Drift's relaunched exchange Velocity is shutting down on Dec 31](https://unchainedcrypto.com/drifts-relaunched-exchange-velocity-is-shutting-down-on-dec-31/)
- **risk** ETH : Justin Drake 16. 12.: vážný útok na křivku BN254 je „pravděpodobný“, výběry z Tornado Cash „v příštích dnech“; EF varovala už 6. 12. – [Cointelegraph – Today in crypto (17. 12.)](https://cointelegraph.com/news/what-happened-in-crypto-today)
- **risk** BTC 2026-12-21: BoJ 18. 12. zvýšila sazbu ≈ 1,25 → 1,5 % (7:2, platí od 21. 12.); ECB 17. 12. +25 bb na 2,75 %, BoE drží 4 % (5:4) – [Cryptoticker – Crypto market December 18, 2026](https://cryptoticker.io/en/crypto-market-december-18-2026/)
- **risk** EU – 22. sankční balíček : EU přijala 22. balíček sankcí proti Rusku: zákaz transakcí s krypto platformami v Kyrgyzstánu, cíl síť A7 a stablecoin A7A5 – [Cointelegraph – Today in crypto (17. 12.)](https://cointelegraph.com/news/what-happened-in-crypto-today)

## 🎟️ Pre-market a pre-IPO × skutečnost

Prémie jen při ověřené stejné jednotce kontraktu, jinak „nesrovnatelné“.

| aktivum | burza | kotace | reference | prémie | stav | po listingu |
|---|---|---|---|---:|---|---|
| Anduril (ipo) | Polymarket Perps (pre-IPO perp) | 131.59 mld. USD plně zředěné valuace (1 $ = 1 mld. $), ne cena akcie | 61.0 mld. USD valuace (Series H, 5 mld. $) (last_round) | +116 % | před listingem | – |
| Predict.fun (PREDICT) (token) | Aspecta Pre-Market (V3) | 1.1 USD za token (≈ FDV 1,1 mld. $ při 1 mld. supply) | 0.692 USD za token (listing_price) | +59 % | listováno | Kotace 1,10 $ = konec listopadu (rg.org); pre-market start říjen při FDV 800 M$, vrchol ≈ 1,90 $ 28. 10. Debut 0,692 $ (−37 % pod pre-marketem), ≈ 15 h po startu 0,894 $ (scout.py/CoinGecko). Poslední kotaci pre-marketu těsně před TGE jsem neviděl. ≈ 1 den po debutu 0,82 $ (−25 % pod pre-marketem 1,10 $, +18 % nad debutem), 7 dní −19,6 %, oběh 160 mil. (16 %), MC ≈ 131 M$ (DropsTab, jeden zdroj). 13. 12. 12:14 UTC 0,858 $ (+9,1 % za 24 h), ATH 0,946 $, ATL 0,550 $, MC ≈ 137 M$ – stále ≈ 22 % pod pre-marketem 1,10 $, +24 % nad debutem (CoinGecko). |
| Anthropic (ANT) (ipo) | MEXC ANTUSDT Pre-IPO Futures | 100.6 USD za akcii (po rebase 17. 11.) | 83.0 USD za akcii (ipo_price) | +21 % | listováno | Kotace 100,60 $ v 02:50 UTC 19. 11. (před prvním obchodem). Perp zavřel 1. den na 98,33 $ (+18 % nad IPO), ≈ 1 % od uzávěru akcie 97,17 $. Po 7 dnech cenu kontraktu nemám; akcie 24. 11. pod 83 $, 27. 11. uzávěr 91,88 $. |
| Anthropic (ANT) (ipo) | Bybit ANTHROPICUSDT → ANTUSDT Pre-IPO perpetual | 1340.0 USD za 1/1 000 000 000 odhadované tržní kapitalizace (≈ implikovaná valuace v mld. $) | 83.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Nesrovnatelné – jiná jednotka (1 340 = ≈ 1,34 bil. $ valuace, ne cena akcie). Kotaci Bybitu po rebase a po listingu jsem nenašel. |
| Anthropic (ANT) (ipo) | Hyperliquid – trade.xyz xyz:ANT (HIP-3) | 110.48 USD za akcii třídy A | 83.0 USD za akcii (ipo_price) | +33 % | listováno | Kotace 110,48 $ v ≈ 16:44 UTC 19. 11., o 0,91 % pod otevírací cenou akcie 111,50 $. 11. 11. mark 103,93 $ (+33 % nad horní hranici rozpětí 78 $). Cenu kontraktu po 1 a 7 dnech nemám; akcie zavřela 1. den 97,17 $, 27. 11. 91,88 $. Akcie 14. 12. intradenně rekord 131,18 $, uzávěr 123,21 $ (+48 % nad IPO); 15. 12. konec lock-upu až 303 mil. akcií (≈ 2,2 %), další 5. 1. (303 mil.) a 19. 1. 2027 (353 mil.) – riziko i pro equity perpy. Robinhood stock token ANT na Uniswapu 15. 12. ≈ 129–130 $ (mcap jen ≈ 3,5 M$). |
| SpaceX (SPCX) (ipo) | Hyperliquid SPCX pre-IPO perps | None USD za akcii (podle titulků, specifikaci kontraktu jsem neověřil) | 135.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Perps večer před IPO 162–180 $ za akcii (≈ +20 až +33 % nad IPO 135 $, Yahoo Finance/Barchart); akcie 1. den +19 % (Morningstar). Závěr 4. 12.: 132,01 $ – pod IPO i pod kotací perpů. Poslední 180denní lock-up skončil po závěru 8. 12.: až 797,6 mil. akcií (≈ 105 mld. $) volných od 9. 12. Po konci lock-upu: xyz:SPCX (trade.xyz, převedený na listovanou akcii) mark 144,05 $ k 14. 12. (Castle Labs) – ≈ +6,7 % nad IPO, pod kotací pre-IPO perpů. |
| OpenAI (ipo) | Hyperliquid – Entropy io:OAI (HIP-3) | 1355.5 mld. USD plně zředěné valuace (1 175 = 1,175 bil. $), ne cena akcie | 1250.0 mld. USD valuace (last_round) | +8 % | před listingem | – |
| Unitree Robotics (688836) (ipo) | Hyperliquid – trade.xyz xyz:UNITREE (HIP-3) | 93.0 USD za akcii (odvozeno: 92–94 $ ≈ 38 mld. $ valuace, Allium) | 22.37 USD za akcii (150,80 CNY) (ipo_price) | +316 % | listováno | Akcie otevřela na 1 100 CNY (163,12 $, +629 % nad IPO) – o ≈ 75 % výš než pre-market; kontrakt pak ≈ 121 $ (krátce > 140 $). Pre-market tedy výrazně PODCENIL debut. Cenu po 7 dnech nemám. |
| Moonshot AI (ipo) | Aster MOONSHOTUSD1 | 52.66 neověřeno (snad mld. USD valuace) | 50.0 mld. USD valuace (last_round) | nesrovnatelné | před listingem | – |
| OpenAI (ipo) | tokenizované pre-IPO (Bitget PREOPAI/USDT, Gate OPENAI/USDT) a perpy (Gate, Binance, Bitget, Hyperliquid) | 863.22 USD za tokenizovaný podíl (spot); perpy ≈ 1 274–1 343 $ | 1250 mld. $ valuace (jednání o kole ≈ 30 mld. $, 22. 10. 2026, neuzavřeno) (last_round) | nesrovnatelné | před listingem | – |
| Extended (XTEN) (token) | Hyperliquid pre-launch perp | 0.15966 USD za token (mark 29. 11. 05:20 UTC) | None USD za token (listing_price) | nesrovnatelné | listováno | Cenu prvního obchodu jsem nenašel. 1. 12. 04:23 UTC 0,1415 $ (rozpětí 24 h 0,1086–0,151 $) – ≈ 11 % pod markem pre-launch perpu (můj výpočet, jednotka shodná jen předpokladem). Před TGE perp: vrchol 0,2998 $ 27. 10., minimum 0,1585 $ 15. 11. (CoinGabbar). 1. 12. 04:23 UTC 0,1415 $ (+9,5 % za den, CoinGecko přes CoinGabbar) ≈ 11 % pod markem pre-launch perpu 0,15966 $ (29. 11.). Cena 1. obchodu stále nevím. |

## Titulky o airdropech a unlockech (7 dní, měřeno)

- unlock · nový projekt · [Attention: Token Unlocks in 12 Altcoins This Week! Here’s the List, Day by Day, Hour by Hour - Cryptonews.net](https://news.google.com/rss/articles/CBMiWkFVX3lxTE9UTXByaUZSRmJZY3NEeHlfNnBlaE9UME5IZXg2N09VbnBsaWxnOEpBVkFidzBLVzBDYXBUN2JaUVR6dko5YmI1bzlqZldNNWdWOVNHMHYxZmRhdw?oc=5) (Cryptonews.net)
- unlock · nový projekt · [Upcoming Token Unlocks: Why Market Cap Matters - CryptoRank](https://news.google.com/rss/articles/CBMif0FVX3lxTE5zSktfSkV6NkNvdjlxZG5oRFctY2ZFZXd5b2FHdnczQzl0ZTdaczF3TFNQTTB4M3hoLWpiYjh4bDNTY0FfTlYwYmE1aExhbkpCT1R1dW04d1VsUlpld0RzcGRGaF9jVVhRZWs4X2xBUENnYU1KRUQ2WFY0d1RFMXc?oc=5) (CryptoRank)
- unlock · nový projekt · [LiquidV Removes Vesting Contract Revocation Rights and Plans to Adjust Token Unlock Schedule - TradingView](https://news.google.com/rss/articles/CBMi6wFBVV95cUxPRlE0OVZkSGhWMWQ4Ukg5MHgtanI0TTEwZnlZZTdLWTVWblhleHNIX3ZkcloxRWNwWVMzRzFJcjREenp6aEM1QjdSR0htN2w2emQwZWh2dFRmYXdIV0oycXlhZ2RRSjlHVjRxVUJySTVWWVNsb1BWZ3dmNzNhTkpTcUJDRlNxbktwYmJLNmU4UEJXVFhzcl9mSWFzRU82aWpFbVVZZzB4OGRidmwzNjVHd2RtMU13Y2RBYzBURTNFbXFnUjZZVWpnMlBPN1dISEFHUVlBei15T3FLV1VIVjZORXFRRVV1bmdVRnNJ?oc=5) (TradingView)
- unlock · nový projekt · [RE: At least 16.71 million tokens unlock - 18 Dec 2027 - TradingView](https://news.google.com/rss/articles/CBMitgFBVV95cUxNZWRvSE1GMG1tREZya01Dd3lycm9uMEhpVUlMeERFN09JWjNMWFJzay1PNHl4MHl3a2dSa25nRVVGX19JRi1RQ25RMUlvcEl3eWJMd05ZdmRWWHZlRnp5M2VTTkFYTEplWXNtaXhzTFpKNk9Bb3pGQzh5RDRhdTlzOFRreExzaU5MTW9ZQjRaeWtTcjVTbE1oaXREelBVX2FGTEtPdm5WeldqQ0s4SW9KS19UcGxwUQ?oc=5) (TradingView)
- airdrop · nový projekt · [Pepeto Presale: What Happens If the Sale Ends Without a TGE? - CoinGabbar](https://news.google.com/rss/articles/CBMiiwFBVV95cUxNbXhKSW1mYVBGZG9QOG13WXFSeVFXY0xpOEZtYm1GdkVIbU81bUpwbGUzOEluNjhQdGhhWGFyd2sxT1RYNnVrcEEta05EcW5HMFNlQXNEOXUta3NTSDNFTEpRM2hBbG5HVUpFa20yVEduZEZ0bUhaRGpwYndRZjlDRThfQ250T28xLV9r?oc=5) (CoinGabbar)
- unlock · MON · [Monad’s MON Jumps 34% in a Week Ahead of Token Unlock - The Defiant](https://news.google.com/rss/articles/CBMijwFBVV95cUxPczlmeUJQaFlJS1lCeGNEci1idWdYMFJ2TUhvS0hXMW9qalFTaGt1cXBpbExycnFLWWNVMUFVODlsY3JEcnZ6cElpc2ZTVDRjNmpWTS1kZ2dYZ3NpUVd6eDZXamtFdDJ6b254bHZucXYtUU1FRk5CNjN0VVU2Y09FN25WcHBZeVZwQUNtYlpsVQ?oc=5) (The Defiant)
- unlock · nový projekt · [TRUMP Team Moves Some Unlocked Tokens to Regulated Custody for Derivatives Listing Review - TradingView](https://news.google.com/rss/articles/CBMi5wFBVV95cUxOQ2drTUpETTdGWkxEcjl1endkNjZaYlZBZGZrLUFWU0FaeEQtOUpTZHFrN2QxSWtZX2Mtdzc5Y2h1azM5ZFlxVUdhTkkwS1RuTmEwS05jdnhHekxUdnpvRGhrMkdFSW5lNHJTQ3VZbVFzSllwZ1VOREdNTUtLQlVSNTc5dkJwckY5elprVDJ4Wm1INGZ0X09qczA3ekNseEJyN1RQalY4LVdZbnVwZlltZ1JzcE5MaTBuNGVWZkppX0huSTdseVJob1dDSlhDZjVZRXN3VjJQbW5pVWRvd2djbFlhYTBwdm8?oc=5) (TradingView)
- airdrop · nový projekt · [GTA 6 Crypto Scams: Fake Tokens, Pre-Order Pages and Airdrops - WEEX](https://news.google.com/rss/articles/CBMivAFBVV95cUxNeFpWSDI3c3hsUExOQU5BMHRUcDhkUl9SeDl0blFfTUp0SThZQ3lacEtpc29DWmxGVTdWWVMwcElYR2RDR1h0YnAxQ0xxQ0V1aklKTm1tS1pwRHM5V2xpcDZiXzJwT2pSZWhZb045UmhZY29tR3VkbXotZkhaQm5BOHo3YzNDcV80N0FwckFoNk5tSk1qVVVPcTgyNTZtbk9aN0Nqb1cwNHVvRWVZQ3NZV0NRV3N0UmZ3NnNvNA?oc=5) (WEEX)
- airdrop · nový projekt · [3 Crypto Exchange Airdrop Programs Compared by What You Have to Do to Qualify - HackerNoon](https://news.google.com/rss/articles/CBMiogFBVV95cUxNLThVbDZreWVVY2JvakpCc2YwZENpY0dvR0Y2dkdPanpoODJLdzNTaWFrUmRUZGtsaEhmb2N5VnkwLWxsN3JvU0VsS2pIT2s2NTFvUjFQeDZoU0Q3UHVMV0s3MElfQjRzRmNmYmlWRmN5SDc0WEFFRnVtMjNUN2lrTVVvTEF4bnJxV2N3QlUtcGo1d1R0R1NlRzVZM2RPZVlFSlE?oc=5) (HackerNoon)
- airdrop · nový projekt · [AF TGE Postponed After Market Maker Said No: Are Your Points Safe? - CoinGabbar](https://news.google.com/rss/articles/CBMikgFBVV95cUxQd1FTVk9odUNlTW1XQlMwRzU5UHJZRWhYR3l5M0F5Rmp6a0dkVFE4MFRPbm1KMHhjMktidG9CLXRiRk9rTzZRQVQyYVlIZHFJY3FRNkhoZVYzdmpaQVlpWXJOTWVQT2tJeFZjcGNReGxPMTJWdzRrcUNON0lPRzdDYmVGUDhkeDJqaGtaLWxxd1VDdw?oc=5) (CoinGabbar)
- airdrop · nový projekt · [Crypto Airdrops: Things To Keep In Mind Before Claiming Free Tokens - Outlook India](https://news.google.com/rss/articles/CBMiugFBVV95cUxQbjJVTjZ2bHdfTHdhT0hPY0JBS3BEcUR0dUtLb25GdHpDMFJpYlFTU25MSk5td0NuZ3lXZTRFQ21wejlrRUkzclJJVUFQdUlCZjkwLW5aNklqUDE4akJiTmdTeThVUkVwU2RtMUZHNWVWOEdfRXp4STBiQXUtZjRHY3h1ckFKVEhLREhnaWxNdG9XSGh3S1JCWnJtbUFpRE0zdURsVmppcDlLbFJLY3VvNGlDNEJuZkpRdnfSAboBQVVfeXFMUG4yVU42dmx3X0x3YU9IT2NCQUtwRHFEdHVLS29uRnR6QzBSaWJRU1NuTEpObXdDbmd5V2U0RUNtcHo5a0VJM3JSSVVBUHVJQmY5MC1uWjZJalAxOGpCYk5nU3k4VVJFcFNkbTFGRzVlVjhHX0V6eEkwYkF1LWY0R2N4dXJBSlRIS0RIZ2lsTXRvV0hod0tSQlpybW1BaURNM3VEbFZqaXA5S2xSS2N1bzRpQzRCbmZKUXZ3?oc=5) (Outlook India)
- unlock · SOSO · [SoSoValue (SOSO) to Unlock Tokens Worth About $6.81 Million in One Week - TradingView](https://news.google.com/rss/articles/CBMiywFBVV95cUxQS3pZY3BhUDM4VDl6MVlPUVRrcXU0NVl6RjNlWWhxYjJRdXlvT3JIQ1NsYWJjLXAxNS0wN2FKM1d3Y0ZxRFNKTkJLUF9lelQtQW95SjRDV1RXWDhvSVVXSHNXdmtyV3BiM1hsd3FaWnM3M0hGc3RqeXNNbFRhZFVENkpwLWJmZlB5aXVJVFVrYTdiVWx1M3F3c01xT04zckJOa0VkdGliYzM0bmt0R3N5V19PSnN1b3Y4YVFkYWFUMjllNnpwTm1GeVJYcw?oc=5) (TradingView)

## Supply (150 největších mincí)

Plně v oběhu (≥ 99 % max. supply): QNT, OKB, PEPE, SKY, NEXO, 币安人生, VET, ETHFI, APEPE, BEAM, BONK, KOGE, NFT

Nejvíc tokenů teprve přijde (v oběhu < 60 % max. supply): ADI 4 %, BTW 7 %, PI 11 %, STABLE 18 %, PEARL 20 %, SENT 21 %, M 23 %, HYPE 24 %, LIT 25 %, UB 25 %, BP 25 %, WLFI 27 %, PIEVERSE 27 %, WBT 30 %, ASTER 32 %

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
- Google News: airdropy: ok (24)
- Google News: unlocky: ok (8)
- Google News: partnerství: ok (40)
- Google News: listingy: ok (40)
- Reddit r/CryptoCurrency: chyba: HTTPError
- Reddit r/CryptoMarkets: chyba: HTTPError
- Reddit r/altcoin: chyba: HTTPError

Nejde o finanční poradenství.
