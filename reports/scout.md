# 🔭 Lovec talentů – o čem se mluví, unlocky a supply

Aktualizováno 2026-12-04T21:00:42+00:00 · zdroje 13/17 · Agentown: Draft City (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8). Kód `research/scout.py`, AI část agent `talent-scout`.

Je to popis a seznam kandidátů ke sledování, ne vstupní signál. Pravidlo kandidáta „o čem se mluví“ (předem): ≥ 5 zmínek za 24 h z ≥ 3 zdrojů a ≥ 3× víc než průměr 7 dní. Každý kandidát se měří po 7 a 30 dnech proti BTC; měřítkem je náhodná mince z top 100.

## Úspěšnost kandidátů (proti BTC)

| druh | kandidátů | 7 d: změřeno | 7 d: lepší než BTC | 7 d: Ø proti BTC | 30 d: změřeno | 30 d: úspěšnost | 30 d: Ø |
|---|---:|---:|---:|---:|---:|---:|---:|
| 📣 o čem se mluví | 0 | 0 | – % | – | 0 | – % | – |
| 🔥 CoinGecko trending | 6 | 0 | – % | – | 0 | – % | – |
| 🤖 kandidáti AI lovce | 6 | 0 | – % | – | 0 | – % | – |
| 🐒 náhodná kontrola | 2 | 0 | – % | – | 0 | – % | – |

Pod 30 změřenými kandidáty je to malý vzorek – nic z toho neplatí jako ověřené.

## O čem se mluví (24 h)

| mince | zmínek 24 h | obvykle/den | × | zdrojů | témata | 24 h |
|---|---:|---:|---:|---:|---|---:|
| 📣 BTC (Bitcoin) | 60 | 14,0 | 4,3 | 14 | upgrade, etf | -7,1 % |
| STABLE (​​Stable) | 4 | 0,0 | 8,0 | 4 | listing | +4,5 % |
| STRK (Starknet) | 3 | 0,1 | 6,0 | 3 | – | -11,1 % |
| OUSD (Open USD) | 3 | 0,0 | 6,0 | 3 | listing | +0,1 % |
| ZEC (Zcash) | 2 | 0,4 | 4,0 | 2 | upgrade | +3,8 % |
| CRV (Curve DAO) | 2 | 0,0 | 4,0 | 2 | – | -6,4 % |
| ETH (Ethereum) | 4 | 2,4 | 1,6 | 3 | – | -4,8 % |
| QNT (Quant) | 1 | 0,4 | 2,0 | 1 | – | -7,7 % |
| ADA (Cardano) | 1 | 0,3 | 2,0 | 1 | partnership | -3,4 % |
| SOSO (SoSoValue) | 1 | 0,3 | 2,0 | 1 | – | -6,4 % |
| ALGO (Algorand) | 1 | 0,4 | 2,0 | 1 | – | -4,2 % |
| QRL (Quantum Resistant Ledger) | 1 | 0,0 | 2,0 | 1 | – | -5,9 % |
| O (o1.exchange) | 1 | 0,0 | 2,0 | 1 | – | +8,0 % |
| CRO (Cronos) | 1 | 0,0 | 2,0 | 1 | unlock | -3,5 % |
| SOON (SOON) | 1 | 0,0 | 2,0 | 1 | unlock | -1,5 % |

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

