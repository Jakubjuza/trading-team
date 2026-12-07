# 🔭 Lovec talentů – o čem se mluví, unlocky a supply

Aktualizováno 2026-12-07T08:37:26+00:00 · zdroje 13/17 · Agentown: Draft City (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8). Kód `research/scout.py`, AI část agent `talent-scout`.

Je to popis a seznam kandidátů ke sledování, ne vstupní signál. Pravidlo kandidáta „o čem se mluví“ (předem): ≥ 5 zmínek za 24 h z ≥ 3 zdrojů a ≥ 3× víc než průměr 7 dní. Každý kandidát se měří po 7 a 30 dnech proti BTC; měřítkem je náhodná mince z top 100.

## Úspěšnost kandidátů (proti BTC)

| druh | kandidátů | 7 d: změřeno | 7 d: lepší než BTC | 7 d: Ø proti BTC | 30 d: změřeno | 30 d: úspěšnost | 30 d: Ø |
|---|---:|---:|---:|---:|---:|---:|---:|
| 📣 o čem se mluví | 2 | 0 | – % | – | 0 | – % | – |
| 🔥 CoinGecko trending | 12 | 4 | 25,0 % | -40,42 % | 0 | – % | – |
| 🤖 kandidáti AI lovce | 14 | 6 | 50,0 % | +28,31 % | 0 | – % | – |
| 🐒 náhodná kontrola | 5 | 1 | 100,0 % | +24,07 % | 0 | – % | – |

Pod 30 změřenými kandidáty je to malý vzorek – nic z toho neplatí jako ověřené.

## O čem se mluví (24 h)

| mince | zmínek 24 h | obvykle/den | × | zdrojů | témata | 24 h |
|---|---:|---:|---:|---:|---|---:|
| 📣 ETH (Ethereum) | 11 | 2,9 | 3,9 | 7 | – | +7,9 % |
| 📣 XRP (XRP) | 5 | 1,6 | 3,2 | 4 | – | +8,0 % |
| BTC (Bitcoin) | 35 | 26,6 | 1,3 | 20 | etf, upgrade | +10,4 % |
| CASH (CASH) | 3 | 0,4 | 6,0 | 3 | – | +0,0 % |
| STRK (Starknet) | 2 | 1,1 | 1,8 | 2 | listing | -6,0 % |
| WLFI (World Liberty Financial) | 1 | 0,1 | 2,0 | 1 | – | +1,5 % |
| ADA (Cardano) | 1 | 0,4 | 2,0 | 1 | – | +7,0 % |
| AAVE (Aave) | 1 | 0,1 | 2,0 | 1 | – | +9,7 % |
| FLR (Flare) | 1 | 0,1 | 2,0 | 1 | – | +5,2 % |
| ONDO (Ondo) | 1 | 0,3 | 2,0 | 1 | – | +5,7 % |
| OKB (OKB) | 1 | 0,3 | 2,0 | 1 | – | +8,1 % |
| BNB (BNB) | 1 | 0,7 | 1,4 | 1 | – | +6,5 % |

## Průzkum AI lovce (2026-12-06)

