# 🔭 Lovec talentů – o čem se mluví, unlocky a supply

Aktualizováno 2026-12-09T18:04:40+00:00 · zdroje 13/17 · Agentown: Draft City (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8). Kód `research/scout.py`, AI část agent `talent-scout`.

Je to popis a seznam kandidátů ke sledování, ne vstupní signál. Pravidlo kandidáta „o čem se mluví“ (předem): ≥ 5 zmínek za 24 h z ≥ 3 zdrojů a ≥ 3× víc než průměr 7 dní. Každý kandidát se měří po 7 a 30 dnech proti BTC; měřítkem je náhodná mince z top 100.

## Úspěšnost kandidátů (proti BTC)

| druh | kandidátů | 7 d: změřeno | 7 d: lepší než BTC | 7 d: Ø proti BTC | 30 d: změřeno | 30 d: úspěšnost | 30 d: Ø |
|---|---:|---:|---:|---:|---:|---:|---:|
| 📣 o čem se mluví | 5 | 0 | – % | – | 0 | – % | – |
| 🔥 CoinGecko trending | 15 | 4 | 25,0 % | -40,42 % | 0 | – % | – |
| 🤖 kandidáti AI lovce | 19 | 6 | 50,0 % | +28,31 % | 0 | – % | – |
| 🐒 náhodná kontrola | 7 | 1 | 100,0 % | +24,07 % | 0 | – % | – |

Pod 30 změřenými kandidáty je to malý vzorek – nic z toho neplatí jako ověřené.

## O čem se mluví (24 h)

| mince | zmínek 24 h | obvykle/den | × | zdrojů | témata | 24 h |
|---|---:|---:|---:|---:|---|---:|
| 📣 ONDO (Ondo) | 5 | 0,6 | 8,8 | 5 | etf, partnership | +1,8 % |
| 📣 SOL (Solana) | 6 | 1,6 | 3,8 | 5 | partnership | +2,8 % |
| BTC (Bitcoin) | 55 | 44,3 | 1,2 | 13 | etf, upgrade | +8,1 % |
| ETH (Ethereum) | 10 | 6,7 | 1,5 | 7 | upgrade, hack | +5,5 % |
| ENA (Ethena) | 2 | 0,1 | 4,0 | 2 | partnership | +1,6 % |
| NEXO (NEXO) | 2 | 0,0 | 4,0 | 1 | – | +12,2 % |
| XRP (XRP) | 5 | 4,0 | 1,2 | 5 | partnership, upgrade | +1,7 % |
| HYPE (Hyperliquid) | 2 | 0,7 | 2,8 | 2 | – | +7,4 % |
| CASH (CASH) | 2 | 1,1 | 1,8 | 1 | – | +0,0 % |
| KCS (KuCoin) | 1 | 0,3 | 2,0 | 1 | – | +0,7 % |
| LINK (Chainlink) | 1 | 0,0 | 2,0 | 1 | partnership | +1,1 % |
| FF (Falcon Finance) | 1 | 0,0 | 2,0 | 1 | upgrade | +11,2 % |
| AAVE (Aave) | 1 | 0,4 | 2,0 | 1 | – | +0,7 % |
| CC (Canton) | 1 | 0,3 | 2,0 | 1 | partnership | +6,0 % |
| SENT (Sentient) | 1 | 0,0 | 2,0 | 1 | listing | -1,3 % |

## Průzkum AI lovce (2026-12-09)

