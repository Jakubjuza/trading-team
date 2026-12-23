# 🔭 Lovec talentů – o čem se mluví, unlocky a supply

Aktualizováno 2026-12-23T19:10:19+00:00 · zdroje 13/17 · Agentown: Draft City (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8). Kód `research/scout.py`, AI část agent `talent-scout`.

Je to popis a seznam kandidátů ke sledování, ne vstupní signál. Pravidlo kandidáta „o čem se mluví“ (předem): ≥ 5 zmínek za 24 h z ≥ 3 zdrojů a ≥ 3× víc než průměr 7 dní. Každý kandidát se měří po 7 a 30 dnech proti BTC; měřítkem je náhodná mince z top 100.

## Úspěšnost kandidátů (proti BTC)

| druh | kandidátů | 7 d: změřeno | 7 d: lepší než BTC | 7 d: Ø proti BTC | 30 d: změřeno | 30 d: úspěšnost | 30 d: Ø |
|---|---:|---:|---:|---:|---:|---:|---:|
| 📣 o čem se mluví | 9 | 6 | 16,7 % | -3,26 % | 0 | – % | – |
| 🔥 CoinGecko trending | 47 | 29 | 24,1 % | -18,60 % | 0 | – % | – |
| 🤖 kandidáti AI lovce | 38 | 29 | 58,6 % | +1,31 % | 0 | – % | – |
| 🐒 náhodná kontrola | 21 | 14 | 57,1 % | -5,05 % | 0 | – % | – |

Pod 30 změřenými kandidáty je to malý vzorek – nic z toho neplatí jako ověřené.

## O čem se mluví (24 h)

| mince | zmínek 24 h | obvykle/den | × | zdrojů | témata | 24 h |
|---|---:|---:|---:|---:|---|---:|
| 📣 ZEC (Zcash) | 10 | 1,6 | 6,4 | 8 | – | +19,9 % |
| BTC (Bitcoin) | 55 | 41,4 | 1,3 | 21 | listing, hack, upgrade, etf, lawsuit | +4,0 % |
| DGAI (DGrid AI) | 3 | 0,0 | 6,0 | 3 | airdrop, listing | +2,1 % |
| PUMP (Pump.fun) | 2 | 0,1 | 4,0 | 2 | – | +7,6 % |
| BNB (BNB) | 3 | 1,3 | 2,3 | 3 | – | +2,4 % |
| ETH (Ethereum) | 8 | 13,0 | 0,6 | 5 | upgrade, etf | +3,0 % |
| WLFI (World Liberty Financial) | 2 | 1,0 | 2,0 | 2 | – | +7,8 % |
| SOL (Solana) | 3 | 3,4 | 0,9 | 1 | – | +3,9 % |
| VVV (Venice Token) | 1 | 0,3 | 2,0 | 1 | – | +8,3 % |
| PONS (Pons) | 1 | 0,1 | 2,0 | 1 | – | +5,4 % |
| UNI (Uniswap) | 1 | 0,4 | 2,0 | 1 | – | +5,2 % |
| FLR (Flare) | 1 | 0,1 | 2,0 | 1 | – | +0,3 % |
| ALGO (Algorand) | 1 | 0,3 | 2,0 | 1 | – | +2,1 % |
| MON (Monad) | 1 | 0,4 | 2,0 | 1 | unlock | +6,8 % |
| POL (POL (ex-MATIC)) | 1 | 0,0 | 2,0 | 1 | – | +4,3 % |

## Průzkum AI lovce (2026-12-23)

