# 🔭 Lovec talentů – o čem se mluví, unlocky a supply

Aktualizováno 2026-12-08T02:20:32+00:00 · zdroje 13/17 · Agentown: Draft City (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8). Kód `research/scout.py`, AI část agent `talent-scout`.

Je to popis a seznam kandidátů ke sledování, ne vstupní signál. Pravidlo kandidáta „o čem se mluví“ (předem): ≥ 5 zmínek za 24 h z ≥ 3 zdrojů a ≥ 3× víc než průměr 7 dní. Každý kandidát se měří po 7 a 30 dnech proti BTC; měřítkem je náhodná mince z top 100.

## Úspěšnost kandidátů (proti BTC)

| druh | kandidátů | 7 d: změřeno | 7 d: lepší než BTC | 7 d: Ø proti BTC | 30 d: změřeno | 30 d: úspěšnost | 30 d: Ø |
|---|---:|---:|---:|---:|---:|---:|---:|
| 📣 o čem se mluví | 3 | 0 | – % | – | 0 | – % | – |
| 🔥 CoinGecko trending | 12 | 4 | 25,0 % | -40,42 % | 0 | – % | – |
| 🤖 kandidáti AI lovce | 16 | 6 | 50,0 % | +28,31 % | 0 | – % | – |
| 🐒 náhodná kontrola | 6 | 1 | 100,0 % | +24,07 % | 0 | – % | – |

Pod 30 změřenými kandidáty je to malý vzorek – nic z toho neplatí jako ověřené.

## O čem se mluví (24 h)

| mince | zmínek 24 h | obvykle/den | × | zdrojů | témata | 24 h |
|---|---:|---:|---:|---:|---|---:|
| 📣 ETH (Ethereum) | 14 | 3,7 | 3,8 | 8 | etf | -1,1 % |
| 📣 XRP (XRP) | 9 | 1,6 | 5,7 | 6 | airdrop | +1,3 % |
| 📣 STRK (Starknet) | 8 | 1,3 | 6,2 | 8 | listing, unlock | +3,7 % |
| BTC (Bitcoin) | 63 | 28,6 | 2,2 | 21 | etf, hack | +0,7 % |
| RAIN (Rain) | 3 | 0,0 | 6,0 | 2 | unlock | -16,4 % |
| ADA (Cardano) | 2 | 0,4 | 4,0 | 2 | airdrop | -0,8 % |
| ONDO (Ondo) | 2 | 0,3 | 4,0 | 2 | airdrop | -3,4 % |
| ZETA (ZetaChain) | 2 | 0,0 | 4,0 | 1 | – | +46,9 % |
| CASH (CASH) | 2 | 0,9 | 2,3 | 2 | – | +0,0 % |
| SOL (Solana) | 2 | 0,9 | 2,3 | 2 | – | -3,5 % |
| XMR (Monero) | 1 | 0,3 | 2,0 | 1 | hack | +7,9 % |
| FLR (Flare) | 1 | 0,1 | 2,0 | 1 | – | +0,1 % |
| NIGHT (Midnight) | 1 | 0,1 | 2,0 | 1 | airdrop | -3,8 % |
| ICP (Internet Computer) | 1 | 0,0 | 2,0 | 1 | – | -1,4 % |
| OP (Optimism) | 1 | 0,0 | 2,0 | 1 | upgrade | -4,2 % |

## Průzkum AI lovce (2026-12-07)

