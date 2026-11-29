# 🔭 Lovec talentů – o čem se mluví, unlocky a supply

Aktualizováno 2026-11-29T19:00:55+00:00 · zdroje 14/17 · Agentown: Draft City (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8). Kód `research/scout.py`, AI část agent `talent-scout`.

Je to popis a seznam kandidátů ke sledování, ne vstupní signál. Pravidlo kandidáta „o čem se mluví“ (předem): ≥ 5 zmínek za 24 h z ≥ 3 zdrojů a ≥ 3× víc než průměr 7 dní. Každý kandidát se měří po 7 a 30 dnech proti BTC; měřítkem je náhodná mince z top 100.

## Úspěšnost kandidátů (proti BTC)

| druh | kandidátů | 7 d: změřeno | 7 d: lepší než BTC | 7 d: Ø proti BTC | 30 d: změřeno | 30 d: úspěšnost | 30 d: Ø |
|---|---:|---:|---:|---:|---:|---:|---:|
| 📣 o čem se mluví | 0 | 0 | – % | – | 0 | – % | – |
| 🔥 CoinGecko trending | 4 | 0 | – % | – | 0 | – % | – |
| 🤖 kandidáti AI lovce | 6 | 0 | – % | – | 0 | – % | – |
| 🐒 náhodná kontrola | 1 | 0 | – % | – | 0 | – % | – |

Pod 30 změřenými kandidáty je to malý vzorek – nic z toho neplatí jako ověřené.

## O čem se mluví (24 h)

| mince | zmínek 24 h | obvykle/den | × | zdrojů | témata | 24 h |
|---|---:|---:|---:|---:|---|---:|
| BTC (Bitcoin) | 21 | 7,9 | 2,7 | 13 | etf | – |
| BNB (BNB) | 3 | 0,1 | 6,0 | 3 | partnership, hack | – |
| WLFI (World Liberty Financial) | 3 | 0,6 | 5,2 | 3 | – | – |
| XRP (XRP) | 2 | 0,3 | 4,0 | 2 | – | – |
| SOL (Solana) | 2 | 0,4 | 4,0 | 2 | – | – |
| SOSO (SoSoValue) | 2 | 0,0 | 4,0 | 1 | unlock | – |
| ETH (Ethereum) | 2 | 1,0 | 2,0 | 2 | etf | – |
| HYPE (Hyperliquid) | 1 | 0,4 | 2,0 | 1 | etf | – |
| ZEC (Zcash) | 1 | 0,1 | 2,0 | 1 | – | – |
| LINK (Chainlink) | 1 | 0,1 | 2,0 | 1 | – | – |
| CAKE (PancakeSwap) | 1 | 0,0 | 2,0 | 1 | – | – |
| HBAR (Hedera) | 1 | 0,0 | 2,0 | 1 | – | – |
| AVAX (Avalanche) | 1 | 0,0 | 2,0 | 1 | – | – |
| XLM (Stellar) | 1 | 0,0 | 2,0 | 1 | – | – |
| ATOM (Cosmos Hub) | 1 | 0,0 | 2,0 | 1 | – | – |

## Průzkum AI lovce (2026-11-29)

