# 🔭 Lovec talentů – o čem se mluví, unlocky a supply

Aktualizováno 2026-12-12T01:40:54+00:00 · zdroje 13/17 · Agentown: Draft City (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8). Kód `research/scout.py`, AI část agent `talent-scout`.

Je to popis a seznam kandidátů ke sledování, ne vstupní signál. Pravidlo kandidáta „o čem se mluví“ (předem): ≥ 5 zmínek za 24 h z ≥ 3 zdrojů a ≥ 3× víc než průměr 7 dní. Každý kandidát se měří po 7 a 30 dnech proti BTC; měřítkem je náhodná mince z top 100.

## Úspěšnost kandidátů (proti BTC)

| druh | kandidátů | 7 d: změřeno | 7 d: lepší než BTC | 7 d: Ø proti BTC | 30 d: změřeno | 30 d: úspěšnost | 30 d: Ø |
|---|---:|---:|---:|---:|---:|---:|---:|
| 📣 o čem se mluví | 5 | 0 | – % | – | 0 | – % | – |
| 🔥 CoinGecko trending | 17 | 6 | 16,7 % | -27,77 % | 0 | – % | – |
| 🤖 kandidáti AI lovce | 21 | 6 | 50,0 % | +28,31 % | 0 | – % | – |
| 🐒 náhodná kontrola | 10 | 2 | 100,0 % | +19,49 % | 0 | – % | – |

Pod 30 změřenými kandidáty je to malý vzorek – nic z toho neplatí jako ověřené.

## O čem se mluví (24 h)

| mince | zmínek 24 h | obvykle/den | × | zdrojů | témata | 24 h |
|---|---:|---:|---:|---:|---|---:|
| PREDICT (Predict.fun) | 3 | 0,0 | 6,0 | 3 | listing, airdrop | – |
| BTC (Bitcoin) | 41 | 55,7 | 0,7 | 13 | etf, hack, lawsuit, upgrade, listing | +0,4 % |
| ZEC (Zcash) | 3 | 1,3 | 2,3 | 3 | upgrade | -4,3 % |
| ETH (Ethereum) | 5 | 8,6 | 0,6 | 5 | upgrade, airdrop | -0,0 % |
| XTZ (Tezos) | 1 | 0,0 | 2,0 | 1 | upgrade | -1,5 % |
| VVV (Venice Token) | 1 | 0,3 | 2,0 | 1 | unlock | -3,4 % |
| RUNE (THORChain) | 1 | 0,0 | 2,0 | 1 | – | -1,8 % |
| GENIUS (Genius) | 1 | 0,0 | 2,0 | 1 | – | -2,2 % |
| WBT (WhiteBIT Coin) | 1 | 0,0 | 2,0 | 1 | – | +0,2 % |
| WLD (Worldcoin) | 1 | 0,0 | 2,0 | 1 | – | -0,5 % |
| VET (VeChain) | 1 | 0,0 | 2,0 | 1 | – | -0,9 % |
| KCS (KuCoin) | 1 | 0,6 | 1,8 | 1 | listing | -5,5 % |
| BNB (BNB) | 1 | 0,7 | 1,4 | 1 | – | +1,0 % |
| ADA (Cardano) | 1 | 0,9 | 1,2 | 1 | hack | -0,1 % |
| ENA (Ethena) | 1 | 0,9 | 1,2 | 1 | partnership | +4,0 % |

## Průzkum AI lovce (2026-12-11)