- **risk** ETH 2026-12-07: Ethereum Foundation 6. 12.: křivka BN254 je nově nebezpečná; vybrat prostředky z Tornado Cash – [Ethereum Foundation – A security warning about the BN254 curve](https://blog.ethereum.org/2026/12/06/bn254-security-warning)
- **buzz** BTC 2026-12-07: BTC zpět nad 48 tis. $ (≈ +18,7 % od sobotního minima ≈ 40,9 tis. $); Anthropic a OpenAI tlumí obavy o šifrování – [StockAnalysis – Bitcoin climbs back above $48,000](https://stockanalysis.com/news/bitcoin-rebounds-48000-ai-labs-fears/)
- **buzz** AZTEC 2026-12-07: AZTEC ≈ +62 % za 24 h po poznámce V. Buterina k ochraně před BN254; CoinGecko trending #6 – [KuCoin News – AZTEC surges over 40%](https://www.kucoin.com/news/flash/aztec-surges-over-40-after-vitalik-s-comments-on-bn254-risk-mitigation)
- **listing** STRK 2026-12-07: Upbit přidává STRK/KRW 7. 12. (odhad 16:40 KST = 07:40 UTC), týden před unlockem – [crypto.news – Starknet price doubles, Upbit KRW listing](https://crypto.news/starknet-price-upbit-listing-strk-token-unlock/)
- **listing** SAPIEN 2026-12-07: Upbit 7. 12. listuje SAPIEN (páry BTC a USDT, jen síť Base) – [TokenPost – Upbit plans to list Sapien](https://www.tokenpost.com/news/business/70235)
- **etf** HYPE : Fidelity 4. 12. podala S-1 na spotové ETF Hyperliquid (HYPE) a NEAR (FNEA), burza Nasdaq – [The Block – Fidelity files for NEAR and Hyperliquid ETFs](https://www.theblock.co/news/regulation/2026-12-04-wall-street-giant-fidelity-files-for-near-and-hyperliquid-etfs-450740)
- **upgrade** XRP : Test na AlphaNetu: 6 validátorů vyměnilo klíče za provozu; živá síť beze změny – [CoinDesk – XRP Ledger tests quantum-safe security](https://www.coindesk.com/tech/2026/12/07/xrp-ledger-tests-quantum-safe-security-without-restarting-its-network)
- **unlock** WET 2026-12-09: Velký unlock ≈ 256 mil. WET (52,7 % oběžné supply, ≈ 7,5 M$) 9. 12. – [Wisevoter – Six crypto projects to unlock $69.8M](https://wisevoter.com/world/2026/12/06/crypto-token-unlocks-december-2026)
- **unlock** UB 2026-12-12: Velký unlock 312,5 mil. UB (5,88 % uvolněné supply ≈ 12,5 % oběžné, ≈ 27 M$) – [Tokenomist – Unibase](https://tokenomist.ai/unibase)
- **unlock** M 2026-12-12: Velký unlock 56,11 mil. M (2,03 % uvolněné ≈ 2,4 % oběžné supply, ≈ 28–30 M$) – [Tokenomist – MemeCore](https://tokenomist.ai/memecore)
- **unlock** KAITO 2026-12-20: Unlock 17,6 mil. KAITO (3,43 % uvolněné supply, ≈ 2,8 M$) – [BTC Pulse – Token unlocks December 2026](https://btc-pulse.com/market/token-unlocks-december-2026/)
- **unlock** XPL 2026-12-25: Unlock 227,78 mil. XPL (4,57 % uvolněné supply, ≈ 10 M$) – [BTC Pulse – Token unlocks December 2026](https://btc-pulse.com/market/token-unlocks-december-2026/)
- **unlock** LIT 2026-12-27: Konec ročního zámku týmu a investorů (500 mil. LIT = 50 % supply); ne naráz, lineárně 3 roky – [Tokenomist Research – Lighter December 2026 cliff](https://tokenomist.ai/research/lighter-lit-tokenomics-robinhood-hype-a-real-burn-and-the-december-2026-cliff-2)
- **risk** BTC : Trump Media doplnila 25 M$ na margin call úvěru 200 M$ (Blockchain.com); Metaplanet může prodat ≈ 6 600 BTC – [Bitcoin Foundation News – Futures selling fuels bitcoin's 14% drop](https://bitcoinfoundation.org/news/bitcoin/futures-selling-fuels-bitcoins-14-drop-as-flash-crash-breaks-42k/)
- **unlock** PIEVERSE 2026-12-14: Velký unlock 36,19 mil. PIEVERSE (≈ 101 M$, 9,84 % uvolněné supply ≈ 13 % oběžné) – [Tokenomist – Pieverse](https://tokenomist.ai/pieverse)
- **unlock** HBAR 2026-12-31: Velký unlock 3,83 mld. HBAR (≈ 199 M$, 8,9 % uvolněné supply) 31. 12. – [CoinGabbar – December 2026 token unlocks](https://www.coingabbar.com/en/december-2026-token-unlocks)
- **upgrade** STRK : Veřejný testnet do 45 dní od 3. 12. (≈ do 17. 1. 2027), mainnet Q1 2027 – [Cointelegraph – Nikita Bier joins Starknet](https://cointelegraph.com/news/strk-jumps-starknet-quantum-resistant-l1-nikita-bier)
- **unlock** ARB 2026-12-16: Unlock ≈ 92,6 mil. ARB pro tým, poradce a investory – [Tokenomist – Arbitrum](https://tokenomist.ai/arbitrum)
- **airdrop** Variational (VAR) : TGE plánováno na Q4 2026, genesis airdrop 32 % supply plně odemčený při startu – [crypto.news – Variational opens VAR airdrop registration](https://crypto.news/variational-var-token-airdrop-registration-deadline/)
- **upgrade** ETH 2026-12-15: Glamsterdam na testnetu Hoodi 15. 12.; datum mainnetu zatím není – [FXStreet – Ethereum sets December 15 Glamsterdam testnet launch](https://www.fxstreet.com/cryptocurrencies/news/ethereum-sets-december-15-glamsterdam-testnet-launch-despite-gas-concerns-202611280532)

## 🎟️ Pre-market a pre-IPO × skutečnost

Prémie jen při ověřené stejné jednotce kontraktu, jinak „nesrovnatelné“.

| aktivum | burza | kotace | reference | prémie | stav | po listingu |
|---|---|---|---|---:|---|---|
| Anthropic (ANT) (ipo) | MEXC ANTUSDT Pre-IPO Futures | 100.6 USD za akcii (po rebase 17. 11.) | 83.0 USD za akcii (ipo_price) | +21 % | listováno | Kotace 100,60 $ v 02:50 UTC 19. 11. (před prvním obchodem). Perp zavřel 1. den na 98,33 $ (+18 % nad IPO), ≈ 1 % od uzávěru akcie 97,17 $. Po 7 dnech cenu kontraktu nemám; akcie 24. 11. pod 83 $, 27. 11. uzávěr 91,88 $. |
| Anthropic (ANT) (ipo) | Bybit ANTHROPICUSDT → ANTUSDT Pre-IPO perpetual | 1340.0 USD za 1/1 000 000 000 odhadované tržní kapitalizace (≈ implikovaná valuace v mld. $) | 83.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Nesrovnatelné – jiná jednotka (1 340 = ≈ 1,34 bil. $ valuace, ne cena akcie). Kotaci Bybitu po rebase a po listingu jsem nenašel. |
| Anthropic (ANT) (ipo) | Hyperliquid – trade.xyz xyz:ANT (HIP-3) | 110.48 USD za akcii třídy A | 83.0 USD za akcii (ipo_price) | +33 % | listováno | Kotace 110,48 $ v ≈ 16:44 UTC 19. 11., o 0,91 % pod otevírací cenou akcie 111,50 $. 11. 11. mark 103,93 $ (+33 % nad horní hranici rozpětí 78 $). Cenu kontraktu po 1 a 7 dnech nemám; akcie zavřela 1. den 97,17 $, 27. 11. 91,88 $. |
| SpaceX (SPCX) (ipo) | Hyperliquid SPCX pre-IPO perps | None USD za akcii (podle titulků, specifikaci kontraktu jsem neověřil) | 135.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Média uvádějí perps ≈ 155–183 $ 12. 6. (≈ +15 až +36 % nad IPO); akcie 1. den +19 % (Morningstar). Allium: blízko otevírací ceny; Block Scholes: perps otevření nepředpověděly přesně. Zdroje se rozcházejí. |
| OpenAI (ipo) | Hyperliquid – Entropy io:OAI (HIP-3) | 1253.0 mld. USD plně zředěné valuace (1 253 = 1,25 bil. $), ne cena akcie | 1250.0 mld. USD valuace (last_round) | +0 % | před listingem | – |
| Unitree Robotics (688836) (ipo) | Hyperliquid – trade.xyz xyz:UNITREE (HIP-3) | 93.0 USD za akcii (odvozeno: 92–94 $ ≈ 38 mld. $ valuace, Allium) | 22.37 USD za akcii (150,80 CNY) (ipo_price) | +316 % | listováno | Akcie otevřela na 1 100 CNY (163,12 $, +629 % nad IPO) – o ≈ 75 % výš než pre-market; kontrakt pak ≈ 121 $ (krátce > 140 $). Pre-market tedy výrazně PODCENIL debut. Cenu po 7 dnech nemám. |

## Titulky o airdropech a unlockech (7 dní, měřeno)

- airdrop · ONDO · [Ondo Perps opens Season 1 airdrop claims with pre-IPO OpenAI exposure - Crypto Briefing](https://news.google.com/rss/articles/CBMie0FVX3lxTE1TQTVhZFJZUFBVZ2pGSUV6Mkd6U1hEaWFKNmM2OERIMk5NQWtaTzRUM1Q1SDk1eG9VLVVsdzZuNEU4Zk1UNllldWtwNWR5V3pjTkRFc1RKVEprTURNMXF6SUlYNFhhWkcwQ29zVUxOaVA4RHQ1NGtYUGEwNA?oc=5) (Crypto Briefing)
- unlock · nový projekt · [Weekly Token Unlocks: $82.28M Supply Wave Puts ADI Under the Spotlight - CoinGabbar](https://news.google.com/rss/articles/CBMidkFVX3lxTFBEZDBZbjhKUk1yOVhrYTJhYkY2MWVZMlFqbWJ6akJocnBoOW9Lb2tLa2JtY2tvQjhoRUhZdnRtQUxpazI1bVFwa3BTdDVKMUZobXVHc1BsQi14RjVrMDV3LVRnMnRDS05NTlZsV2VzRjNjd081dUE?oc=5) (CoinGabbar)
- unlock · nový projekt · [M climbs around 20.5% after bullish reversal follows token unlock volatility - Traders Union](https://news.google.com/rss/articles/CBMiogFBVV95cUxQNnJiREhocGxhelhNQndwUWEtdW9hX2tLYTdQb19wbWFPZ2thZFFyUF8zVU9LOXpQLU9fS2V1aUNncnNRVno3ODk2al9va0kwMmZ1VWFuQThJQVlybXQ5SlBMcmJUeE1rU0hKYmNDdXY5N1lLU3FBM3ZKa2JqM045NW83N2p0X1FMdTRxQl9xdEpJSlM1WWtfaW9TblRfVDBxWXc?oc=5) (Traders Union)
- unlock · RAIN · [Weekly token unlocks: $319 million scheduled, led by ADI and RAIN - www.tokenpost.com](https://news.google.com/rss/articles/CBMiWkFVX3lxTFB6RllUNzVLVmVtR24yX0JnSTJGRUpMX1IyQmwyWW5yRG54MS03enQ3RDdIcDdwMVozMkFtSlI2T1lHTzkxV3A4Zk1GbVVRWXZ6TFhjRUIyVTdhdw?oc=5) (www.tokenpost.com)
- airdrop · XRP · [Major Japanese Crypto Exchange Reveals Cardano's NIGHT Airdrop Date for XRP Holders - TradingView](https://news.google.com/rss/articles/CBMi2AFBVV95cUxPanZrUkJGazYtZ1ZyNkRmRVMtdmZNN2dVUDJib3hZOGVzT3h6cjhjTUIzanhvUHZkMHlyOGdTQ3JEN3N0TjhZUWxiT19CWlNNWURIMG1FZEY3Q1d1X1JnTVc0ZmJwcld4M3ZNNjNXZFBJM1FXY3V2UUlxU3h5anF1ZGdUc3diTWRHYW5MenVGUy1acHgySFA4NUx5VGZmaFBmUXc0YWwybWdQWDZEQ3kxc3FZUHhnbW5jd2xwcXl0bnlJcTd5ZW5LVDZMTUEyNXJtVUxLcmhlUTE?oc=5) (TradingView)
- unlock · STRK · [Starknet's STRK Gains 101.8% in a Week as Upbit Schedules Won Trading Ahead of Token Unlock - PrimeXBT](https://news.google.com/rss/articles/CBMiqwFBVV95cUxNbzFsenJicTBXZTdRX1JYazdRU2pKWGp6Q1pqaUhQNjRWWUtTQ2JNRVJrX0RVQ2ptV21GczRsekVUaTh5MXJyLWJwVE1JdE5LNFg0NS1GWC0xX1ZVN0pMcU5iY0ZMWmtGZDZlcjZpU1ZmNnRkT1Z2WE5kT2RBN0JWRHRuWFNLWmhaLWV3eTl5aklRMGpKNE5CMUc0WElVRTNZSmd3eV9UeHNoZHM?oc=5) (PrimeXBT)
- unlock · STRK · [Starknet price doubles in a week as Upbit announces KRW listing ahead of 127M STRK unlock - Crypto News](https://news.google.com/rss/articles/CBMidkFVX3lxTE1yRlMycFNaamV0Wk1VSzBXc3U1eU5JMXFwVGt5R1Q1ZHZpRXNWbzVsWGNpMDViYTlwVllHM3J0TjVSc05ybFItbE80SnhqN0pwRHA4OU0zMG9mZldWNDkzMXFqUzZ1c0ZCa2VqeTd3Q0VJLWtWSXc?oc=5) (Crypto News)
- unlock · nový projekt · [Nexus: Team and investor token unlock releases 1,116.67 billion NEX - Jun 2027 - TradingView](https://news.google.com/rss/articles/CBMi1gFBVV95cUxQNW41UDJDZjZOWlF4dm9wRzNnMjVnRFY1Z3V0VElnb3V3dHhfOHJuY3JRY2Y1RDFQZWxWLXM1UTlGVERKWkZ0elJYMXBxSHB3eWltaHBfOUE3SWVMQllyR3B0XzFWRGo5a2IxTTZpZmJTWjhFZThWdjBfVVZfWHB2WVFVRHM4U2FiQXNqTWpSTVZHNFdqX193Sk9OX09lNGhsQi1HU091YUhjLW5BT1JWQ0JLVldEUHZmajJwZW1STlRFRlBocHVuNFQ1dGFZSjFIaFB1WTVn?oc=5) (TradingView)
- unlock · nový projekt · [3 Token Unlocks to Watch in the Second Week of December 2026 - BeInCrypto](https://news.google.com/rss/articles/CBMidEFVX3lxTFBhZ2lnMTFCSWlHYUlIQmRsU3hHeE9TNWVYZ1dMU2llbUJwbkh5eWo1bWJBeUhTNzlpbXg0MHZsYW9oWDZxcXR6R3Vpajk1NDBIVkVkTmZqS3FzaEdSX2Z2OVlZVFA3OFFCSE02X2RYMmR0V3k0?oc=5) (BeInCrypto)
- unlock · nový projekt · [Linea: Up to 480.07 million LINEA unlock under circulation plan - Dec 2026 - TradingView](https://news.google.com/rss/articles/CBMi0AFBVV95cUxQd2l3M29MR05FRUw1YXhMOW92RE5iOVY4SEhlMTZYc05haUVkT01uVzBxMGdvRWMtMDhwMWVHX21udnpWYWhNMjlqb1pQUDdCZlZqZVBPUzhqcDBRSzctc0U4bC00Rl9zTTN3RTdPallTa3YwU3dsT0h6Ulg1bFhYSUlDQ2hUMXg3NFFVeU5RcHh0WmxVa2ZPWHIxdEUzckZ1LTVLVHBQV29lLTZDdkt4YzJwcFVKemNGejlyeXJnMncxZUgtRldzVnVndXU1d3Rr?oc=5) (TradingView)
- unlock · nový projekt · [What are Crypto Token Unlocks and How do They Affect Investors? - Analytics Insight](https://news.google.com/rss/articles/CBMixwFBVV95cUxQa3l1enFaNlFuWVBlQzc4YmMtcGVEVTk5SlFhVldMZnJzcGNhYl9TNzVJUFNDNmhVNUJTMG5JMGNJTUJITnd4MmpHRjAwbFBMdzZQQ1FHaGpoajlOd3YwQURuVThranpvRlRndUdKNFNITEQ1T2hoSTJLTUNLUXlrU1FWcFY3QU5WMXRnVU1IdWpFN0IwYkhuT2t0Z3VlbF9lYmlYWjB5c2NvNnR1ZXI3aVRSZHJneS1HcTZpMHpHLWpSOFYyWk1Z0gHUAUFVX3lxTE1fVXh4bGZma0E1ZTVsaFBHcDJnX0QwNGNvSG9tZlJFNW5lajdNeW1LaDV6RVgzWHhPQkJEVlZGaDd3ek9HR0pXbTIyQnhlMGRxdVB4RnpXd3JQVWtDRlVVVWdKcDZMVUV2TzRDQWtJRjRwNjlQRndQWkhnLVViRzBVTVhzQ1haalBubEFNNG96bTdwbThJZ3Jmd1pyUE41VF9MNVVpVHFMZEstaXhJZ3RHbWY3MUJaRkFtdlhHTU9JeDdLT0hiT3F1YTlsRFpXUlJnbTEt?oc=5) (Analytics Insight)
- unlock · nový projekt · [Six Altcoins in the Quantum Security Spotlight: Token Supply and Unlock Schedules Revealed - Kriptofoni](https://news.google.com/rss/articles/CBMihwFBVV95cUxPWUIyeWd3YmFLbTNpc0otOFhmcTBGWlB4ak56RW4zQjhEYnhzTjRmbWFCQkdsV3VOVml6VGhIZ1QyVnBsWUJybHViVzBwZFpOQ2lEWjdYN0NsTEZpTnptenJ2U3BINVljb0tjbEtrZjlmRVRRVVpKaUFVMklmclpyb0NVbkhaUDQ?oc=5) (Kriptofoni)

## Supply (150 největších mincí)

Plně v oběhu (≥ 99 % max. supply): QNT, OKB, PEPE, SKY, NEXO, 币安人生, ETHFI, VET, APEPE, BEAM, BONK, NFT, KOGE

Nejvíc tokenů teprve přijde (v oběhu < 60 % max. supply): BTW 7 %, PI 11 %, STABLE 18 %, PEARL 19 %, SENT 21 %, M 23 %, HYPE 24 %, KITE 24 %, LIT 25 %, UB 25 %, BP 25 %, WLFI 27 %, PIEVERSE 27 %, WBT 30 %, TRUMP 30 %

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
- Google News: airdropy: ok (21)
- Google News: unlocky: ok (10)
- Google News: partnerství: ok (40)
- Google News: listingy: ok (40)
- Reddit r/CryptoCurrency: chyba: HTTPError
- Reddit r/CryptoMarkets: chyba: HTTPError
- Reddit r/altcoin: chyba: HTTPError

Nejde o finanční poradenství.