- **unlock** BTW 2026-12-02: Velký unlock ≈ 101,6 mil. BTW (≈ 132–136 M$) pro Community a Ecosystem – [Tokenomist – Bitway](https://tokenomist.ai/bitway)
- **unlock** XRP 2026-12-01: Escrow uvolní 1 mld. XRP (poslední měsíční uvolnění roku 2026) – [Finbold – Ripple prepares for 2026's last 1 billion XRP](https://finbold.com/ripple-prepares-for-2026s-last-1-billion-xrp-dump/)
- **unlock** ARB 2026-12-16: Unlock ≈ 92,6 mil. ARB pro tým, poradce a investory – [Tokenomist – Arbitrum](https://tokenomist.ai/arbitrum)
- **unlock** ENA 2026-12-02: Unlock ≈ 111 mil. ENA (≈ 29 M$) pro Foundation; měsíční unlocky investorů skončily – [Tokenomist – Ethena](https://tokenomist.ai/ethena?cumulative=true)
- **unlock** GRAM 2026-12-06: Cliff unlock pro TON Believers Fund (≈ 36,6 mil. GRAM podle týdenního přehledu) – [Tokenomist – The Open Network](https://tokenomist.ai/the-open-network)
- **unlock** SUI 2026-12-01: Malý unlock 12,97 mil. SUI (0,31 % uvolněné supply, ≈ 8,7 M$) – [Tokenomist – Sui](https://tokenomist.ai/sui)
- **airdrop** Variational (VAR) : TGE plánováno na Q4 2026, genesis airdrop 32 % supply plně odemčený při startu – [Datawallet – Top crypto airdrops 2026](https://www.datawallet.com/crypto/top-crypto-airdrops)
- **buzz** NIGHT : NIGHT +159 % na šestiměsíční maximum, +33 % za 5 dní – [CoinGape – NIGHT surges 159 %](https://coingape.com/cardanoss-night-surges-159-to-0-048-highest-in-six-months-after-post-hack-crash/)
- **buzz** PIEVERSE : Pieverse +69 % za týden, od říjnového signálu přes +400 %; známky vyčerpání – [BeInCrypto – Top 3 altcoins final week of November 2026](https://beincrypto.com/top-altcoins-final-week-november-2026/)
- **buzz** BTC : BTC kolem 60,5–61,5 tis. $, altcoiny se odrážejí, ETF odliv 453 M$ za jeden den – [Cointribune – Bitcoin under pressure, altcoins on fire](https://www.cointribune.com/en/bitcoin-altcoins-lead-the-crypto-market-rebound/)
- **upgrade** ETH 2026-12-15: Glamsterdam na testnetu Hoodi 15. 12.; datum mainnetu zatím není – [FXStreet – Ethereum sets December 15 Glamsterdam testnet launch](https://www.fxstreet.com/cryptocurrencies/news/ethereum-sets-december-15-glamsterdam-testnet-launch-despite-gas-concerns-202611280532)
- **upgrade** ADA : Hard fork Dijkstra odložen na Q1 2027 (Intersect bulletin #44, 27. 11.) – [Cryptonews.net – Cardano sets Dijkstra hard fork for Q1 2027](https://cryptonews.net/news/altcoins/33818226/)
- **risk** Abstract (L2 Igloo / Pudgy Penguins) 2026-12-15: Síť Abstract končí 15. 12.; prostředky ponechané na síti budou nedostupné – [Crypto Briefing – Abstract to shut down on Dec. 15](https://cryptobriefing.com/abstract-ethereum-layer-2-shut-down/)
- **risk** BNB : Hack hot walletu Binance ≈ 6,3 mld. $ (29. 10.), 98 % doplněno; nové spot listingy od 29. 10. stojí – [Cointelegraph – Recap: Binance's record $6.3B hack](https://cointelegraph.com/news/recap-binances-record-63b-hack-unfolded)
- **risk** FLIP : Hack Chainflip ≈ 12,6 mil. $ (kolem 21. 11.) přes validátory – [Halborn – Explained: The Chainflip Hack (November 2026)](https://www.halborn.com/blog/post/explained-the-chainflip-hack-november-2026)
- **risk** Krádeže přes weby a infrastrukturu : Optimizely: podvržený skript na 178 webech měnil adresy peněženek; únos hashrate minerů přes falešnou BGP trasu – [Dealroom – Optimizely flaw used to plant crypto-stealing malware](https://dealroom.co/news/173266-hackers-used-an-optimizely-flaw-to-plant-crypto-stealing-card-skimming-m/)
- **premarket** Anthropic – MEXC ANTUSDT pre-IPO 2026-11-19: Pre-IPO perp před otevřením +21 % nad cenou IPO 83 $ (stejná jednotka po rebase) – [Coin Metrics – After the Countdown: How Pre-IPO Perps Priced Anthropic's Debut](https://coinmetrics.substack.com/p/after-the-countdown-how-pre-ipo-perps)
- **premarket** Anthropic – Bybit ANTHROPICUSDT 2026-11-19: Kotace ≈ 1 300–2 000 byla implikovaná valuace (1/1 mld. kapitalizace), ne cena akcie – [Bybit – New listing OPENAIUSDT and ANTHROPICUSDT Pre-IPO perpetual contracts](https://announcements.bybit.com/en/article/new-listing-openaiusdt-and-anthropicusdt-pre-ipo-perpetual-contracts-with-up-to-20x-leverage--art657b4039477f/?category=new_crypto)
- **premarket** Anthropic – Hyperliquid xyz:ANT 2026-11-19: Perp za akcii třídy A těsně před otevřením 110,48 $ (+33 % nad IPO), 0,9 % pod otevírací cenou 111,50 $ – [Cointelegraph – Hyperliquid Anthropic futures vs Nasdaq opening price](https://cointelegraph.com/markets/hyperliquid-anthropic-futures-nasdaq-opening-price)
- **premarket** SpaceX – Hyperliquid SPCX 2026-06-12: Pre-IPO perps ≈ 15–36 % nad cenou IPO 135 $, akcie 1. den +19 % – [KuCoin – SpaceX $135 IPO price sparks 30 % premium on Hyperliquid futures](https://www.kucoin.com/news/flash/spacex-s-135-ipo-price-sparks-30-premium-on-hyperliquid-futures)

## 🎟️ Pre-market a pre-IPO × skutečnost

Prémie jen při ověřené stejné jednotce kontraktu, jinak „nesrovnatelné“.

| aktivum | burza | kotace | reference | prémie | stav | po listingu |
|---|---|---|---|---:|---|---|
| Anthropic (ANT) (ipo) | MEXC ANTUSDT Pre-IPO Futures | 100.6 USD za akcii (po rebase 17. 11.) | 83.0 USD za akcii (ipo_price) | +21 % | listováno | Kotace 100,60 $ v 02:50 UTC 19. 11. (před prvním obchodem). Perp zavřel 1. den na 98,33 $ (+18 % nad IPO), ≈ 1 % od uzávěru akcie 97,17 $. Po 7 dnech cenu kontraktu nemám; akcie 24. 11. pod 83 $, 27. 11. uzávěr 91,88 $. |
| Anthropic (ANT) (ipo) | Bybit ANTHROPICUSDT → ANTUSDT Pre-IPO perpetual | 1340.0 USD za 1/1 000 000 000 odhadované tržní kapitalizace (≈ implikovaná valuace v mld. $) | 83.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Nesrovnatelné – jiná jednotka (1 340 = ≈ 1,34 bil. $ valuace, ne cena akcie). Kotaci Bybitu po rebase a po listingu jsem nenašel. |
| Anthropic (ANT) (ipo) | Hyperliquid – trade.xyz xyz:ANT (HIP-3) | 110.48 USD za akcii třídy A | 83.0 USD za akcii (ipo_price) | +33 % | listováno | Kotace 110,48 $ v ≈ 16:44 UTC 19. 11., o 0,91 % pod otevírací cenou akcie 111,50 $. 11. 11. mark 103,93 $ (+33 % nad horní hranici rozpětí 78 $). Cenu kontraktu po 1 a 7 dnech nemám; akcie zavřela 1. den 97,17 $, 27. 11. 91,88 $. |
| SpaceX (SPCX) (ipo) | Hyperliquid SPCX pre-IPO perps | None USD za akcii (podle titulků, specifikaci kontraktu jsem neověřil) | 135.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Média uvádějí perps ≈ 155–183 $ 12. 6. (≈ +15 až +36 % nad IPO); akcie 1. den +19 % (Morningstar). Allium: blízko otevírací ceny; Block Scholes: perps otevření nepředpověděly přesně. Zdroje se rozcházejí. |
| OpenAI (ipo) | Bybit OPENAIUSDT / MEXC Pre-IPO perpetual | None nevím (pravděpodobně báze 1 mld. akcií jako u ANTHROPICUSDT – neověřeno) | 852000000000.0 USD valuace (last_round) | nesrovnatelné | před listingem | – |

## Titulky o airdropech a unlockech (7 dní, měřeno)

- airdrop · nový projekt · [Ozak AI Price Prediction: What Do the Odds Say Before the OZ TGE? - CoinGabbar](https://news.google.com/rss/articles/CBMigAFBVV95cUxQU3prTHBjcTNRSTBkOXpGYzZWVEFLdVVucjhXNmJEaW9IY0Q0WlV0WXBVeG9xN1ZVMFN4R292NnBjXzZ2bUlEWldnSXlGWWxmb25aV0RndlNtcVRKZWNGV1YzdEh2SzZNYVV5cFQ3NmRTa2c0SzBxRmJjRUk1OWhPRQ?oc=5) (CoinGabbar)
- unlock · SOSO · [SoSoValue: Unlocks at least 10.14 million SOSO for the team - Sep 2027 - TradingView](https://news.google.com/rss/articles/CBMiywFBVV95cUxNN21xa2pyeklvUldJM3ZMUTlpRXZZcF9UeDg4dGMzYlRYLXhzNVF0WVVBLTRpMENmTHlqNzJ6UzAwTTlBNmlNUnY5ZXhOdjJ6VnA5elNIaFhYVm5sMFhqNXNkMHpOcGZPUXVxX0sxTnRmeTgtT0gzamVMWVZuMk5BT1hXYTBYWXRsQk1zOV9ZVUxnckNUTXZ6bjJOUGxVTjBaa0ttYm5TSUs5bklvQWN1eTFCM1NTUG8yQUtwQnIwd3hZazk2QkNiZ1NvNA?oc=5) (TradingView)
- unlock · EIGEN · [EigenCloud (prev. EigenLayer): Unlocks at least 36.82 million EIGEN - Aug 2027 - TradingView](https://news.google.com/rss/articles/CBMi0gFBVV95cUxNMVlmRnowbmJvclE1bmtrNlBQNkoxdVlIS1BSQzN6SDFsY2hUaHJuWWRnaWdfZDByS2N3cV9XeHJNN0FZbTJRcDVYeDFVdm5McTR0eXliLUtWYU5OTjAydVhPU2pydE9LMFhYU3RaamczMTJid3ZVaXdlWHJSQllReENIblZqXzEyQkFCUTRkS0ZhYVBleDNrRnVLZ2lQYzE3Z1ZPSjhsckQzSGZuTzNyeGN3Qk90WFk5ZzNtQjFTb21PWVVVLW1WR0d1azNMRGVGRnc?oc=5) (TradingView)
- unlock · SOSO · [SoSoValue: Token unlock releases at least 19.31 million SOSO - Jul 2027 - TradingView](https://news.google.com/rss/articles/CBMizAFBVV95cUxNc3NvZ2VOUktEMnRyNzhzbHMwbzdFTUJ1QzlmdjV6dmlKYTEtWHhaUEhvaUh5ckIyN3U5bVZaNXJXUmR0b2o5dlNtbVRQeXpQTmYtdURPS1pYLWx5bUYzV2w2SG5GSnFleVJaTmgxS0FzdTlpNGd4T1BLLXBQb2JMdTVXa2I0dW40eUx2LXpZZllEem5INjQ3bktzZ1o1dmQ4WnN6MklOOXl0dWlaa2cza2V4NDVWREZwVlNKeG9Lb2F5X3Vwdy1ncThJVEg?oc=5) (TradingView)
- unlock · FF · [Falcon Finance (FF) Declines 3.24% Amid Token Unlock - CoinMarketCap](https://news.google.com/rss/articles/CBMicEFVX3lxTFBiYmJhQVBTWkJ1cHBCbWlBOFdzMlU0Vk1JY1I4MGg3VGhXR19Qcm9aNnNtaUNibFdzSllZYmpIRHhPcmN6Z3F2WUt0Z0ZqRnVzZm14aEQ2cm1OaGJvNVJ5enNUX2NNUXN3MWJmdjAwUi0?oc=5) (CoinMarketCap)
- unlock · ENA · [Ethena Proposes ENA Buybacks and Overhauls Investor Token Unlock Schedule - CoinMarketCap](https://news.google.com/rss/articles/CBMiowFBVV95cUxOeWVRaVl2VlgyRFNRMFJKYmVPaWl2eHJ4anBNLVJ0enBGT2NMcGRSSE9HRkZuV3kzbXRZampuR0VnZTNIa2VYMk5LandxSGlQYXY4bWNyWUdBaWRzMlhlVGxMeHVjWG5CZUpqZ2tjQktoUkFOQThzSE1QZ2ptX0dkYlh0cTJjOWF3cjZwSlA5bVQ1bE5ycmEtVUlzby1Uekk1TGpJ?oc=5) (CoinMarketCap)
- airdrop · nový projekt · [Top 10 Crypto Airdrops in December 2026: Upcoming Airdrops to Watch - CoinGabbar](https://news.google.com/rss/articles/CBMieEFVX3lxTFBnSUM3WW1ESFhUVHVXQ1hJYXRTVUhiS0R4M3JtUlVEd0RYcUFFWVdaZGtWaUhSbEV4TEhjaGh6bFd3cUFiUF9rb2dXUEtWbW5ja3YtVERPRnZSMTFEbEltZjRhSmhuaFR4R0hsN29YNlhCSVNHLWNtWg?oc=5) (CoinGabbar)
- airdrop · nový projekt · [XTEN Airdrop: First Batch Starts November 29 Before Kraken Listing - CoinGabbar](https://news.google.com/rss/articles/CBMihAFBVV95cUxNMm5ZOHhRenh3dTZ2V0lKZ3daMUFzc3RqMDZ2Y2ZxMXMwem0tUVVxWHZxeVBRM2VGXzJrcGltVWUxTWd4MFFlbkZPT0lRbS1JMW1Ndjdncm04ZV9kckdtVnp5UnhEaC1NY0tlYnVNeHVoRW1JSnBFSXdralJhV09tNTNSdzk?oc=5) (CoinGabbar)
- airdrop · nový projekt · [DeNet Airdrop 2026: How to Participate and Earn $WN Rewards - CoinGabbar](https://news.google.com/rss/articles/CBMifEFVX3lxTE1Cby1fd1VWdkVYdU5OTlA4emVqTG9neXpGbmNOYmxRbmo5WlZ2c1AtOXhuU21Ob3p0QmlLX0kwa0VHMW1LdVIxMlJLTUJ3ZHQwdU50aS1DOHRPaEkzcVJqMHY5eXlzbktoUmtVYW9SQno3RG0wSE9xUk00Mnk?oc=5) (CoinGabbar)
- unlock · HYPE · [How to Buy HYPE Before Franklin’s ETF Adds It and the Dec 6 Unlock - CoinGabbar](https://news.google.com/rss/articles/CBMihAFBVV95cUxNbkVlcHhvdjAyTDhMM3JIMDdPWjFvRVFlbDhYLW9QdGNwdXkzNXdEVHBucW1kM0o4WUVvSFdlQ083b0FrZnY4YzJLdjNNSFVRQ3B0TGJQWk1ENGtpdlVJZXozckM2UnhScTFBbmphRTZHVHlWWVV6MUJRTXZwdHR2c2p0ck8?oc=5) (CoinGabbar)
- unlock · WLFI · [WLFI Perpetuals Launch at $0.42 Ahead of September Unlock - CoinMarketCap](https://news.google.com/rss/articles/CBMipgFBVV95cUxPd2ZhTzB2dDh0NUtGYnpzVlE2dDI3NG9RMzNUeFU5TFVYLUs5ZUZqSXFSVTBDUVlNLV9CU3hQLWdNTXpBZUZYUXN6SmdvcUE1X09tY2F6cmhpd1lER1BGRmtYSjlqOXlHdlZVSjZ4Z1hoSTVFcE9pa0ZTSG1KamtSWWl2ZEItZDBYQVl3Nlc0eXYwSzE3RHpqX3BVeDZEbHlEanhxai13?oc=5) (CoinMarketCap)
- unlock · nový projekt · [AI-Powered GTA 6 PC Ports Now Have Multiplayer as Modders Unlock 30 and 60 FPS](https://decrypt.co/384138/ai-powered-gta-6-pc-ports-now-have-multiplayer-as-modders-unlock-30-and-60-fps) (Decrypt)

## Supply (150 největších mincí)

Plně v oběhu (≥ 99 % max. supply): QNT, OKB, PEPE, SKY, NEXO, 币安人生, ETHFI, VET, APEPE, BONK, COMP, NFT, BEAM, KOGE

Nejvíc tokenů teprve přijde (v oběhu < 60 % max. supply): PI 11 %, BTW 15 %, STABLE 18 %, PEARL 19 %, SENT 21 %, M 23 %, HYPE 24 %, KITE 24 %, LIT 25 %, UB 25 %, BP 25 %, PIEVERSE 27 %, TRUMP 29 %, WBT 30 %, WLFI 32 %

## Zdroje

- CoinGecko trhy: ok (228)
- CoinGecko trending: ok (15)
- CoinDesk: ok (25)
- Cointelegraph: ok (30)
- The Block: ok (20)
- Decrypt: ok (36)
- CryptoSlate: ok (10)
- Blockworks: ok (40)
- Bitcoin Magazine: ok (10)
- Google News: altcoiny: ok (40)
- Google News: airdropy: ok (19)
- Google News: unlocky: ok (13)
- Google News: partnerství: ok (30)
- Google News: listingy: ok (26)
- Reddit r/CryptoCurrency: chyba: HTTPError
- Reddit r/CryptoMarkets: chyba: HTTPError
- Reddit r/altcoin: chyba: HTTPError

Nejde o finanční poradenství.
