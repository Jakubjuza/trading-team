# 🔭 Lovec talentů – o čem se mluví, unlocky a supply

Aktualizováno 2026-12-17T15:13:36+00:00 · zdroje 13/17 · Agentown: Draft City (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8). Kód `research/scout.py`, AI část agent `talent-scout`.

Je to popis a seznam kandidátů ke sledování, ne vstupní signál. Pravidlo kandidáta „o čem se mluví“ (předem): ≥ 5 zmínek za 24 h z ≥ 3 zdrojů a ≥ 3× víc než průměr 7 dní. Každý kandidát se měří po 7 a 30 dnech proti BTC; měřítkem je náhodná mince z top 100.

## Úspěšnost kandidátů (proti BTC)

| druh | kandidátů | 7 d: změřeno | 7 d: lepší než BTC | 7 d: Ø proti BTC | 30 d: změřeno | 30 d: úspěšnost | 30 d: Ø |
|---|---:|---:|---:|---:|---:|---:|---:|
| 📣 o čem se mluví | 7 | 5 | 20,0 % | -3,90 % | 0 | – % | – |
| 🔥 CoinGecko trending | 31 | 15 | 13,3 % | -28,91 % | 0 | – % | – |
| 🤖 kandidáti AI lovce | 31 | 19 | 57,9 % | +3,78 % | 0 | – % | – |
| 🐒 náhodná kontrola | 15 | 8 | 62,5 % | -0,04 % | 0 | – % | – |

Pod 30 změřenými kandidáty je to malý vzorek – nic z toho neplatí jako ověřené.

## O čem se mluví (24 h)

| mince | zmínek 24 h | obvykle/den | × | zdrojů | témata | 24 h |
|---|---:|---:|---:|---:|---|---:|
| 📣 ZEC (Zcash) | 5 | 1,4 | 3,5 | 5 | upgrade | +11,5 % |
| BTC (Bitcoin) | 43 | 41,0 | 1,1 | 15 | etf, upgrade, listing | +5,6 % |
| CRV (Curve DAO) | 3 | 0,4 | 6,0 | 3 | – | +8,5 % |
| ETH (Ethereum) | 7 | 6,7 | 1,0 | 7 | partnership, hack | +10,8 % |
| SOSO (SoSoValue) | 1 | 0,0 | 2,0 | 1 | unlock | -1,1 % |
| ZRO (LayerZero) | 1 | 0,4 | 2,0 | 1 | – | +7,3 % |
| AAVE (Aave) | 1 | 0,4 | 2,0 | 1 | listing | +10,7 % |
| XLM (Stellar) | 1 | 0,3 | 2,0 | 1 | – | +6,6 % |
| OP (Optimism) | 1 | 0,1 | 2,0 | 1 | – | +6,1 % |
| WBT (WhiteBIT Coin) | 1 | 0,1 | 2,0 | 1 | – | +6,7 % |
| TAO (Bittensor) | 1 | 0,1 | 2,0 | 1 | – | +8,3 % |
| WIF (dogwifhat) | 1 | 0,0 | 2,0 | 1 | – | +10,3 % |
| EURCV (EUR CoinVertible) | 1 | 0,0 | 2,0 | 1 | – | -0,1 % |
| WLFI (World Liberty Financial) | 1 | 0,6 | 1,8 | 1 | – | +5,4 % |
| ARB (Arbitrum) | 1 | 0,6 | 1,8 | 1 | – | +8,4 % |

## Průzkum AI lovce (2026-12-17)