- **risk** BTC : Trump Media doplnila 25 M$ na margin call úvěru 200 M$ (Blockchain.com); Metaplanet může prodat ≈ 6 600 BTC – [Bitcoin Foundation News – Futures selling fuels bitcoin's 14% drop](https://bitcoinfoundation.org/news/bitcoin/futures-selling-fuels-bitcoins-14-drop-as-flash-crash-breaks-42k/)
- **unlock** HYPE 2026-12-06: Unlock pro Core Contributors dnes 6. 12.: kalendář 9,92 mil. HYPE (≈ 0,99 % max. supply, ≈ 600–650 M$), skutečně odstakováno jen 60 tis. HYPE – [Coinranking – Hyperliquid team unlock December 6: 9.92M HYPE](https://coinranking.com/news/hyperliquids-team-unlock-december-6-9-92-million-hype-0-99)
- **unlock** GRAM 2026-12-06: Unlock 36,59 mil. GRAM (≈ 1,26 % oběžné supply, ≈ 27–36 M$) pro TON Believers Fund – [The Industry Spread – TON Believers Fund unlocks 36.59M Gram](https://theindustryspread.com/ton-believers-fund-scheduled-token-unlock/)
- **unlock** PIEVERSE 2026-12-14: Velký unlock 36,19 mil. PIEVERSE (≈ 101 M$, 9,84 % uvolněné supply ≈ 13 % oběžné) – [Tokenomist – Pieverse](https://tokenomist.ai/pieverse)
- **unlock** HBAR 2026-12-31: Velký unlock 3,83 mld. HBAR (≈ 199 M$, 8,9 % uvolněné supply) 31. 12. – [CoinGabbar – December 2026 token unlocks](https://www.coingabbar.com/en/december-2026-token-unlocks)
- **upgrade** STRK : Veřejný testnet do 45 dní od 3. 12. (≈ do 17. 1. 2027), mainnet Q1 2027 – [Cointelegraph – Nikita Bier joins Starknet](https://cointelegraph.com/news/strk-jumps-starknet-quantum-resistant-l1-nikita-bier)
- **unlock** ARB 2026-12-16: Unlock ≈ 92,6 mil. ARB pro tým, poradce a investory – [Tokenomist – Arbitrum](https://tokenomist.ai/arbitrum)
- **airdrop** Variational (VAR) : TGE plánováno na Q4 2026, genesis airdrop 32 % supply plně odemčený při startu – [Datawallet – Top crypto airdrops 2026](https://www.datawallet.com/crypto/top-crypto-airdrops)
- **upgrade** ETH 2026-12-15: Glamsterdam na testnetu Hoodi 15. 12.; datum mainnetu zatím není – [FXStreet – Ethereum sets December 15 Glamsterdam testnet launch](https://www.fxstreet.com/cryptocurrencies/news/ethereum-sets-december-15-glamsterdam-testnet-launch-despite-gas-concerns-202611280532)
- **upgrade** ADA : Hard fork Dijkstra odložen na Q1 2027 (Intersect bulletin #44, 27. 11.) – [Cryptonews.net – Cardano sets Dijkstra hard fork for Q1 2027](https://cryptonews.net/news/altcoins/33818226/)
- **risk** Abstract (L2 Igloo / Pudgy Penguins) 2026-12-15: Síť Abstract končí 15. 12.; prostředky ponechané na síti budou nedostupné – [Crypto Briefing – Abstract to shut down on Dec. 15](https://cryptobriefing.com/abstract-ethereum-layer-2-shut-down/)
- **risk** BNB : Hack hot walletu Binance ≈ 6,3 mld. $ (29. 10.), 98 % doplněno; spot listingy znovu běží (Monad 2. 12.) – [Cointelegraph – Recap: Binance's record $6.3B hack](https://cointelegraph.com/news/recap-binances-record-63b-hack-unfolded)
- **risk** FLIP : Hack Chainflip ≈ 12,6 mil. $ (kolem 21. 11.) přes validátory – [Halborn – Explained: The Chainflip Hack (November 2026)](https://www.halborn.com/blog/post/explained-the-chainflip-hack-november-2026)
- **risk** Krádeže přes weby a infrastrukturu : Optimizely: podvržený skript na 178 webech měnil adresy peněženek; únos hashrate minerů přes falešnou BGP trasu – [Dealroom – Optimizely flaw used to plant crypto-stealing malware](https://dealroom.co/news/173266-hackers-used-an-optimizely-flaw-to-plant-crypto-stealing-card-skimming-m/)
- **buzz** BTC 2026-12-06: BTC ≈ 43,7 tis. $ (−26 % za 7 dní), sobotní minimum 40 833 $ na Binance; F&G rekordně nízko (CMC 4, Alternative.me 6) – [FinanceFeeds – Bitcoin price $43,728, down 26% in a week](https://financefeeds.com/bitcoin-price-43728-sunday-down-26-percent-week-quantum-fears-bull-50000-bear-40833/)
- **buzz** CKB 2026-12-06: CKB +78 až +95 % za 24 h, CoinGecko trending #6; Upbit 5. 12. varování kvůli skoku objemu – [CoinMarketCap – Nervos Network latest updates](https://coinmarketcap.com/cmc-ai/nervos-network/latest-updates)
- **unlock** STRK 2026-12-15: Měsíční unlock 127 mil. STRK (≈ 1,7 % oběžné supply) pro rané přispěvatele a investory – [CoinStats – Starknet STRK: the November 15 unlock…](https://coinstats.app/news/73db637485e7687c404d58bfc067c5a6877f239009c1555541c867263479ede4_Starknet-STRK-the-November-15-unlock-weighs-seven-times-more-than-Octobers/)
- **unlock** CRO 2026-12-16: Velký unlock 1,17 mld. CRO (≈ 2,25–2,33 % oběhu, ≈ 46 M$) ze Strategic Reserve – [CoinStats – December 2026 token unlocks](https://coinstats.app/news/264c6a34b3aa820927df5f865649292d7c9858f11662b758672513bd03136401_December-2026-Token-Unlocks-Which-Altcoins-Face-Selling-Pressure/)
- **unlock** ZRO 2026-12-20: Unlock ≥ 23,28 mil. ZRO (≈ 25 M$, „asi 3 %“) pro partnery a přispěvatele – [CoinStats – December 2026 token unlocks](https://coinstats.app/news/264c6a34b3aa820927df5f865649292d7c9858f11662b758672513bd03136401_December-2026-Token-Unlocks-Which-Altcoins-Face-Selling-Pressure/)
- **unlock** SUI 2027-01-01: Unlock ≈ 13,65 mil. SUI (≈ 0,33 % oběhu) – rané přispěvatele a stake subsidies – [Coinranking – SUI December vesting unlock](https://coinranking.com/news/suis-december-vesting-unlock-releases-about-14-million-sui)

## 🎟️ Pre-market a pre-IPO × skutečnost

Prémie jen při ověřené stejné jednotce kontraktu, jinak „nesrovnatelné“.

| aktivum | burza | kotace | reference | prémie | stav | po listingu |
|---|---|---|---|---:|---|---|
| Anthropic (ANT) (ipo) | MEXC ANTUSDT Pre-IPO Futures | 100.6 USD za akcii (po rebase 17. 11.) | 83.0 USD za akcii (ipo_price) | +21 % | listováno | Kotace 100,60 $ v 02:50 UTC 19. 11. (před prvním obchodem). Perp zavřel 1. den na 98,33 $ (+18 % nad IPO), ≈ 1 % od uzávěru akcie 97,17 $. Po 7 dnech cenu kontraktu nemám; akcie 24. 11. pod 83 $, 27. 11. uzávěr 91,88 $. |
| Anthropic (ANT) (ipo) | Bybit ANTHROPICUSDT → ANTUSDT Pre-IPO perpetual | 1340.0 USD za 1/1 000 000 000 odhadované tržní kapitalizace (≈ implikovaná valuace v mld. $) | 83.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Nesrovnatelné – jiná jednotka (1 340 = ≈ 1,34 bil. $ valuace, ne cena akcie). Kotaci Bybitu po rebase a po listingu jsem nenašel. |
| Anthropic (ANT) (ipo) | Hyperliquid – trade.xyz xyz:ANT (HIP-3) | 110.48 USD za akcii třídy A | 83.0 USD za akcii (ipo_price) | +33 % | listováno | Kotace 110,48 $ v ≈ 16:44 UTC 19. 11., o 0,91 % pod otevírací cenou akcie 111,50 $. 11. 11. mark 103,93 $ (+33 % nad horní hranici rozpětí 78 $). Cenu kontraktu po 1 a 7 dnech nemám; akcie zavřela 1. den 97,17 $, 27. 11. 91,88 $. |
| SpaceX (SPCX) (ipo) | Hyperliquid SPCX pre-IPO perps | None USD za akcii (podle titulků, specifikaci kontraktu jsem neověřil) | 135.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Média uvádějí perps ≈ 155–183 $ 12. 6. (≈ +15 až +36 % nad IPO); akcie 1. den +19 % (Morningstar). Allium: blízko otevírací ceny; Block Scholes: perps otevření nepředpověděly přesně. Zdroje se rozcházejí. |
| OpenAI (ipo) | Hyperliquid – Entropy io:OAI (HIP-3) | 1214.4 mld. USD plně zředěné valuace (1 214,4 = 1,21 bil. $), ne cena akcie | 1250.0 mld. USD valuace (last_round) | -3 % | před listingem | – |
| Unitree Robotics (688836) (ipo) | Hyperliquid – trade.xyz xyz:UNITREE (HIP-3) | 93.0 USD za akcii (odvozeno: 92–94 $ ≈ 38 mld. $ valuace, Allium) | 22.37 USD za akcii (150,80 CNY) (ipo_price) | +316 % | listováno | Akcie otevřela na 1 100 CNY (163,12 $, +629 % nad IPO) – o ≈ 75 % výš než pre-market; kontrakt pak ≈ 121 $ (krátce > 140 $). Pre-market tedy výrazně PODCENIL debut. Cenu po 7 dnech nemám. |

## Titulky o airdropech a unlockech (7 dní, měřeno)

- unlock · nový projekt · [Nexus: Team and investor token unlock releases 1,116.67 billion NEX - Jun 2027 - TradingView](https://news.google.com/rss/articles/CBMi1gFBVV95cUxQNW41UDJDZjZOWlF4dm9wRzNnMjVnRFY1Z3V0VElnb3V3dHhfOHJuY3JRY2Y1RDFQZWxWLXM1UTlGVERKWkZ0elJYMXBxSHB3eWltaHBfOUE3SWVMQllyR3B0XzFWRGo5a2IxTTZpZmJTWjhFZThWdjBfVVZfWHB2WVFVRHM4U2FiQXNqTWpSTVZHNFdqX193Sk9OX09lNGhsQi1HU091YUhjLW5BT1JWQ0JLVldEUHZmajJwZW1STlRFRlBocHVuNFQ1dGFZSjFIaFB1WTVn?oc=5) (TradingView)
- unlock · nový projekt · [3 Token Unlocks to Watch in the Second Week of December 2026 - BeInCrypto](https://news.google.com/rss/articles/CBMidEFVX3lxTFBhZ2lnMTFCSWlHYUlIQmRsU3hHeE9TNWVYZ1dMU2llbUJwbkh5eWo1bWJBeUhTNzlpbXg0MHZsYW9oWDZxcXR6R3Vpajk1NDBIVkVkTmZqS3FzaEdSX2Z2OVlZVFA3OFFCSE02X2RYMmR0V3k0?oc=5) (BeInCrypto)
- unlock · nový projekt · [Linea: Up to 480.07 million LINEA unlock under circulation plan - Dec 2026 - TradingView](https://news.google.com/rss/articles/CBMi0AFBVV95cUxQd2l3M29MR05FRUw1YXhMOW92RE5iOVY4SEhlMTZYc05haUVkT01uVzBxMGdvRWMtMDhwMWVHX21udnpWYWhNMjlqb1pQUDdCZlZqZVBPUzhqcDBRSzctc0U4bC00Rl9zTTN3RTdPallTa3YwU3dsT0h6Ulg1bFhYSUlDQ2hUMXg3NFFVeU5RcHh0WmxVa2ZPWHIxdEUzckZ1LTVLVHBQV29lLTZDdkt4YzJwcFVKemNGejlyeXJnMncxZUgtRldzVnVndXU1d3Rr?oc=5) (TradingView)
- unlock · nový projekt · [What are Crypto Token Unlocks and How do They Affect Investors? - Analytics Insight](https://news.google.com/rss/articles/CBMixwFBVV95cUxQa3l1enFaNlFuWVBlQzc4YmMtcGVEVTk5SlFhVldMZnJzcGNhYl9TNzVJUFNDNmhVNUJTMG5JMGNJTUJITnd4MmpHRjAwbFBMdzZQQ1FHaGpoajlOd3YwQURuVThranpvRlRndUdKNFNITEQ1T2hoSTJLTUNLUXlrU1FWcFY3QU5WMXRnVU1IdWpFN0IwYkhuT2t0Z3VlbF9lYmlYWjB5c2NvNnR1ZXI3aVRSZHJneS1HcTZpMHpHLWpSOFYyWk1Z0gHUAUFVX3lxTE1fVXh4bGZma0E1ZTVsaFBHcDJnX0QwNGNvSG9tZlJFNW5lajdNeW1LaDV6RVgzWHhPQkJEVlZGaDd3ek9HR0pXbTIyQnhlMGRxdVB4RnpXd3JQVWtDRlVVVWdKcDZMVUV2TzRDQWtJRjRwNjlQRndQWkhnLVViRzBVTVhzQ1haalBubEFNNG96bTdwbThJZ3Jmd1pyUE41VF9MNVVpVHFMZEstaXhJZ3RHbWY3MUJaRkFtdlhHTU9JeDdLT0hiT3F1YTlsRFpXUlJnbTEt?oc=5) (Analytics Insight)
- unlock · nový projekt · [Six Altcoins in the Quantum Security Spotlight: Token Supply and Unlock Schedules Revealed - Kriptofoni](https://news.google.com/rss/articles/CBMihwFBVV95cUxPWUIyeWd3YmFLbTNpc0otOFhmcTBGWlB4ak56RW4zQjhEYnhzTjRmbWFCQkdsV3VOVml6VGhIZ1QyVnBsWUJybHViVzBwZFpOQ2lEWjdYN0NsTEZpTnptenJ2U3BINVljb0tjbEtrZjlmRVRRVVpKaUFVMklmclpyb0NVbkhaUDQ?oc=5) (Kriptofoni)
- unlock · nový projekt · [Six Crypto Projects to Unlock $69.8 Million in Tokens - Wisevoter](https://news.google.com/rss/articles/CBMifkFVX3lxTFBMR0FJZExrMUZ6S3pNRmtyalNRRmtheEEtVV9JeEN3MThqUHBJUzlFbVB4cHUxdlBtUUl5TzlxeTFaVU1teUpTV2JvM1dNMjlKalBSY3JQYk1aSEg5VDZlZjcwcXZjZ2lsd0xXNmsyREJlby1EdEVVTDR3Y1F1Zw?oc=5) (Wisevoter)
- unlock · ZRO · [LayerZero: ZRO supply unlock releases at least 23.28 million tokens - 20 Dec 2026 - TradingView](https://news.google.com/rss/articles/CBMi2gFBVV95cUxQbTNwLW03emx1WnJfQW4xX3ZHS2lUTHFITHlhcWU5VkhYRHNqT2FpUFh6RUFVcTVVN0lvUndWNXRYODZnbTlMM3dIQkZrWGJKY1YtTVl3R1NjemJmOW1wNndONE1WUWdXdTZiOElPX3VVR2NHdEc3WXZLVkcxTUdyWS15OVhYenBETFVrTlR2eDVSaG91VmlYdk9wOWZEMXFtYkhMb2x5RHNnVXBJdHE2R0JybEZUeklVTDJqbWw4X2o0RW1OMFh3LTV0TnV4LUZ3ektyT2QzODFFQQ?oc=5) (TradingView)
- unlock · nový projekt · [io.net: Unlocks at least 10.08 million IO for investors and team members - 11 Apr 2027 - TradingView](https://news.google.com/rss/articles/CBMi4AFBVV95cUxQaWhPMm1ZQlRoSGp0S3FvekU5bzh4Z05PUlJ2eWlteHE5TGtTVFk4N2VUbGlBc1BIcjNzQ1FuRDJwWTNOT3d4SWR3Um5Xc1ZLYndVT3d3TVd4UHV3U01ORzVHSlRPdF9md2xtcHE1dHpDaWlNVV9va3hUcDg1WExnbjRxSkN6S1Vxa3pQLTYxWlZVTEFzUUFRM1oyNFhObVdwQTdwelRMMFB3anotdFEtQ1Y4ajR6RkFwanR2RWI3Wi1pcThFdDBOVEZEalEtb3VQOVppQTlSME01R3dpY09lUQ?oc=5) (TradingView)
- unlock · nový projekt · [io.net: Unlocks at least 10.08 million IO for investors and team members - 11 Mar 2027 - TradingView](https://news.google.com/rss/articles/CBMi4AFBVV95cUxQT1hPTVo4RFNSTS1GLUdzUzZoLTNVNnNQY2VZcUhpamdYSGhKSEdNWmNQWTJHd3did3dOX1dIcXR2QmNRWjNSSFdEOWh0MEh3VHI0b0dWVnEwQTFXUnlFQlNBZUZ4aU9VVFZLcHFYdTVBUlhDWmdYaGVQdkF3R0VFRUgwRDhxY3llTVd0bWViWDFjczJYM1FpSHVlcXpzbFhTQzBpUWQ4N0pJdTZQaGF6TjE2NmpyRVhqZ0I5TkNXcldRSU1KdzljcjB0RDRaUG9QMlZ3cUVPRk12ckxDLXNSWQ?oc=5) (TradingView)
- unlock · nový projekt · [io.net: Unlocks at least 10.08 million IO for investors and team members - 11 Feb 2027 - TradingView](https://news.google.com/rss/articles/CBMi4AFBVV95cUxQUUtRdVY5LWJfM0ZOcmdxOXhrQmU2Und6SmRRSnZyLTdaelczdzNtbzRNajhYNkhkMkRxUHcyX05FTXhyZkw1RlFLUHBnYVZZUk9TNW44dEJjUXhnMTNIQ1EtaTBfNlFFNmliaGNKdUd0ZkFSajc4d2FpSDZ4MERzSWZCdS1tNXRnZXRRM0NkSmlOekw1ajdpQlFkenVlSGtyOTBpU0J2UEdObHpIb0dNeTQ2ZFhTUXhONGtaY1Q3S3VSQ253enlZYkhsNElHUGVkNFNETFM0MTRla1Yzd2ZYdQ?oc=5) (TradingView)
- airdrop · nový projekt · [Crypto Airdrops in 2027: Big Projects Still Without a Token - CoinGabbar](https://news.google.com/rss/articles/CBMiY0FVX3lxTE1vZzNCbFB3dTQxQVJjdElKZXR0OXlaQ0VtajRvNkdaYXZ3bjZYV19QbEJMU3lNQjhrYndFN2EwNXBXSHZramdZUXhCOXVaVzRoRmx5ZC0zQ2Y2WU9sNmUteGtxUQ?oc=5) (CoinGabbar)
- unlock · nový projekt · [Bittensor slides around 12.5% as heavy selling pressure follows token unlock - Traders Union](https://news.google.com/rss/articles/CBMioAFBVV95cUxOdFNSOFJRcUFsU3B4cURFTGZKV2YwWFI0aFhsX2U4amVUekxGaWtENm00STllb2o3Y3VyaTZJNzNBQVBZSmhObVRTVHlHbVBPdHpoMzlRNzdZUEc3aFZYYmMtT3QzSldzRzR2NWNzYmVVdUVxd1diM3RTdXItQ3RfVFhaQzNvLXlOZmk4VHhHSlE0Ukw0ME5vRHdMMlZhWFIz?oc=5) (Traders Union)

## Supply (150 největších mincí)

Plně v oběhu (≥ 99 % max. supply): QNT, OKB, PEPE, SKY, NEXO, 币安人生, ETHFI, VET, APEPE, BEAM, BONK, NFT, KOGE

Nejvíc tokenů teprve přijde (v oběhu < 60 % max. supply): BTW 7 %, PI 11 %, STABLE 18 %, PEARL 19 %, SENT 21 %, M 23 %, HYPE 24 %, KITE 24 %, LIT 25 %, UB 25 %, BP 25 %, WLFI 27 %, PIEVERSE 27 %, WBT 30 %, TRUMP 30 %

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
- Google News: airdropy: ok (11)
- Google News: unlocky: ok (10)
- Google News: partnerství: ok (40)
- Google News: listingy: ok (36)
- Reddit r/CryptoCurrency: chyba: HTTPError
- Reddit r/CryptoMarkets: chyba: HTTPError
- Reddit r/altcoin: chyba: HTTPError

Nejde o finanční poradenství.