- **risk** BTC 2026-12-09: Fed dnes 19:00 UTC: trh čeká zvýšení sazeb o 0,25 b. na 4,00–4,25 % (≈ 95 %); CPI za listopad 10. 12. 13:30 UTC – [Kiplinger – December Fed meeting 2026 live](https://www.kiplinger.com/investing/live/december-fed-meeting-2026-updates-and-commentary)
- **partnership** ENA 2026-12-08: Tether plánuje investici do Ethena Labs (opce až na 3 % supply ENA během roku); ENA +25 % za den – [The Block – Ethena to lend USDT as Tether plans investment](https://www.theblock.co/news/business/2026-12-08-ethena-to-lend-usdt-against-bitcoin-ether-and-gold-as-tether-plans-investment-451491)
- **risk** BTC 2026-12-08: GameStop prodal všech ≈ 3 858 BTC (328,7 M$, Ø 85 200 $) a ukončil bitcoinovou treasury – [The Block – GameStop empties bitcoin treasury](https://www.theblock.co/news/business/2026-12-08-gamestop-exits-bitcoin-treasury-452545)
- **risk** KCS 2026-12-08: EU navrhuje zákaz transakcí s KuCoinem ve 22. balíku sankcí proti Rusku; rakouský FMA zakázal činnost EU entity – [CoinDesk – EU proposes ban on KuCoin](https://www.coindesk.com/policy/2026/12/08/eu-policy-makers-propose-ban-on-crypto-exchange-kucoin-in-latest-russia-sanctions)
- **listing** JOE 2026-12-09: Upbit listuje JOE a VERONA (dříve XION) dnes 11:00 UTC – jen trhy BTC a USDT, bez KRW – [Wisevoter – Upbit schedules Verona, JOE trading](https://wisevoter.com/world/2026/12/09/upbit-schedules-verona-joe-trading)
- **new_project** STRN 2026-12-09: TGE Saturn (STRN) 9. 12.; Bithumb listuje STRN – [Today in DeFi – Saturn TGE today](https://news.todayindefi.com/p/saturn-tge-today-tether-invests-in)
- **unlock** FF 2026-12-29: Velký měsíční unlock ≈ 203 mil. FF (≈ 20 M$) 29. 12.; listopadová tranše 210 mil. = ≈ 6 % oběhu – [Infopovod – Token unlocks December 2026](https://infopovod.org/crypto/en/token-unlocks-december-2026/)
- **upgrade** ZEC 2026-12-08: Držitelé ZEC téměř jednomyslně podpořili postkvantové upgrady a pojistky shielded poolu – [The Block – Zcash holders back post-quantum upgrades](https://www.theblock.co/news/ecosystems/2026-12-08-zcash-holders-back-post-quantum-upgrades-shielded-pool-safeguards-near-unanimous-vote-451502)
- **unlock** ADI 2026-12-09: Velký unlock 11,44 mil. ADI (≈ 11,75 % oběžné supply, ≈ 80 M$) 9. 12. – [CoinGabbar – Weekly token unlocks (ADI)](https://www.coingabbar.com/en/weekly-token-unlocks-adi-jto-iota-dos)
- **unlock** RAIN 2026-12-10: Sporný unlock RAIN ≈ 73 M$ (≈ 5 % oběžné supply): kalendáře 10. nebo 12. 12., Tokenomist žádný neuvádí – [TokenPost – $319M unlocks](https://www.tokenpost.com/news/investing/70429)
- **unlock** MON 2026-12-24: Unlock 992 mil. MON (1,46 % uvolněné supply, ≈ 7,8 M$) pro tým, investory a treasury Category Labs – [Tokenomist – Monad](https://tokenomist.ai/monad)
- **upgrade** ZETA 2026-12-10: ZetaChain se vypíná a přechází na Solanu (≈ 05–06 UTC 10. 12.); ZETA až +139 % za 24 h – [crypto.news – ZETA surges ahead of Solana migration](https://crypto.news/why-is-zetachain-price-up-today-solana-migration/)
- **risk** GLMR 2026-12-22: Binance 22. 12. (03:00 UTC) stahuje GLMR, GNS, HEI a MOVR ze spotu – [FX News Group – Binance to delist GLMR, GNS, HEI, MOVR](https://fxnewsgroup.com/forex-news/cryptocurrency/binance-to-delist-glmr-gns-hei-movr/)
- **upgrade** ETH 2026-12-15: Glamsterdam: testnet Hoodi 15. 12. (19:12 UTC), mainnet předběžně 26. 1. 2027 – [Bankless – Jan. 26 for Glamsterdam mainnet](https://www.bankless.com/read/news/ethereum-devs-pencil-in-jan-26th-for-glamsterdam-mainnet)
- **upgrade** POL 2026-12-14: Hard fork Salvador 14. 12. (blok 99 034 200, ≈ 14:00 UTC): vrácení 70,49 mil. POL z adres útočníků – [ChainCatcher – Polygon postpones Salvador](https://www.chaincatcher.com/en/article/2311179)
- **upgrade** SOL 2027-03-31: Cíl: postkvantová ochrana aktiv na mainnetu do 31. 3. 2027 (plán Anza z 3. 12.) – [crypto.news – Solana targets March 31](https://crypto.news/solana-post-quantum-asset-protection-march-2027/)
- **airdrop** NIGHT 2026-12-10: OKCoin Japan rozdá NIGHT 10. 12. v 17:00 držitelům XRP a dalších 7 mincí – [U.Today – NIGHT airdrop date for XRP holders](https://u.today/major-japanese-crypto-exchange-reveals-cardanos-night-airdrop-date-for-xrp-holders)
- **airdrop** ONDO 2026-12-28: Ondo Perps: nárok na odměny sezóny 1 do 28. 12. 13:30 UTC, výplata 7. 1. 2027 – [Crypto Briefing – Ondo Perps Season 1](https://cryptobriefing.com/ondo-perps-season-1-airdrop-openai-exposure/)
- **etf** HYPE : Fidelity 4. 12. podala S-1 na spotové ETF Hyperliquid (HYPE) a NEAR (FNEA), burza Nasdaq – [The Block – Fidelity files for NEAR and Hyperliquid ETFs](https://www.theblock.co/news/regulation/2026-12-04-wall-street-giant-fidelity-files-for-near-and-hyperliquid-etfs-450740)
- **upgrade** XRP : Test na AlphaNetu: 6 validátorů vyměnilo klíče za provozu; živá síť beze změny – [CoinDesk – XRP Ledger tests quantum-safe security](https://www.coindesk.com/tech/2026/12/07/xrp-ledger-tests-quantum-safe-security-without-restarting-its-network)

## 🎟️ Pre-market a pre-IPO × skutečnost

Prémie jen při ověřené stejné jednotce kontraktu, jinak „nesrovnatelné“.

| aktivum | burza | kotace | reference | prémie | stav | po listingu |
|---|---|---|---|---:|---|---|
| Anthropic (ANT) (ipo) | MEXC ANTUSDT Pre-IPO Futures | 100.6 USD za akcii (po rebase 17. 11.) | 83.0 USD za akcii (ipo_price) | +21 % | listováno | Kotace 100,60 $ v 02:50 UTC 19. 11. (před prvním obchodem). Perp zavřel 1. den na 98,33 $ (+18 % nad IPO), ≈ 1 % od uzávěru akcie 97,17 $. Po 7 dnech cenu kontraktu nemám; akcie 24. 11. pod 83 $, 27. 11. uzávěr 91,88 $. |
| Anthropic (ANT) (ipo) | Bybit ANTHROPICUSDT → ANTUSDT Pre-IPO perpetual | 1340.0 USD za 1/1 000 000 000 odhadované tržní kapitalizace (≈ implikovaná valuace v mld. $) | 83.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Nesrovnatelné – jiná jednotka (1 340 = ≈ 1,34 bil. $ valuace, ne cena akcie). Kotaci Bybitu po rebase a po listingu jsem nenašel. |
| Anthropic (ANT) (ipo) | Hyperliquid – trade.xyz xyz:ANT (HIP-3) | 110.48 USD za akcii třídy A | 83.0 USD za akcii (ipo_price) | +33 % | listováno | Kotace 110,48 $ v ≈ 16:44 UTC 19. 11., o 0,91 % pod otevírací cenou akcie 111,50 $. 11. 11. mark 103,93 $ (+33 % nad horní hranici rozpětí 78 $). Cenu kontraktu po 1 a 7 dnech nemám; akcie zavřela 1. den 97,17 $, 27. 11. 91,88 $. |
| SpaceX (SPCX) (ipo) | Hyperliquid SPCX pre-IPO perps | None USD za akcii (podle titulků, specifikaci kontraktu jsem neověřil) | 135.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Perps večer před IPO 162–180 $ za akcii (≈ +20 až +33 % nad IPO 135 $, Yahoo Finance/Barchart); akcie 1. den +19 % (Morningstar). Závěr 4. 12.: 132,01 $ – pod IPO i pod kotací perpů. Poslední 180denní lock-up skončil po závěru 8. 12.: až 797,6 mil. akcií (≈ 105 mld. $) volných od 9. 12. |
| OpenAI (ipo) | Hyperliquid – Entropy io:OAI (HIP-3) | 1189.2 mld. USD plně zředěné valuace (1 175 = 1,175 bil. $), ne cena akcie | 1250.0 mld. USD valuace (last_round) | -5 % | před listingem | – |
| Unitree Robotics (688836) (ipo) | Hyperliquid – trade.xyz xyz:UNITREE (HIP-3) | 93.0 USD za akcii (odvozeno: 92–94 $ ≈ 38 mld. $ valuace, Allium) | 22.37 USD za akcii (150,80 CNY) (ipo_price) | +316 % | listováno | Akcie otevřela na 1 100 CNY (163,12 $, +629 % nad IPO) – o ≈ 75 % výš než pre-market; kontrakt pak ≈ 121 $ (krátce > 140 $). Pre-market tedy výrazně PODCENIL debut. Cenu po 7 dnech nemám. |
| Moonshot AI (ipo) | Aster MOONSHOTUSD1 | 52.66 neověřeno (snad mld. USD valuace) | 50.0 mld. USD valuace (last_round) | nesrovnatelné | před listingem | – |

## Titulky o airdropech a unlockech (7 dní, měřeno)

- airdrop · nový projekt · [Variational raises $110 million as traders weigh token airdrop potential - Traders Union](https://news.google.com/rss/articles/CBMiowFBVV95cUxPM0NrUjQtczRqQnlyYURBMnkwb1dOYWFjaTA4ZUEta3lUdWFTR0txYmdocEpqZmFTWEpremk2N01BTXl4S2JKR18xWV9lYTY4ZHBEd29QQUNfWEJ0NWNvTFhaYXBNX2EyOTZjZDlVTVA3eWp1NU5ZOXduWTRTSW5GLW9KQmt1OUZPdEx2QmFlalRUX1Q4YzBDM0RXQ3h6YlpTSWZZ?oc=5) (Traders Union)
- airdrop · nový projekt · [Ozak AI Listing: Can $OZ Complete Its TGE Before 2027? - CoinGabbar](https://news.google.com/rss/articles/CBMihAFBVV95cUxQOC1EZnlOU3FCOGdxdDU1cG5haXRBb3ZaVmI1QTVIWVQ4dEZ4cHpJV1cxNHhpbXpkMUpjbl8tN1R6ZUhLUmZWYzZKd0hUQzMzQVZ1b05leVY4bEdsbUhuQ1ZXa1JPX0xfeFJ3Q3VjTXJQLXdrZENTYXRkci04ZWRlTzZFczU?oc=5) (CoinGabbar)
- unlock · nový projekt · [Saturn Plans December 9 Launch of STRN Token, Unlocking 15.5% of Supply - Wisevoter](https://news.google.com/rss/articles/CBMigwFBVV95cUxOLUozUURqWGd6amtjaEJpX3ZyVF83b2lDS2cxTUJWTkMyUGFIelVFMFNZTDRnSjZxSXlQa0hheWpTdmdIcTJHd180alBlVUE0MjE2NXFlVDZZTkhTeTVqejNGNFoyOW1Bb3VnWVRMTlBNR1c5RDVtRWtvYkFWYkZ3T2J2MA?oc=5) (Wisevoter)
- airdrop · nový projekt · [Equator Airdrop guide: Steps to potential Reward - CryptoRank](https://news.google.com/rss/articles/CBMiZEFVX3lxTE8xdDNXNy0tcElIMlI5ZXdrcEI2WjNJWDFBM1BhWGZHc2ZGTkc4ZEZfRjZpRnV2WHZrcEFOZVYydXRpZUNxQ3lERmVrVXQtSTNHNDJVUmZjR0tPcVY4UmVjNVZIVEg?oc=5) (CryptoRank)
- unlock · nový projekt · [ADI Chain Leads December 2026 With Its Biggest Token Unlock Event - CoinGabbar](https://news.google.com/rss/articles/CBMikwFBVV95cUxQYm1WdW9acU5GV2dIektlWFdWSldRZm9CU2FmTFFNVDhaM0xRaE5mMXpIMnRoMzRoX1lpV2hwWHRvVnlncGR5NUQ1ZjhhdmZJSUJhSGVMNlZ4dXVKQWpDZU4yRjc4dE44THZsYUo0bXFlOGZGVE5kcGotWU5jbHoxUThjRG1pbW5XMU9WWnhoYjMzV3c?oc=5) (CoinGabbar)
- airdrop · nový projekt · [Variational Updates: VAR Airdrop Deadline and EURUSD Swap Launch - CoinGabbar](https://news.google.com/rss/articles/CBMif0FVX3lxTE5BS1BRV3NGam80c3pvM3JvdXc4MlRITV8ycXVGV0xzZWFCMHdHemtIX01PLTgyckhMaGtNamYzZkpEUG96UEo2VmhWd2drS1Q5UzdNTUNCQ0l0Q18xSXVaWXIxbnRCLVo5YjFBOGN4WVVXdnZyWEE3R0FVV0NoRDg?oc=5) (CoinGabbar)
- airdrop · nový projekt · [Orbaic Christmas Airdrop Set for Dec 25, Rules Not Yet Shared - CoinGabbar](https://news.google.com/rss/articles/CBMijgFBVV95cUxQZkpaRnZjdE1rWGtnekFtaTh6TnBYTFZhcENiaktxMndwbTN4c18zd2dhSHhIQnpmVnFNaDFUaDVnZzUyYTNSUld1bFZ6bkhQOWNLVWZORUN1YTlRYTdxQTN2MkwycTFFdE93bnV2cUJSMEp1aHp0VkpDXzBLMnNxdncxWjk3WlI5Q2loM3pR?oc=5) (CoinGabbar)
- unlock · STRK · [Starknet Stumbles Mid-Rally. Can Its 213% Monthly Gain Survive the Unlock? - BeInCrypto](https://news.google.com/rss/articles/CBMidEFVX3lxTE1hbHRxU3Byd09lYkJ5Q2gtblpZQVowS3h4WmdSRU5MRjJfZkMwUU5JVHVaYjVaSk9YZXJXOTBwVjNnenhKbDJiN1dKZm4tR2x1d01ab3QtMmlfamotZGROU1VxbmVZblNfNWNHdUYwRjdmUlEz?oc=5) (BeInCrypto)
- airdrop · ONDO · [Ondo Perps opens Season 1 airdrop claims with pre-IPO OpenAI exposure - Crypto Briefing](https://news.google.com/rss/articles/CBMie0FVX3lxTE1TQTVhZFJZUFBVZ2pGSUV6Mkd6U1hEaWFKNmM2OERIMk5NQWtaTzRUM1Q1SDk1eG9VLVVsdzZuNEU4Zk1UNllldWtwNWR5V3pjTkRFc1RKVEprTURNMXF6SUlYNFhhWkcwQ29zVUxOaVA4RHQ1NGtYUGEwNA?oc=5) (Crypto Briefing)
- unlock · nový projekt · [Weekly Token Unlocks: $82.28M Supply Wave Puts ADI Under the Spotlight - CoinGabbar](https://news.google.com/rss/articles/CBMidkFVX3lxTFBEZDBZbjhKUk1yOVhrYTJhYkY2MWVZMlFqbWJ6akJocnBoOW9Lb2tLa2JtY2tvQjhoRUhZdnRtQUxpazI1bVFwa3BTdDVKMUZobXVHc1BsQi14RjVrMDV3LVRnMnRDS05NTlZsV2VzRjNjd081dUE?oc=5) (CoinGabbar)
- unlock · nový projekt · [M climbs around 20.5% after bullish reversal follows token unlock volatility - Traders Union](https://news.google.com/rss/articles/CBMiogFBVV95cUxQNnJiREhocGxhelhNQndwUWEtdW9hX2tLYTdQb19wbWFPZ2thZFFyUF8zVU9LOXpQLU9fS2V1aUNncnNRVno3ODk2al9va0kwMmZ1VWFuQThJQVlybXQ5SlBMcmJUeE1rU0hKYmNDdXY5N1lLU3FBM3ZKa2JqM045NW83N2p0X1FMdTRxQl9xdEpJSlM1WWtfaW9TblRfVDBxWXc?oc=5) (Traders Union)
- unlock · RAIN · [Weekly token unlocks: $319 million scheduled, led by ADI and RAIN - www.tokenpost.com](https://news.google.com/rss/articles/CBMiWkFVX3lxTFB6RllUNzVLVmVtR24yX0JnSTJGRUpMX1IyQmwyWW5yRG54MS03enQ3RDdIcDdwMVozMkFtSlI2T1lHTzkxV3A4Zk1GbVVRWXZ6TFhjRUIyVTdhdw?oc=5) (www.tokenpost.com)

## Supply (150 největších mincí)

Plně v oběhu (≥ 99 % max. supply): QNT, OKB, PEPE, SKY, NEXO, 币安人生, ETHFI, VET, APEPE, BEAM, BONK, NFT, KOGE

Nejvíc tokenů teprve přijde (v oběhu < 60 % max. supply): BTW 7 %, PI 11 %, CAP 16 %, STABLE 18 %, PEARL 19 %, SENT 21 %, M 23 %, HYPE 24 %, KITE 24 %, LIT 25 %, UB 25 %, BP 25 %, WLFI 27 %, PIEVERSE 27 %, WBT 30 %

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
- Google News: airdropy: ok (34)
- Google News: unlocky: ok (9)
- Google News: partnerství: ok (40)
- Google News: listingy: ok (40)
- Reddit r/CryptoCurrency: chyba: HTTPError
- Reddit r/CryptoMarkets: chyba: HTTPError
- Reddit r/altcoin: chyba: HTTPError

Nejde o finanční poradenství.