- **buzz** ZEC : ZEC +18 až +28 % (22.–23. 12., intradenně 589 → 835 $) po poznámkách Anthropic o postkvantové kryptografii Zcash; CoinGecko trending #1 – [crypto.news – Zcash price rallies 18 % after Anthropic praises its cryptography](https://crypto.news/zcash-price-rally-anthropic-quantum-research/)
- **buzz** BTC : BTC +3,6 až +5 % na 47,1–48,5 tis. $ (krátce 49 tis.) – trh čte poznámky Anthropic k zabezpečení Bitcoinu jako uklidnění kvantových obav; likvidace shortů 239–362 M$ – [Finwire – Why is Bitcoin price up today, December 23?](https://finwire.io/news/crypto-news/why-is-bitcoin-price-up-today-december-23)
- **upgrade** CRO 2027-01-12: Upgrade sítě 12. 1. 2027: konec nové emise CRO a start pálení 50 mld. CRO ze strategické rezervy (1,25 mld./měsíc do března 2030) – [Coinpaper – Why is Cronos down despite its biggest tokenomics overhaul](https://coinpaper.com/40860/why-is-cronos-cro-down-today-despite-its-biggest-tokenomics-overhaul-in-years)
- **partnership** SOL : Solana Foundation a Stage Five (Jižní Korea): blockchainové služby v mobilních tarifech a platby stablecoiny – [PrimeXBT – Solana and Stage Five plan blockchain services for South Korean mobile plans - PrimeXBT](https://news.google.com/rss/articles/CBMipgFBVV95cUxOUjM3a3EyX1N5ZHlXQUpGalV2NXJjSmZpWHNkYUF1UEE0Y280YUpHdllCdnlIWkFWeWJwT0tGU1FxTGM0ZmlSRko4bkUxek90UHZWRFpoSGdQUF92WW5MSUQzM2dwanAxZG1YeXQ3TVlvUlNtTUdUcUE0RzM1cDNkWmhncFdTSkVKc0U1Rm1DNklGSWxnTnhmXzVzY2dDcWgzRmRHUW53?oc=5)
- **risk** ONDO : ONDO 21.–22. 12. −16 až −23 % po rozhodnutí soudu v Delaware: Kathleen Allman (matka zesnulého zakladatele) se platně jmenovala CEO a sestavila board – [Cointelegraph – Ondo founder's mother wins battle for control](https://cointelegraph.com/news/ondo-founder-mother-win-battle-control)
- **buzz** STRK : STRK 21. 12. +20–23 % (objem 273 M$ při mcap 439 M$), 22. 12. zpět −10,7 % – kvantové vyprávění a změny delegace – [SpazioCrypto – Starknet up 23% with $273M volume](https://en.spaziocrypto.com/altcoins/starknet-strk-surge-23-percent-273-million-volume/)
- **risk** GALA : Exploit mostu Gala (18. 12.): neoprávněně vyraženo 3,5 mld. GALA, ztráty ≈ 5,8 M$ (PeckShield); GalaChain a most pozastaveny – [Coinpaper – Gala Games suffers $5.8 million bridge exploit](https://coinpaper.com/40833/gala-games-suffers-5-8-million-bridge-exploit-as-gala-price-plunges)
- **unlock** SOSO 2026-12-24: Velký unlock 23,46 mil. SOSO (5,06 % uvolněné supply, ≈ 5,6 M$) pro přispěvatele, investory, ekosystém, nadaci a partnery – [Tokenomist – SoSoValue unlock events](https://tokenomist.ai/sosovalue/unlock-events)
- **unlock** SENT 2027-01-22: Unlock 512,5 mil. SENT (≈ 7,1 % oběžné, ≈ 12,8 M$) 22. 1. 2027 – 20 % insideři, 17 % investoři – [Tokenomics.com – Sentient unlocks](https://app.tokenomics.com/tokenomics/sentient/unlocks)
- **unlock** BLESS 2026-12-23: Unlock BLESS ≈ 3,8–4,6 M$ (≈ 15–28 % tržní kapitalizace) 23. 12. – [TokenPost – Weekly token unlocks Dec 21–27](https://www.tokenpost.com/news/investing/79582)
- **unlock** ZRO 2027-01-20: Měsíční unlock 23,3 mil. ZRO (3,55 %, ≈ 14,9 M$) pro rané podporovatele a tým – [MrNasDog – Token unlocks January 2027](https://mrnasdog.com/token-unlocks/january-2027)
- **unlock** KITE 2027-01-03: Unlock 86,7 mil. KITE (3,62 %, ≈ 5 M$) pro komunitu a moduly – [MrNasDog – Token unlocks January 2027](https://mrnasdog.com/token-unlocks/january-2027)
- **risk** BTC 2026-12-23: Dnes 13:30 UTC PCE za listopad (konsenzus jádro ≈ 0,2 % m/m, 3,3–3,4 % r/r); 25. 12. vánoční expirace opcí BTC (max pain 64–66 tis. $) – [CoinLive via Longbridge – November PCE lands Wednesday](https://longbridge.com/news/309325426)
- **upgrade** APT : Aptos schválil AIP-137 (volitelné podpisy SLH-DSA na mainnetu), Sei schválil SIP-5 (ML-DSA-44), Hyperliquid zapnul SLH-DSA na testnetu HyperCore – [KuCoin – Crypto Daily Market Report Dec 22, 2026](https://kucoin.com/news/articles/crypto-daily-market-report-december-22-2026)
- **risk** Binance – konec vkladů/výběrů na vybraných sítích 2026-12-25: Binance 25. 12. 08:00 UTC končí vklady a výběry EUL, HYPER, MAV, ZBT a ACE na vybraných sítích (Arbitrum, Base, BSC, Optimism, zkSync, Endurance) – [CoinStats – Binance sets December 25 deadline for five tokens across six networks](https://coinstats.app/news/79645b6eca7a3e3cb3217269508b9feb722044d787aeb18df9a6f37a274e3c26_Binance-Sets-December-25-Deadline-to-End-Support-for-Five-Tokens-Across-Six-Networks/)
- **risk** WLFI : Justin Sun 18. 12.: „Držet USD1 prostě není bezpečné“ – vyzval k přesunu do jiných stablecoinů; oběh USD1 za 2 měsíce −51 % (> 2 mld. $) – [crypto.news – Justin Sun warns against holding USD1 as stablecoin supply falls 51%](https://crypto.news/justin-sun-warns-against-holding-usd1-as-stablecoin-supply-falls-51/)
- **buzz** ARB : Standard Chartered (Kendrick) potvrdil býčí výhled na Arbitrum i po výprodeji; cíl 10 $ do konce 2030 při ceně ≈ 0,10 $ – [The Block – Standard Chartered sticks with bullish Arbitrum outlook despite crypto selloff](https://theblock.co/news/markets/2026-12-18-standard-chartered-sticks-with-bullish-arbitrum-outlook-despite-crypto-selloff-456108)
- **upgrade** ETH : Vývojáři Etherea vyřadili 20 návrhů pro upgrade Hegota a dají přednost postkvantové bezpečnosti (18. 12.) – [The Block – Ethereum developers dump 20 Hegota proposals, prioritize post-quantum security](https://www.theblock.co/news/ecosystems/2026-12-18-ethereum-developers-dump-20-hegota-proposals-prioritize-post-quantum-security-456159)
- **buzz** AAVE : SEC (Corporation Finance) 16. 12.: permissionless lending pooly bez privilegovaných kontraktů nejsou nabídkou cenných papírů – [The Block – SEC clarifies certain lending pools fall outside securities registration requirements](https://theblock.co/news/regulation/2026-12-16-sec-clarifies-certain-lending-pools-fall-outside-securities-registration-requirements-455866)
- **risk** 0G 2026-12-24: Upbit rozhodne 21.–24. 12. o 0G: zrušení varování, prodloužení, nebo delisting – [edgeX – Upbit suspends 0G deposits ahead of December delisting review](https://pro.edgex.exchange/en-US/news/article/upbit-suspends-0g-deposits)

## 🎟️ Pre-market a pre-IPO × skutečnost

Prémie jen při ověřené stejné jednotce kontraktu, jinak „nesrovnatelné“.

| aktivum | burza | kotace | reference | prémie | stav | po listingu |
|---|---|---|---|---:|---|---|
| DeepSeek (ipo) | LBank DEEPSEEKUSDT (+ Polymarket Perps, MEXC; Bybit DEEPSEEKUSDT od 22. 12.) | 289.29 USD za kontrakt = implikovaná valuace v mld. USD (cena × 1 mld. odhadovaných akcií / 1 mld.) | 90.0 mld. USD valuace (soukromé kolo, říjen 2026) (last_round) | +221 % | před listingem | – |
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

- unlock · GRAM · [Critical Day for the TON Ecosystem: 36.58 Million GRAM Tokens Set to Unlock - Kriptofoni](https://news.google.com/rss/articles/CBMicEFVX3lxTFA3N3ZNVUFIREhyUEJvTG5ieXVWTEw5dWdlLUxnS29ZLWFvOFJUVTk1MmVFekhMZk1lUGsxQy02R1Y2dVRnc25HWFV0MF8zcVpYUEZaWDRteFJsNW9TVW1fdjNwVC1aRXNpSmZfMzBlRTI?oc=5) (Kriptofoni)
- airdrop · DGAI · [DGrid AI Airdrop: How to Claim 43 DGAI Tokens on Binance Alpha? - CoinGabbar](https://news.google.com/rss/articles/CBMiiAFBVV95cUxPOXFuTWxhaDhLa3FyRmhCa1RIM19rbkNQNUhxSmxLYXRsOHdhUVVBTUlCYUdYaVE0amsxOVhnSW1PV0hrMHZId0NFX2RPZWp5ZFgwRHFGbmlCUkRrcFNyUjRCdVBNUDBWaEFYbC05WjNfa191N2hUYzFzUm52dFBzV2NqaXdCdGNI?oc=5) (CoinGabbar)
- airdrop · nový projekt · [KALOS Airdrop Checker Goes Live as Two-Day Claim Window Nears - CoinGabbar](https://news.google.com/rss/articles/CBMijgFBVV95cUxPY1U5by1iWkRHUkxVbDZSYVlsNkt3aHhyZkt4MU03SmhoSkRuX2lUemx1NlFiNGw2S2RjbmMtRGk3dVBHXzZfRUlsMElXOElPXzdWMmFiYTN5WDkwNnREN0t4eHA5RjVuSzNtQVNJU0JWVGNCRFlkSkRfQkFuUzRCUG5tbmlNUVdGc1dKQW9B?oc=5) (CoinGabbar)
- airdrop · DGAI · [Binance Alpha Lists DGrid AI Token With 43-Token Airdrop - TOKENPOST](https://news.google.com/rss/articles/CBMiWEFVX3lxTFBPMnNCOUtuMFhScDJUakxGX1hBWHhzZWhsMzZqQzZiQTBGX1lOLTgtMkJuOXZyMzZ3OGJocDNNcFVBdkJoVTdLMl9HdFdZcElmTk5EYTBKcUs?oc=5) (TOKENPOST)
- unlock · MON · [How Big Is Monad's 24 December Unlock? It Depends Who Counts - Altcoin Buzz](https://news.google.com/rss/articles/CBMickFVX3lxTFBqOTRsNUVOZl9kN043a2VsVzMtbUNIRUlCcjNjVkJ5WGx1cTQ2WTZCU0ZSeFd4TVVKNDRBYkdoT2tYNVZLVHM5VGpUTnJZeG1td2tPcUxlOXo5aTdFdlV2c2hQWjM3ckdpS3Z0YVg4Q1gwdw?oc=5) (Altcoin Buzz)
- unlock · ONDO · [ONDO Price Crash Continues: January Token Unlock Adds to Uncertainty Along With Succession Dispute - Coinpedia](https://news.google.com/rss/articles/CBMi0AFBVV95cUxQYUpNT1NnSmEzaVJIamFGWVlBLW1xc2Q3eXEwcmVEV3h5M0FnM3JhUkpNSXg2Q0txb3BqWTVINXlJdmFfS3JpVzBKRmxhajFDUzRZVmlDelduZWlKYWJwejJPMWNobmxWVUVxOFBHVUpVUnl4dklIandZRmY4RE9rNzVCTnozWlJOckszUXVTV0h4MHNWNC14MjRYNDBvQ1hla1R3WGhQd216M0o1RE9HU2FEaVRrSExpM0dhMktwZmFaOUdoQjllOXN1ZnFKN1Qx0gHWAUFVX3lxTFBQSDZLTjdTWDBsczVsZkJyVk5IcDE3Y0dVTHNKU1lXZWhGRGJKWnlkcnhSTzBpa0JfeVJIMlNtWWZrVmtmVUpONG5GY0EyYm9SRGo0Ty01RFlwYnBJT01nckRBVEVLUmZjVUFRZFd4RVZKeG1yU2RiOFRHTkpWOWhBMGRVRW1tMFppZ25BMHBBUUgyRDlKUWdIVkFicG9YU2RRUDA2VGQ2VzdHWHhUOFJpMzJfUjJBSnE3VnFZSHBFOXpiNGk0TVg1X1JZT0ZaZnVwVFdKWlE?oc=5) (Coinpedia)
- unlock · BTC · [Bitcoin’s lending market faces a $319 million liquidation cliff](https://cryptoslate.com/bitcoins-lending-market-faces-a-319-million-liquidation-cliff/) (CryptoSlate)
- unlock · HYPE · [Ozak AI Token Unlock: $47M This Week, $905M HYPE Next - CoinGabbar](https://news.google.com/rss/articles/CBMiggFBVV95cUxNR3FrbXFHZE9KckF1SFFYU0MwajM0VXpVZHdFVGpKdnc5Q2c3QzBJcjdXeHc1VkNobmdJaDFkbkFPdkJvbnJlYVQ2dHJybEdqVFFraEVGX1FVQ2lqejd3RktFWFNTcnRKRGZWOUJFQmhFVW9RN3UxVnM0Nlc3bVdJT0VR?oc=5) (CoinGabbar)
- airdrop · JUP · [Crypto airdrops week 52/2026: StandX, Extended, Grass, JUP - CryptoTicker.io](https://news.google.com/rss/articles/CBMiigFBVV95cUxOOF83WDhKb2VKZmVVZk5sM05DakxnWnY3TDRJY3dOWk1idDdiWnZidGMxVmw5NzNjSi1yVGRHOXhSVEdwWGlHS1FjbUlfS0xYR3JjUmpmSjFEVzVJSFl5OTZPOGs2Y0NUcGFWb0NBWnZDSndjX2hFMy1EOXV5dU1fQ0tmelA1VXFVNFE?oc=5) (CryptoTicker.io)
- airdrop · nový projekt · [Crypto airdrops week 52: StandX and Extended close on New Year's Eve - CryptoTicker.io](https://news.google.com/rss/articles/CBMiigFBVV95cUxOOF83WDhKb2VKZmVVZk5sM05DakxnWnY3TDRJY3dOWk1idDdiWnZidGMxVmw5NzNjSi1yVGRHOXhSVEdwWGlHS1FjbUlfS0xYR3JjUmpmSjFEVzVJSFl5OTZPOGs2Y0NUcGFWb0NBWnZDSndjX2hFMy1EOXV5dU1fQ0tmelA1VXFVNFE?oc=5) (CryptoTicker.io)
- airdrop · GT · [Gate Will Airdrop Refunds for $50,000 Lost to Old Wallet Approvals - Altcoin Buzz](https://news.google.com/rss/articles/CBMilwFBVV95cUxNUllwZGo5ekdyYTNYR1FaWWlRU25qTlFnMGlGanE0ckI3MUpkZGpMNmtUak9ma0lYdm9Bd3FBNGJIR3FlaGpqMjVMTWdiWXhDaHc0WEF4TVhsbmVwNnFENkZoR1lPQkpFTnIxSlJmVGJzTTdJZUlrVG1BN2dzYndPTkItZkU4bnRiR2QwcFE2RVd5RjI0RTA0?oc=5) (Altcoin Buzz)
- unlock · nový projekt · [What is a 'Token Unlock' and why can small coins fall when more tokens become available? This week's holid - The Economic Times](https://news.google.com/rss/articles/CBMimwJBVV95cUxOTndtQnFOTm5EYVRMS2l1ZnEzWjNJaUdJUU5QQXFOcEk5NlJUaEpRRkpaNHhoUkNaTzZyVHE4WlBKRGJCeXFyYmNMangwX09FRjMyRUVFSS1LU0l3QTBoaU9EM1ZjZHJlZFBQbTlrMEJtSlBFdktCODhGNmloR1pLT0pwUTY3OUV2aTBWUFd5MGpBbjJRVDhuRUk1WnB5czZDazJ6OWxkWHVRdVZBam0zU1BZek5zaEJKUXdGNlJpWFZjUmpzZzZFSjlzOXhtcWdVVGdET0FMUWs5UDV0UnNsbjZHaTA2WnY5aDJrTmR1QlAxb3pKaGphZFNCSVo0bWdfUC1yNWl3TzBQSXJ0MFYxblBHTkhCekVrSkNJ0gGgAkFVX3lxTE4wWXpJUFRmTTB1MDVkNjZuVDNuWGt1bHJNYlVYTXRVYWxHSmswUkI5TW95cklwMzcyUk1GWWc4WUhISW9GSExoTVdKTW90bVVmMnFRMHhXVE1teXU2VUdlUnJnRTVpTk5ubHExODMxUllfc2k4MHFoVzZwTVY1UkpFakw4TjF1NEdYMU1NVGRlRWJ1ekhtN05NV3dxS1NDMkhJbVJwRTcxU3RsU2tKeEMzS1VNdWpLNEQycFRkelFXTW5NYjJYLUlnVjNicWtjWXNBbEhKRlVxbmgwNDFhc20tYzZkMV9LUFhfVUdwWDMtTzBENmgtOW9sYXlYNFEwRFE0Y2VpcVg5Rk53X3I2ZTNGOVJNT3J4cWtCNERRVTVUVA?oc=5) (The Economic Times)

## Supply (150 největších mincí)

Plně v oběhu (≥ 99 % max. supply): QNT, OKB, PEPE, SKY, 币安人生, NEXO, VET, ETHFI, APEPE, BEAM, BONK, KOGE, NFT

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
- Google News: altcoiny: ok (40)
- Google News: airdropy: ok (37)
- Google News: unlocky: ok (8)
- Google News: partnerství: ok (40)
- Google News: listingy: ok (40)
- Reddit r/CryptoCurrency: chyba: HTTPError
- Reddit r/CryptoMarkets: chyba: HTTPError
- Reddit r/altcoin: chyba: HTTPError

Nejde o finanční poradenství.