- unlock · CRO · [Cronos: 1.17 Billion CRO Unlock Gives Treasury Access to Reserve Tokens - 17 May 2027 - TradingView](https://news.google.com/rss/articles/CBMi3wFBVV95cUxOM1VBR1VmcTdCenUtYXR3ZDZpR2NTV1RweDZ1RzQ3R3ZZb2poa25mRzJLUGxlR1FFQ1VfeU16SnFfZGs3T295Q1ZjNHJOYjZTNFNiVm9NMEtoMnd5cWhTMWhtZnFZQlZwTVU4NWxmeEhsVk44aG1tM05SZkRNdGVZc3pJVnE5Mm5oUmJXOE8xVHNXd0I0NndzaE5Ec2g5NXJTcVNiQ2Exd1Myb0FxMGgyc09YcnBCemg0S2J1MldoblV4N2tBQUEwbG1yVnkwSVk0b240TWpDLXFnakRwaFZ3?oc=5) (TradingView)
- airdrop · nový projekt · [Qern TGE Explained: Token Distribution, Airdrop and Launch Status - CoinGabbar](https://news.google.com/rss/articles/CBMid0FVX3lxTFBETlNLRF93SHZva2RtbDVwdzJVSmFmUlhsX1RJYjB6ZVpXc2pQOEZ4aU40b21GbjRWNU96NjRDZC1rZ2NhMzNqcXBPLVdKcFVyWXRRN0tmV3hodFU2b1UxTUhXMDJsRGZhSkNOYlhFc2dQbWw1TXY4?oc=5) (CoinGabbar)
- airdrop · nový projekt · [NOCtura Price Prediction: Can TGE Token Unlocks Pressure NOC Price? - CoinGabbar](https://news.google.com/rss/articles/CBMiZEFVX3lxTE1Ed1Q4d0dRbkt3ODNNZ3VQWjBMUUQ1cVE0ZEw3dmpPM3lXenlOcGdwbXZ1bmFFTzhPWTJBMGhxeGZmQlZEU0Z3NDNZcW5BcmFHUnNSNnpSWXBzOXhGV0hMeVQ3YmQ?oc=5) (CoinGabbar)
- unlock · SOON · [SOON: At least 10.83 million tokens come out of vesting - 13 May 2027 - TradingView](https://news.google.com/rss/articles/CBMiygFBVV95cUxNNFJqTHhyc2lTekJKeEFMS0VBTC00Mkd1WEZfMkxBS0tjSUpGdFU2enFyOXNyei1uOXJrWWJSVGctQV9JY1o5MERpcTlTdUY2WUFwdXk2akJoTVNILW8wX3R3ZnhFakdxcUYtN2hCazZHbmUwMVFqYy0yVnZ2T0t2ZWg4MktBMXRkc1RDaHNtVktnNkRjZDliSnRUSm5XU0w3Vm1Ra2NsYXB4VFNaa205aTNXTy1Ma2RLTlJkQmwwYWZWZU84QmFmdHlB?oc=5) (TradingView)
- unlock · nový projekt · [RE: Token unlock frees at least 7.09 million tokens - 18 Aug 2027 - TradingView](https://news.google.com/rss/articles/CBMixAFBVV95cUxQTWxOT1Y2cFNJcDdDTEVtbnpESlVqSHBHRzRHSm84YzZQdWJrVHQ2MlVqbmZ1ZG9VdHRENW9HNzJoNElXU3BmVmliMTJhSVRWT0tEQXdYeFN4MDdnY1hBU21NWmVHdmVxMWc4ZDc2blktb3BndWx5Z1ZjbUs0QW50TEFIMllDcGdjd0RuOUpvYTRleFJpekUwN25ZcWQxRVlEclpobkYyLVFvY0lNVXFmMDU5WTQxNzRaQ002QUR0VS1aWFQw?oc=5) (TradingView)
- airdrop · nový projekt · [Margex Launches $1M Tether Gold (XAUt) Airdrop Campaign Running Through December 18 - TradingView](https://news.google.com/rss/articles/CBMi1wFBVV95cUxOeGZDMWRHUDgybUxjM21sX3pTVHY1T0tWT29ub3RTQno1VXNvTDYyM1ZXS1d1RTVyaWJ4M0IxYi15ZmtTVDBFNktWV2VIZExGZzV1dWxTMGxHVVVlUWNaQWtzZG9wYmtla0stcjl4aGFCTjlSc2JMbDFnTWswYTFrWlBwQUs5QVFJcXRaR0JQYXV3VnZ2dTQwMEtnX2RhYVpaQ0t0cjZMR3hCV09OSHp3V1dMb2F6eGpKZXV2c2JrZGd6ZU5XNE4ycWhDc1JBQkhhYnhGb1VtVQ?oc=5) (TradingView)
- unlock · nový projekt · [Lombard: BARD supply unlock releases up to 22.81 million tokens - Jul 2027 - TradingView](https://news.google.com/rss/articles/CBMi0AFBVV95cUxOTFQxVVRISjljMDJXelhiVVNhMkg1RUZyNjlpTzA1VkZGRmNoV1FuLWZ3QUdXYUFxeXBZTnJPZ0F0Y2VBS3VYckZvY21xcXh4Z1FKYVVoQ1puallmTE9faUM5NUI4blhyaTZNOFZzM1k4bWdzTG5MZEVCSndfTHRuQ2NJdVBhYUdLaGpxMEcyOUJZRll0VVMzMm1hWnlNRUF2M3JrSHBoY2FWZEIxeXRVS1p2OFdETnNENE52cW1iQ3ZvR1YwdXF6aGw5SUhscWJG?oc=5) (TradingView)
- unlock · ZBCN · [Zebec Network: How ZBCN Token Utility Unlocks Card Benefits - CoinGabbar](https://news.google.com/rss/articles/CBMikgFBVV95cUxQemkybDh0cnlzbmt6WUV1M3ZNSXJlM1NxVlk4eVgyd2paYURCc3ZZcGxTRnNzZHcyWmxMeUNFd2pNbW9kaXBWZmh0dWhxTWlkaERybVJoY1dnNDhWM2MtRk1QaEIwd3VyMVFhRnRXb1NoOEtqcW9vTWdkdzBUcl9FSGpYRGJwVmI3YWEwRFBhUk9JZw?oc=5) (CoinGabbar)
- unlock · LIT · [Lighter: Lighter plans to unlock up to 13.89 million LIT - Jul 2027 - TradingView](https://news.google.com/rss/articles/CBMixwFBVV95cUxQOTVES3BtTnFtekU4aElQMmFQVGs2UU5XLUcyMjVwOElsdE9fNW5faDJTWnBYemhuR01aYWFvSGlKRUxMQzhDcENWc0xiRVR4cHNnQVd4RVFoUzUxekpITEZFcEt0WTk0eGpfdXE0OTR5V3dIN0ZYa0pXSGJKR3dLUlNWMUZWNFdJV2xoZGxHQVBSWDd6S2Jlb2pUc1FFQmFtOEpZeml6NFBoOGk4blVoQVdhbXphSWxKUzhueVZzcVlqZThWaXBz?oc=5) (TradingView)
- unlock · ZBCN · [ZBCN Token Utility Expands: What Benefits Will Holders Unlock Next? - CoinGabbar](https://news.google.com/rss/articles/CBMijwFBVV95cUxPQmU3YVZZZm55d0twVHUzT3Rsb3Z0d2hVbGZtam40U2owMDBqSWJRWEV3ai1MNkJBT1ZDTE8yTWFzTkhrSHF3MVprYlRRN3hmMFplOE5SS2doXzN1eFVYWlo2MW02d0ltV3E4UzUteW9NbXdiaXhNc29TeUlwMGtjQUlkQnQ1eDF1YjBwRTA0Zw?oc=5) (CoinGabbar)
- airdrop · nový projekt · [Ozak AI Price Prediction: What Do the Odds Say Before the OZ TGE? - CoinGabbar](https://news.google.com/rss/articles/CBMigAFBVV95cUxQU3prTHBjcTNRSTBkOXpGYzZWVEFLdVVucjhXNmJEaW9IY0Q0WlV0WXBVeG9xN1ZVMFN4R292NnBjXzZ2bUlEWldnSXlGWWxmb25aV0RndlNtcVRKZWNGV1YzdEh2SzZNYVV5cFQ3NmRTa2c0SzBxRmJjRUk1OWhPRQ?oc=5) (CoinGabbar)
- unlock · SOSO · [SoSoValue: Unlocks at least 10.14 million SOSO for the team - Sep 2027 - TradingView](https://news.google.com/rss/articles/CBMiywFBVV95cUxNN21xa2pyeklvUldJM3ZMUTlpRXZZcF9UeDg4dGMzYlRYLXhzNVF0WVVBLTRpMENmTHlqNzJ6UzAwTTlBNmlNUnY5ZXhOdjJ6VnA5elNIaFhYVm5sMFhqNXNkMHpOcGZPUXVxX0sxTnRmeTgtT0gzamVMWVZuMk5BT1hXYTBYWXRsQk1zOV9ZVUxnckNUTXZ6bjJOUGxVTjBaa0ttYm5TSUs5bklvQWN1eTFCM1NTUG8yQUtwQnIwd3hZazk2QkNiZ1NvNA?oc=5) (TradingView)

## Supply (150 největších mincí)

Plně v oběhu (≥ 99 % max. supply): QNT, OKB, PEPE, SKY, NEXO, 币安人生, ETHFI, VET, APEPE, BEAM, NFT, BONK, COMP, KOGE

Nejvíc tokenů teprve přijde (v oběhu < 60 % max. supply): BTW 10 %, PI 11 %, STABLE 18 %, RITUAL 18 %, PEARL 19 %, SENT 21 %, M 23 %, HYPE 24 %, KITE 24 %, LIT 25 %, UB 25 %, WLFI 27 %, PIEVERSE 27 %, TRUMP 29 %, WBT 30 %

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
- Google News: airdropy: ok (32)
- Google News: unlocky: ok (8)
- Google News: partnerství: ok (40)
- Google News: listingy: ok (40)
- Reddit r/CryptoCurrency: chyba: HTTPError
- Reddit r/CryptoMarkets: chyba: HTTPError
- Reddit r/altcoin: chyba: HTTPError

Nejde o finanční poradenství.