- **risk** BTC : Fed 9. 12. zvýšil sazby o 0,25 b. na 4,00–4,25 % (12–0); téměř všichni členové čekají v roce 2027 další 2–3 zvýšení – [The Block – Bitcoin, ether walk back gains as Fed raises rates](https://theblock.co/news/markets/2026-12-09-bitcoin-ether-walk-back-gains-fed-raises-rates-despite-trump-demands-cuts-452807)
- **buzz** BTC : Kvantové vyprávění dál hýbe trhem: 83 firem (Coinbase, Ripple, a16z…) se 9. 12. zavázalo k postkvantovým plánům – [The Block – Coinbase, Ripple and 81 crypto firms commit to post-quantum security](https://theblock.co/news/regulation/2026-12-09-coinbase-ripple-81-crypto-firms-commit-post-quantum-security-joint-letter-452800)
- **risk** EVAA : EVAA +80 % za 24 h (CoinGecko trending #3) bez ověřeného důvodu; páka a malý oběh – [CoinDCX – EVAA climbs 145 % in a week while bitcoin falls](https://coindcx.com/blog/news/evaa-climbs-145-in-a-week-while-bitcoin-falls)
- **unlock** BTW 2027-01-02: Velký měsíční unlock ≈ 101,6 mil. BTW (≈ 3,2 % uvolněné supply; při ceně 3,42 $ ≈ 350 M$) pro komunitu a ekosystém – [Tokenomist – Weekly unlock digest 30. 11.–6. 12. 2026 (Bitway)](https://tokenomist.ai/research/weekly-unlock-digest-nov-30-dec-6-2026-bitways-130m-release-follows-its-bithumb-rally-2)
- **upgrade** VVV 2027-01-05: Venice snižuje emise VVV: 2 mil./rok → 1,8 mil. (5. 1.) → 1,5 mil. (5. 2.) → 1 mil. (5. 3. 2027) – [Bankless – Venice to halve VVV emissions to 1M a year by March](https://www.bankless.com/read/news/venice-to-halve-vvv-emissions-to-1m-a-year-by-march)
- **upgrade** ATOM 2026-12-11: Hlasování o snížení emisí ATOM z ≈ 12,8 % na ≈ 10 % končí 11. 12. (UTC) – [Tokenomist – Weekly unlock digest 7.–13. 12. 2026](https://tokenomist.ai/research/weekly-unlock-digest-dec-7-13-2026-bitcoin-breaks-below-45k-2)
- **unlock** IRYS 2026-12-25: Velký unlock ≈ 120,5 mil. IRYS (≈ 6 % oběžné supply, ≈ 2 M$) pro tým a investory – [CoinGabbar – December 2026 token unlocks: selling pressure](https://www.coingabbar.com/en/december-2026-token-unlocks-altcoins-selling-pressure)
- **unlock** FF 2026-12-29: Velký měsíční unlock ≈ 203 mil. FF (≈ 20 M$) 29. 12.; listopadová tranše 210 mil. = ≈ 6 % oběhu – [Infopovod – Token unlocks December 2026](https://infopovod.org/crypto/en/token-unlocks-december-2026/)
- **unlock** MON 2026-12-24: Unlock 992 mil. MON (1,46 % uvolněné supply, ≈ 7,8 M$) pro tým, investory a treasury Category Labs – [Tokenomist – Monad](https://tokenomist.ai/monad)
- **risk** GLMR 2026-12-22: Binance 22. 12. (03:00 UTC) stahuje GLMR, GNS, HEI a MOVR ze spotu – [FX News Group – Binance to delist GLMR, GNS, HEI, MOVR](https://fxnewsgroup.com/forex-news/cryptocurrency/binance-to-delist-glmr-gns-hei-movr/)
- **upgrade** ETH 2026-12-15: Glamsterdam: testnet Hoodi 15. 12. (19:12 UTC), mainnet předběžně 26. 1. 2027 – [Bankless – Jan. 26 for Glamsterdam mainnet](https://www.bankless.com/read/news/ethereum-devs-pencil-in-jan-26th-for-glamsterdam-mainnet)
- **upgrade** POL 2026-12-14: Hard fork Salvador 14. 12. (blok 99 034 200, ≈ 14:00 UTC): vrácení 70,49 mil. POL z adres útočníků – [ChainCatcher – Polygon postpones Salvador](https://www.chaincatcher.com/en/article/2311179)
- **upgrade** SOL 2027-03-31: Cíl: postkvantová ochrana aktiv na mainnetu do 31. 3. 2027 (plán Anza z 3. 12.) – [crypto.news – Solana targets March 31](https://crypto.news/solana-post-quantum-asset-protection-march-2027/)
- **airdrop** ONDO 2026-12-28: Ondo Perps: nárok na odměny sezóny 1 do 28. 12. 13:30 UTC, výplata 7. 1. 2027 – [Crypto Briefing – Ondo Perps Season 1](https://cryptobriefing.com/ondo-perps-season-1-airdrop-openai-exposure/)
- **etf** HYPE : Fidelity 4. 12. podala S-1 na spotové ETF Hyperliquid (HYPE) a NEAR (FNEA), burza Nasdaq – [The Block – Fidelity files for NEAR and Hyperliquid ETFs](https://www.theblock.co/news/regulation/2026-12-04-wall-street-giant-fidelity-files-for-near-and-hyperliquid-etfs-450740)
- **upgrade** XRP : Test na AlphaNetu: 6 validátorů vyměnilo klíče za provozu; živá síť beze změny – [CoinDesk – XRP Ledger tests quantum-safe security](https://www.coindesk.com/tech/2026/12/07/xrp-ledger-tests-quantum-safe-security-without-restarting-its-network)
- **unlock** UB 2026-12-12: Velký unlock 312,5 mil. UB (5,88 % uvolněné supply ≈ 12,5 % oběžné, ≈ 27 M$) – [Tokenomist – Unibase](https://tokenomist.ai/unibase)
- **unlock** M 2026-12-12: Velký unlock 56,11 mil. M (2,03 % uvolněné ≈ 2,4 % oběžné supply, ≈ 28–30 M$) – [Tokenomist – MemeCore](https://tokenomist.ai/memecore)
- **unlock** KAITO 2026-12-20: Unlock 17,6 mil. KAITO (3,43 % uvolněné supply, ≈ 2,8 M$) – [BTC Pulse – Token unlocks December 2026](https://btc-pulse.com/market/token-unlocks-december-2026/)
- **unlock** XPL 2026-12-25: Unlock 227,78 mil. XPL (4,57 % uvolněné supply, ≈ 10 M$) – [BTC Pulse – Token unlocks December 2026](https://btc-pulse.com/market/token-unlocks-december-2026/)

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
| OpenAI (ipo) | tokenizované pre-IPO (Bitget PREOPAI/USDT, Gate OPENAI/USDT) a perpy (Gate, Binance, Bitget, Hyperliquid) | 863.22 USD za tokenizovaný podíl (spot); perpy ≈ 1 274–1 343 $ | 1250 mld. $ valuace (jednání o kole ≈ 30 mld. $, 22. 10. 2026, neuzavřeno) (last_round) | nesrovnatelné | před listingem | – |

## Titulky o airdropech a unlockech (7 dní, měřeno)

- airdrop · nový projekt · [Jumper to Airdrop 50 Million JUMP Tokens to 7,748 Early Users - bloomingbit](https://news.google.com/rss/articles/CBMiVEFVX3lxTE9CdzAzQml0NkVldC0xNWJ6N3FlenhyQUl4R054UkhjbUF3bGpobWtIS2xPMHBINFFoQ3dic05PQnpISXhZaU1WeDJON01TbVRzSTZGWg?oc=5) (bloomingbit)
- airdrop · PREDICT · [Predict.fun opens $PREDICT claims for Season 1 airdrop after November delay - Cryptopolitan](https://news.google.com/rss/articles/CBMic0FVX3lxTE9qVUkyOF9fa0Y3V0liVi1ucEFyLUNEc3E5Y0xDNkVxaTZYTmgwREg5NTgycmZYOFM4eEcxMTFjV2FpalFCSXJ1V2tfLWJOb214b3V3TmR5SGxiYlc2RUVzUlQ4OFdUQ29hNFpOWFhMZ1dTdUk?oc=5) (Cryptopolitan)
- airdrop · nový projekt · [Blazpay TGE 2027: Launch Timeline, BLAZ Unlock and Claim Process - CoinGabbar](https://news.google.com/rss/articles/CBMilwFBVV95cUxNS2FucnIwOXMydUlhaU1WdkFwRVg5SmJWNV9ORk1rR3hRWUl6RmhPR1dUMmlvTmtGamZjVXNXOHRjSnJ2TlVtUkhnck1tSTc2WWNrNXM5THRSYVI1X0xKOUozdGh6VnBsSHJCV0tPRUJuSUV6RDVXbElzdlotbTBxRWFNa2JRUXNfcXphRHFsUEU0U3dxaGtF?oc=5) (CoinGabbar)
- airdrop · ETH · [Biconomy announces $WASTED airdrop promotion for 15-day ethereum lock - Traders Union](https://news.google.com/rss/articles/CBMipwFBVV95cUxQT21mbTV2ck1HQ0ZQRlhpaXNmelVqSGJrdFp5ckVuQUx2ZFJhY3ZEQzZ2STNDdTRHUkxVSFdfa3cydF81cjRqWlRRVEplZDNQWWhxV3RySjFGY01GUVZpNm9iaXljcVI3bi1KLWtRWXd2NGY1VHFvaFBMaWVxa3NkS2VWc1RGU0ZxTG5GWUFDS0VyYV82RWRSTmNUNDZFN0xwckd5ejVDWQ?oc=5) (Traders Union)
- unlock · VVV · [Venice Token to halve emissions – Can VVV crypto hit $40 next? - Cryptonews.net](https://news.google.com/rss/articles/CBMiW0FVX3lxTE45Yi1VdmZ3aDFtSmlvRE9waWRQaHBCamdQdjBYX0ZNa2RpMGVFTTZjSHlmS2VvN1ZYWlM4cmFpSlFUR1cxNExMTlg4Ui0yZ2dnRnZIVWhnMlZ5UVk?oc=5) (Cryptonews.net)
- unlock · VVV · [Venice Token Price Prediction: Can the Emission Cut Lift VVV? - CoinGabbar](https://news.google.com/rss/articles/CBMia0FVX3lxTE9sNmFYMDBGUExlR1JRcW9fcG9qaVNjeTRKTVJxUW5FdXZZOVpSNWJNUFVpM2M3akpIMUZyOHF1WmtZSC1mWTAzbFhqZmVmelo5TWhGalQxUjYwVjdlbTltdXNNVjF2cTNGSGhv?oc=5) (CoinGabbar)
- airdrop · nový projekt · [Predict.fun TGE Set: Binance Alpha Trading and Airdrop, What Next? - CoinGabbar](https://news.google.com/rss/articles/CBMijwFBVV95cUxORmllQlo2MFVJNHlialoyVV9kWFNKUHpYemZDaWluUFUwUlYzYUdoMERtamQ2MTNwUFZtb2kwN3ZwQnMyalU0OURZcUFrMlo0Xy1UTVJJVjNoczNWVnZLek8wYU9XaU1tQWtkQXUzOUtNeHZtSk01bF9QMmZic0RNUWlKM0tXY2FlSi04Tl9ybw?oc=5) (CoinGabbar)
- unlock · ARB · [Arbitrum Price Forecast as the 139.2M ARB Token Unlock Nears - CoinGabbar](https://news.google.com/rss/articles/CBMiY0FVX3lxTE5xMVBXNnpmUWZXbXhhUi16c2o5VTVNdzU4czVRaU50YW12cXVKd1NwVUd3SkVHTm9IRUNDaXFwUk53WUZlQWlTMmdobWcxRFpKN2ljcXlIaHRpZV9rQVNzYTJhYw?oc=5) (CoinGabbar)
- airdrop · nový projekt · [Predict.fun to Hold Dec. 11 TGE, Start Season 1 Airdrop - bloomingbit](https://news.google.com/rss/articles/CBMiVEFVX3lxTE91LV92Qk13ZTBpTkFjdUpuSU1HVVE5Q1RBVEtEMGc1STI3LUtONEpjc21RS1ZQeWpBb2JfT0VhZGt3aGVhYnJ3VEZ4NnFfUTNCWTZTeg?oc=5) (bloomingbit)
- airdrop · nový projekt · [Binance Wallet Sets PREDICT TGE for Dec. 11 at 4 a.m. ET - www.tokenpost.com](https://news.google.com/rss/articles/CBMiWEFVX3lxTE5BVVpoakc4c0UwR2ItbzY2VjVYVFFOc2pORHdfSjlWZDk0cTFRWWJMVGhBRTl6OEpoZkVISDlIZEhaTmt4RGlIZms0Y29ndEp2ZlhEcmFZN2Q?oc=5) (www.tokenpost.com)
- airdrop · nový projekt · [Why Do Crypto Projects Give Away Tokens? Where Launchpool and Airdrop Rewards Come From - MEXC](https://news.google.com/rss/articles/CBMif0FVX3lxTE43Rjh1UGJFdG5yN3l0V3pOczkyVF85RGZwSmt0dlplcUJGaEpyUVlGbVhFTlpWbjJ6SlloaVFzd2FjeWRoZTkwY0tMSklKeXdwamRLUms2Sk1sRHhXdkJ5SHJCZzBXTkVCN0w5QWQyaWdzcWxkY1NPMGtmWEQzUjA?oc=5) (MEXC)
- unlock · VVV · [Venice Token: Final emissions cut lowers annual issuance to 1 million VVV - 05 Mar 2027 - TradingView](https://news.google.com/rss/articles/CBMi4gFBVV95cUxOUDRpUUQwc2M2TFdVMXFNUkN4NWVPUnRZUFZLdWFkUjJrQU9zOE5kaW01UXRINkVZeWZjWElmYzljdjZtdjZBNE9zb3htTThBMkQ3bkVBdTByanFudFNoc2JYMng2TGg1Y3VKX19vSHM5TGItU1RDWGtkR1NWSm9tTmhrUWRsb0FXRzNLMUxIaUM0QjduNGVZX05zS2NEWmlFdGxpWW11SEVlZHlkMmZ4SmtPV1JRVFozdG9BTmwwTk9pMG0zZDdsNXRzWVRMNlhfTHM2dVY4NFNuMTdRX0FpOHRn?oc=5) (TradingView)

## Supply (150 největších mincí)

Plně v oběhu (≥ 99 % max. supply): OKB, QNT, PEPE, SKY, NEXO, 币安人生, ETHFI, VET, APEPE, BEAM, BONK, NFT, KOGE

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
- Google News: airdropy: ok (27)
- Google News: unlocky: ok (4)
- Google News: partnerství: ok (40)
- Google News: listingy: ok (40)
- Reddit r/CryptoCurrency: chyba: HTTPError
- Reddit r/CryptoMarkets: chyba: HTTPError
- Reddit r/altcoin: chyba: HTTPError

Nejde o finanční poradenství.