- **listing** NOT 2026-12-17: Upbit zalistoval NOT (KRW a USDT trh) 17. 12. ve 13:00 KST; NOT +70–120 % za 24 h, pak −25 % od maxima – [Cryptonews.net – Upbit announces: NOT, AEON and COOKIE to be listed on the spot market](https://cryptonews.net/news/market/33912622/)
- **listing** GEN 2026-12-17: Bithumb otevřel GEN/KRW 17. 12. v 06:00 UTC; GEN +53 % za 24 h, v oběhu jen ≈ 16 % celkové supply – [CoinGabbar – GenLayer price prediction after Bithumb listing](https://www.coingabbar.com/en/genlayer-price-prediction)
- **risk** INIT : Initia 16. 12.: útočník přes chybu MoveVM vyvedl ≈ 3,47 M$ USDC (převedeno na DAI), L1 stojí od 12:56 UTC; Upbit a Bithumb pozastavily výběry INIT – [The Crypto Times – Initia hacker swapped 3.47M USDC to DAI minutes before L1 halt](https://www.cryptotimes.io/2026/12/17/initia-hacker-swapped-3-47m-usdc-to-dai-minutes-before-l1-halt/)
- **airdrop** Jumper (JUMP) 2026-12-18: Jumper: volba Red/Blue Pill u airdropu 50 mil. JUMP (5 % supply, 7 748 adres) končí 18. 12. ve 13:00 UTC; TGE bez data – [CryptoTicker – Crypto airdrops week 51: Jumper choice ends Friday, StandX closes at year-end](https://cryptoticker.io/en/crypto-airdrops-week-51-2026-jumper-standx-deadlines/)
- **risk** StandX – zrušený token, konec platformy 2027-01-15: StandX zrušil token a místo airdropu rozdává stablecoin DUSD (claim do 31. 12. 08:00 UTC); otevřené pozice zavře 15. 1., výběry a redempce DUSD končí 31. 1. 2027 – [CryptoTicker – Crypto airdrops week 51](https://cryptoticker.io/en/crypto-airdrops-week-51-2026-jumper-standx-deadlines/)
- **upgrade** ETH 2027-01-26: Glamsterdam na mainnetu předběžně 26. 1. 2027 (ePBS EIP-7732, block-level access lists, přecenění gasu, limit bloku až 200 mil.) – [Coinranking – Ethereum targets January 26 Glamsterdam mainnet](https://coinranking.com/news/ethereum-targets-january-26-glamsterdam-mainnet-hoodi-test-december)
- **upgrade** CRO 2026-12-17: Hlasování o spálení 50 mld. CRO ze 70mld. Strategic Reserve končí 17. 12. v 18:25 UTC; zároveň dnes měsíční unlock 1,17 mld. CRO (2,25 % oběhu, ≈ 39 M$) – [Coinranking – Cronos votes to burn 50 billion CRO reserve over 40 months](https://coinranking.com/news/cronos-votes-burn-50-billion-cro-reserve-over-40)
- **upgrade** TAO 2026-12-17: Bittensor 17. 12. přepne klíče pro tvorbu a finalitu bloků na postkvantovou kryptografii; nody musí mít v501 do 22:00 UTC – [Coinranking – Bittensor switches block finality keys to post-quantum on December 17](https://coinranking.com/news/bittensor-switches-block-finality-keys-post-quantum-december-17)
- **upgrade** SPK 2026-12-17: Exekutivní hlasování Sky 17. 12. o spálení 203,8 mil. SPK (≈ 2,04 % celkové supply 10 mld.); provedení nejdřív 21. 12. – [BitcoinWorld – Spark SPK rewards and burn](https://bitcoinworld.co.in/spark-spk-rewards-burn/)
- **buzz** S : Sonic 15. 12. spálil 91,7 mil. S (≈ 1,95 % supply) z nevyužitého airdropu; S intradenně +10 % – [KuCoin – Crypto daily market report 16. 12. 2026](https://www.kucoin.com/news/articles/crypto-daily-market-report-december-16-2026)
- **buzz** FRAX : FRAX +77,8 % za 24 h – největší růst v top 200 (CoinCodex 16. 12.); příčinu jsem nenašel – [CoinCodex – Daily market update 16. 12. 2026](https://coincodex.com/article/97018/daily-market-update-for-december-16-2026/)
- **new_project** Teneo Protocol (TENEO) 2026-12-18: Veřejný prodej TENEO na Kraken Launch 15.–18. 12. (14:00 UTC) za 0,004 $ (FDV 40 M$); TGE a obchodování až Q1 2027 – [Kraken Support – Teneo Protocol (TENEO) token sale on Kraken Launch](https://support.kraken.com/articles/teneo-protocol-teneo-token-sale)
- **upgrade** ZEC 2026-12-17: NU8 na mainnetu 17. 12. kolem 03:22 UTC (blok 3 685 000): postkvantové transparentní adresy Bonsai – [Crypto Briefing – Zcash plans December 17 NU8 mainnet upgrade](https://cryptobriefing.com/zcash-nu8-mainnet-upgrade-december-17/)
- **unlock** BR 2026-12-20: Velký unlock 70,83 mil. BR (7,1 % celkové supply, ≈ 11 M$, ≈ 13,5 % tržní kapitalizace) pro insidery a soukromé investory – [Tokenomics.com – Bedrock unlocks](https://app.tokenomics.com/tokenomics/bedrock/unlocks)
- **unlock** ONDO 2027-01-18: Velký unlock 1,94 mld. ONDO (36,4 % uvolněné supply, ≈ 388 M$) – vývoj protokolu, růst ekosystému, soukromé prodeje – [Tokenomist – Ondo Finance](https://tokenomist.ai/ondo-finance)
- **risk** ETH : Hacker z říjnového útoku na Binance prodal za 24 h 26 487 ETH (≈ 38 M$); drží dál ≈ 158 872 ETH (≈ 219 M$) – [Coinfomania – Binance hacker offloads 26,487 ETH](https://coinfomania.com/massive-eth-dump-binance-hacker-offloads-26487-eth/)
- **risk** BTW : ZachXBT 12. 12. obvinil spoluzakladatele Shane Qiu z kontroly ≈ 99 % supply BTW a pump-and-dumpu; Gate spustil šetření a varování na spotu i perpech – [BeInCrypto – ZachXBT calls this altcoin a pump and dump. It rose 20 % anyway](https://beincrypto.com/btw-token-rises-zachxbt-pump-and-dump/)
- **risk** Coinbase stahuje 10 tokenů 2027-01-04: Coinbase končí obchodování AXIS, AST, NOICE, SHDW, HONEY 4. 1. a GFI, AERGO, VOXEL, 00, INV 7. 1. 2027 (≈ 14:00 ET) – [BitcoinWorld – Coinbase to delist ten tokens in first week of 2027](https://bitcoinworld.co.in/coinbase-2027-delisting-ten-tokens/)
- **risk** KCS : Evropská komise navrhla v 22. sankčním balíčku proti Rusku zákaz transakcí s KuCoin (Reuters, 8. 12.) – [Cointelegraph – EU proposes KuCoin transaction ban in Russia sanctions package](https://cointelegraph.com/news/eu-proposes-kucoin-transaction-ban-russia-sanctions-package)
- **risk** BTC : Od 2.–3. 12. se přesunulo ≈ 19 800 BTC z 396 odměn těžby z let 2009–2010 (Galaxy); nic zatím na identifikované burzy – [Crypto Briefing – Galaxy tracks 19,800 early-mined Bitcoin moved to new addresses](https://cryptobriefing.com/galaxy-tracks-19800-early-mined-bitcoin/)

## 🎟️ Pre-market a pre-IPO × skutečnost

Prémie jen při ověřené stejné jednotce kontraktu, jinak „nesrovnatelné“.

| aktivum | burza | kotace | reference | prémie | stav | po listingu |
|---|---|---|---|---:|---|---|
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

- airdrop · nový projekt · [3 Crypto Exchange Airdrop Programs Compared by What You Have to Do to Qualify - HackerNoon](https://news.google.com/rss/articles/CBMiogFBVV95cUxNLThVbDZreWVVY2JvakpCc2YwZENpY0dvR0Y2dkdPanpoODJLdzNTaWFrUmRUZGtsaEhmb2N5VnkwLWxsN3JvU0VsS2pIT2s2NTFvUjFQeDZoU0Q3UHVMV0s3MElfQjRzRmNmYmlWRmN5SDc0WEFFRnVtMjNUN2lrTVVvTEF4bnJxV2N3QlUtcGo1d1R0R1NlRzVZM2RPZVlFSlE?oc=5) (HackerNoon)
- airdrop · nový projekt · [AF TGE Postponed After Market Maker Said No: Are Your Points Safe? - CoinGabbar](https://news.google.com/rss/articles/CBMikgFBVV95cUxQd1FTVk9odUNlTW1XQlMwRzU5UHJZRWhYR3l5M0F5Rmp6a0dkVFE4MFRPbm1KMHhjMktidG9CLXRiRk9rTzZRQVQyYVlIZHFJY3FRNkhoZVYzdmpaQVlpWXJOTWVQT2tJeFZjcGNReGxPMTJWdzRrcUNON0lPRzdDYmVGUDhkeDJqaGtaLWxxd1VDdw?oc=5) (CoinGabbar)
- airdrop · nový projekt · [Crypto Airdrops: Things To Keep In Mind Before Claiming Free Tokens - Outlook India](https://news.google.com/rss/articles/CBMiugFBVV95cUxQbjJVTjZ2bHdfTHdhT0hPY0JBS3BEcUR0dUtLb25GdHpDMFJpYlFTU25MSk5td0NuZ3lXZTRFQ21wejlrRUkzclJJVUFQdUlCZjkwLW5aNklqUDE4akJiTmdTeThVUkVwU2RtMUZHNWVWOEdfRXp4STBiQXUtZjRHY3h1ckFKVEhLREhnaWxNdG9XSGh3S1JCWnJtbUFpRE0zdURsVmppcDlLbFJLY3VvNGlDNEJuZkpRdnfSAboBQVVfeXFMUG4yVU42dmx3X0x3YU9IT2NCQUtwRHFEdHVLS29uRnR6QzBSaWJRU1NuTEpObXdDbmd5V2U0RUNtcHo5a0VJM3JSSVVBUHVJQmY5MC1uWjZJalAxOGpCYk5nU3k4VVJFcFNkbTFGRzVlVjhHX0V6eEkwYkF1LWY0R2N4dXJBSlRIS0RIZ2lsTXRvV0hod0tSQlpybW1BaURNM3VEbFZqaXA5S2xSS2N1bzRpQzRCbmZKUXZ3?oc=5) (Outlook India)
- unlock · SOSO · [SoSoValue (SOSO) to Unlock Tokens Worth About $6.81 Million in One Week - TradingView](https://news.google.com/rss/articles/CBMiywFBVV95cUxQS3pZY3BhUDM4VDl6MVlPUVRrcXU0NVl6RjNlWWhxYjJRdXlvT3JIQ1NsYWJjLXAxNS0wN2FKM1d3Y0ZxRFNKTkJLUF9lelQtQW95SjRDV1RXWDhvSVVXSHNXdmtyV3BiM1hsd3FaWnM3M0hGc3RqeXNNbFRhZFVENkpwLWJmZlB5aXVJVFVrYTdiVWx1M3F3c01xT04zckJOa0VkdGliYzM0bmt0R3N5V19PSnN1b3Y4YVFkYWFUMjllNnpwTm1GeVJYcw?oc=5) (TradingView)
- airdrop · nový projekt · [Saturn’s points season and Zest’s airdrop claim... - Pluang](https://news.google.com/rss/articles/CBMijwFBVV95cUxOVW95cW5mV1BTUi1FVWt6b3dON3JHcUN0OHhCUzJGR0NDYmd5UWZwd1I3MWJNbEFzX05sTFp1dXhvcnk4OFVmVC1oMW82Ri04LUNnMldjX0VQQmU2dDFMbnRyd3dmU3otSGR6MV9PbTdWWmF6a01sRkFzTTBYc0QtQlhNYi1yQ3phR2ZRano3MA?oc=5) (Pluang)
- airdrop · nový projekt · [Crypto airdrops week 50/2026: Saturn, Zest, Extended, VAR - CryptoTicker.io](https://news.google.com/rss/articles/CBMikAFBVV95cUxPU21JRFZuOGc1TUtHREhraGp2QnhORjd6RllHX0ZQbVF3YXN0ci04bk5pZHRXZ0ZscTRHb3MtN19QNW94OEtCNnJmeHM1UWdqWHI1R19MZFZZOGpOT2RMUkNWNmN6ZnNYSEh3MnhiVGs1TGNBQlFEcHdWV2ViVW5qSlhVTU5RclUycVlEeEkwOG0?oc=5) (CryptoTicker.io)
- airdrop · nový projekt · [Ozak AI TGE: Why Is the $OZ Launch Now Set for Q1 2027? - CoinGabbar](https://news.google.com/rss/articles/CBMigAFBVV95cUxNUmtycW1TajNfdFF0SVFuQ2ZLeFdjcDdMb1pqazhQNng1bzdHU19sUkkxclVkeU1FX0EzT3VnSWFWTktuRFhXbnY3cVQxZ3dkNHhFLVJFeEcwTlo3akJraUswcFNrUkk3bVQzSEJscUJibTFxVUZ3MFVRcHdRVnBBdA?oc=5) (CoinGabbar)
- airdrop · nový projekt · [GenLayer GEN Airdrop is Live: Claim Rules, Vesting and Early-Claim - CoinGabbar](https://news.google.com/rss/articles/CBMijgFBVV95cUxNU1pUXzhnX0o4RzVkYnNObG1qZ0c4YzFZMFdma0cwbEhURThicGQ2aWhZRlhWc1pmUDlRSkg0S1N1QVhXQjJFdHBJdFZPakJ6WkpkUkJXRl92eHlxYTZRRDBCWExPclN2UGJQazBzUERhXzNhZVVMQ2pueWgzZ1dZUDAwRmZUdWZVY21kQ0VR?oc=5) (CoinGabbar)
- unlock · PIEVERSE · [PIEVERSE Rally Faces a Test as Token Unlock Approaches – Can the Price Break Above $1.70 and Reach $2? - CryptoRank](https://news.google.com/rss/articles/CBMi0AFBVV95cUxQWlhNb1ZSNW5XRmM5djViMmRfYWJQWW42V25LWWJkUXQxcEZlYVU1RGJpMEY3Si1wSWw2TDRIREhLX2ZSZmVacTg3ejhIeXJmTHBxNmQwVmxwMjRqMUNSTEl2Q09rLUM0dXg1UVNQYlp4eWlTMXp6dHRhVVVUTS1XRkhCM1h6b3dIVEhHTnJQWk1TQmF3OFNRUG9vLU1MYWQ2WjM0YkhMUDhWaERQS29jVjhvRWVJSDlsNjFZUk1acWZiQV9tc0l5c0k4eU5HRDlL?oc=5) (CryptoRank)
- unlock · ARB · [Arbitrum Ecosystem Expands as New ARB Unlock Tests Token Value - CoinGabbar](https://news.google.com/rss/articles/CBMiiwFBVV95cUxNVlVRNVpTMmFKWDMxd0Y3VTZoMURJaHhoYVQxRGVYMUJaSlNOdjI3N3FNcnJsMGctbi1Wb0o3eHVpMWJMeGJ2UXRhdF9SbHgzTEd4QXZ5RmR6Q3BsT3pwMHRBSnNlOFVsSTd0elZmLTdTZkVCa3Uwb0MzUmpYa2R0Vl9OVDNLRnBHQUln?oc=5) (CoinGabbar)
- unlock · STRK · [Why Is Starknet Up 15% After Unlocking 127 Million STRK? - WEEX](https://news.google.com/rss/articles/CBMimAFBVV95cUxQcXVjTlVBTjFPYkprUHgtNjh0UTQ1SVd2WU5WMEFaUzdDTmJXOE8xYmhPMS1EcUg5aXNIVzRQTVc0OVU4MTdrcGY3a2dEaWxfR1hrWGdTOFpmZ29uajQ2VEVtTF94aV9BWVNDMkQ5ZExBRXl5NmFaazFXdmVxTkp3Q3Q0WS1jempISENCUDNQSGtpRmotbUtBOQ?oc=5) (WEEX)
- unlock · nový projekt · [Upcoming Crypto Token Unlocks 2027: Verified Dates and Gaps - CoinGabbar](https://news.google.com/rss/articles/CBMikgFBVV95cUxQRVdQNVk4d25PMWJHVmJmS0V4WU00VV9qdTBJOUJZTTAwSFNTLXU5OXNDRWxTN3d1WUI2ZGtwOVl6aTRxbTJfWEhXN1FCM0J5cUEtVDdxVERETnBzZkVSTWNUSGlpQ2RzWnoxUDJicjRDVjhIVXdOQkN2YlJsNWhnTFB4MmtveWlWVDR6UzZzWUtQdw?oc=5) (CoinGabbar)

## Supply (150 největších mincí)

Plně v oběhu (≥ 99 % max. supply): OKB, QNT, PEPE, SKY, NEXO, 币安人生, ETHFI, APEPE, VET, BEAM, BONK, NFT, KOGE

Nejvíc tokenů teprve přijde (v oběhu < 60 % max. supply): ADI 4 %, BTW 7 %, PI 11 %, STABLE 18 %, PEARL 20 %, SENT 21 %, M 23 %, HYPE 24 %, LIT 25 %, UB 25 %, WLFI 27 %, PIEVERSE 27 %, WBT 30 %, ASTER 32 %, JUP 33 %

## Zdroje

- CoinGecko trhy: ok (228)
- CoinGecko trending: ok (15)
- CoinDesk: chyba: HTTPError
- Cointelegraph: ok (30)
- The Block: ok (20)
- Decrypt: ok (36)
- CryptoSlate: ok (10)
- Blockworks: ok (40)
- Bitcoin Magazine: ok (10)
- Google News: altcoiny: ok (40)
- Google News: airdropy: ok (29)
- Google News: unlocky: ok (9)
- Google News: partnerství: ok (40)
- Google News: listingy: ok (40)
- Reddit r/CryptoCurrency: chyba: HTTPError
- Reddit r/CryptoMarkets: chyba: HTTPError
- Reddit r/altcoin: chyba: HTTPError

Nejde o finanční poradenství.
