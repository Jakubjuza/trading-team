# 🔭 Lovec talentů – o čem se mluví, unlocky a supply

Aktualizováno 2026-12-05T10:24:38+00:00 · zdroje 13/17 · Agentown: Draft City (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8). Kód `research/scout.py`, AI část agent `talent-scout`.

Je to popis a seznam kandidátů ke sledování, ne vstupní signál. Pravidlo kandidáta „o čem se mluví“ (předem): ≥ 5 zmínek za 24 h z ≥ 3 zdrojů a ≥ 3× víc než průměr 7 dní. Každý kandidát se měří po 7 a 30 dnech proti BTC; měřítkem je náhodná mince z top 100.

## Úspěšnost kandidátů (proti BTC)

| druh | kandidátů | 7 d: změřeno | 7 d: lepší než BTC | 7 d: Ø proti BTC | 30 d: změřeno | 30 d: úspěšnost | 30 d: Ø |
|---|---:|---:|---:|---:|---:|---:|---:|
| 📣 o čem se mluví | 0 | 0 | – % | – | 0 | – % | – |
| 🔥 CoinGecko trending | 7 | 0 | – % | – | 0 | – % | – |
| 🤖 kandidáti AI lovce | 8 | 0 | – % | – | 0 | – % | – |
| 🐒 náhodná kontrola | 3 | 0 | – % | – | 0 | – % | – |

Pod 30 změřenými kandidáty je to malý vzorek – nic z toho neplatí jako ověřené.

## O čem se mluví (24 h)

| mince | zmínek 24 h | obvykle/den | × | zdrojů | témata | 24 h |
|---|---:|---:|---:|---:|---|---:|
| 📣 BTC (Bitcoin) | 76 | 16,0 | 4,8 | 15 | upgrade, etf, hack | – |
| ETH (Ethereum) | 4 | 2,0 | 2,0 | 4 | upgrade | – |
| ADA (Cardano) | 2 | 0,3 | 4,0 | 2 | partnership | – |
| CRV (Curve DAO) | 2 | 0,0 | 4,0 | 2 | – | – |
| XRP (XRP) | 2 | 0,7 | 2,8 | 2 | upgrade | – |
| SOL (Solana) | 2 | 1,3 | 1,6 | 2 | etf | – |
| SOSO (SoSoValue) | 1 | 0,3 | 2,0 | 1 | – | – |
| BGB (Bitget Token) | 1 | 0,1 | 2,0 | 1 | – | – |
| STABLE (​​Stable) | 1 | 0,4 | 2,0 | 1 | listing | – |
| O (o1.exchange) | 1 | 0,0 | 2,0 | 1 | – | – |
| CRO (Cronos) | 1 | 0,0 | 2,0 | 1 | unlock | – |
| NIGHT (Midnight) | 1 | 0,0 | 2,0 | 1 | – | – |
| ONDO (Ondo) | 1 | 0,0 | 2,0 | 1 | – | – |
| HYPE (Hyperliquid) | 1 | 0,6 | 1,8 | 1 | etf | – |
| ZEC (Zcash) | 1 | 0,7 | 1,4 | 1 | – | – |

## Průzkum AI lovce (2026-12-05)

- **buzz** BTC 2026-12-05: BTC −14 až −17 % za 24 h, minimum ≈ 41,7 tis. $ (Coinbase/Bitstamp), poprvé pod 50 tis. $ od 2024 – [Bitcoin Foundation News – Futures selling fuels bitcoin's 14% drop](https://bitcoinfoundation.org/news/bitcoin/futures-selling-fuels-bitcoins-14-drop-as-flash-crash-breaks-42k/)
- **risk** BTC : Trump Media doplnila 25 M$ na margin call úvěru 200 M$ (Blockchain.com); Metaplanet může prodat ≈ 6 600 BTC – [Bitcoin Foundation News – Futures selling fuels bitcoin's 14% drop](https://bitcoinfoundation.org/news/bitcoin/futures-selling-fuels-bitcoins-14-drop-as-flash-crash-breaks-42k/)
- **buzz** STRK 2026-12-03: STRK +40 % za den: plán kvantově odolného L1, poradcem Nikita Bier; testnet do 45 dní, mainnet Q1 2027 – [Cointelegraph – Nikita Bier joins Starknet as quantum security fears mount](https://cointelegraph.com/news/strk-jumps-starknet-quantum-resistant-l1-nikita-bier)
- **buzz** ALGO 2026-12-03: Kvantově odolné tokeny rostou proti trhu: QRL ≈ +100 % za týden, ALGO intradenně až +32 % – [Bitcoin.com News – Quantum-resistant cryptos explode higher](https://news.bitcoin.com/market-updates/quantum-resistant-cryptos-explode-higher-as-bitcoin-takes-a-beating/)
- **listing** STABLE 2026-12-04: Upbit listoval STABLE (KRW, BTC, USDT) a stablecoiny OUSD a FDUSD – [Crypto Briefing – Upbit lists STABLE, OUSD and FDUSD](https://cryptobriefing.com/upbit-lists-stable-ousd-fdusd-december-4/)
- **unlock** HYPE 2026-12-06: Měsíční unlock pro Core Contributors 6. 12. – velikost se mezi zdroji liší o dva řády – [Tokenomist – Hyperliquid unlock events](https://tokenomist.ai/hyperliquid/unlock-events?event-type=past)
- **unlock** GRAM 2026-12-06: Unlock 36,59 mil. GRAM (≈ 1,26 % oběžné supply, ≈ 27–36 M$) pro TON Believers Fund – [The Industry Spread – TON Believers Fund unlocks 36.59M Gram](https://theindustryspread.com/ton-believers-fund-scheduled-token-unlock/)
- **unlock** PIEVERSE 2026-12-14: Velký unlock 36,19 mil. PIEVERSE (≈ 101 M$, 9,84 % uvolněné supply ≈ 13 % oběžné) – [Tokenomist – Pieverse](https://tokenomist.ai/pieverse)
- **unlock** HBAR 2026-12-31: Unlock HBAR ≈ 199 M$ 31. 12. (jen kalendář, bez počtu tokenů) – [Cryptonews.net – Which tokens are surging despite major December unlocks](https://cryptonews.net/news/altcoins/33831741/)
- **upgrade** STRK : Veřejný testnet do 45 dní od 3. 12. (≈ do 17. 1. 2027), mainnet Q1 2027 – [Cointelegraph – Nikita Bier joins Starknet](https://cointelegraph.com/news/strk-jumps-starknet-quantum-resistant-l1-nikita-bier)
- **risk** Fámy o „prolomení kryptografie“ 2026-12-05: Tvrzení M. Shkreliho o průlomu OpenAI v kryptografii je nepodložené – OpenAI popřelo – [Bitcoin Foundation News – Futures selling fuels bitcoin's 14% drop](https://bitcoinfoundation.org/news/bitcoin/futures-selling-fuels-bitcoins-14-drop-as-flash-crash-breaks-42k/)
- **unlock** ARB 2026-12-16: Unlock ≈ 92,6 mil. ARB pro tým, poradce a investory – [Tokenomist – Arbitrum](https://tokenomist.ai/arbitrum)
- **airdrop** Variational (VAR) : TGE plánováno na Q4 2026, genesis airdrop 32 % supply plně odemčený při startu – [Datawallet – Top crypto airdrops 2026](https://www.datawallet.com/crypto/top-crypto-airdrops)
- **upgrade** ETH 2026-12-15: Glamsterdam na testnetu Hoodi 15. 12.; datum mainnetu zatím není – [FXStreet – Ethereum sets December 15 Glamsterdam testnet launch](https://www.fxstreet.com/cryptocurrencies/news/ethereum-sets-december-15-glamsterdam-testnet-launch-despite-gas-concerns-202611280532)
- **upgrade** ADA : Hard fork Dijkstra odložen na Q1 2027 (Intersect bulletin #44, 27. 11.) – [Cryptonews.net – Cardano sets Dijkstra hard fork for Q1 2027](https://cryptonews.net/news/altcoins/33818226/)
- **risk** Abstract (L2 Igloo / Pudgy Penguins) 2026-12-15: Síť Abstract končí 15. 12.; prostředky ponechané na síti budou nedostupné – [Crypto Briefing – Abstract to shut down on Dec. 15](https://cryptobriefing.com/abstract-ethereum-layer-2-shut-down/)
- **risk** BNB : Hack hot walletu Binance ≈ 6,3 mld. $ (29. 10.), 98 % doplněno; nové spot listingy od 29. 10. stojí – [Cointelegraph – Recap: Binance's record $6.3B hack](https://cointelegraph.com/news/recap-binances-record-63b-hack-unfolded)
- **risk** FLIP : Hack Chainflip ≈ 12,6 mil. $ (kolem 21. 11.) přes validátory – [Halborn – Explained: The Chainflip Hack (November 2026)](https://www.halborn.com/blog/post/explained-the-chainflip-hack-november-2026)
- **risk** Krádeže přes weby a infrastrukturu : Optimizely: podvržený skript na 178 webech měnil adresy peněženek; únos hashrate minerů přes falešnou BGP trasu – [Dealroom – Optimizely flaw used to plant crypto-stealing malware](https://dealroom.co/news/173266-hackers-used-an-optimizely-flaw-to-plant-crypto-stealing-card-skimming-m/)

## 🎟️ Pre-market a pre-IPO × skutečnost

Prémie jen při ověřené stejné jednotce kontraktu, jinak „nesrovnatelné“.

| aktivum | burza | kotace | reference | prémie | stav | po listingu |
|---|---|---|---|---:|---|---|
| Anthropic (ANT) (ipo) | MEXC ANTUSDT Pre-IPO Futures | 100.6 USD za akcii (po rebase 17. 11.) | 83.0 USD za akcii (ipo_price) | +21 % | listováno | Kotace 100,60 $ v 02:50 UTC 19. 11. (před prvním obchodem). Perp zavřel 1. den na 98,33 $ (+18 % nad IPO), ≈ 1 % od uzávěru akcie 97,17 $. Po 7 dnech cenu kontraktu nemám; akcie 24. 11. pod 83 $, 27. 11. uzávěr 91,88 $. |
| Anthropic (ANT) (ipo) | Bybit ANTHROPICUSDT → ANTUSDT Pre-IPO perpetual | 1340.0 USD za 1/1 000 000 000 odhadované tržní kapitalizace (≈ implikovaná valuace v mld. $) | 83.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Nesrovnatelné – jiná jednotka (1 340 = ≈ 1,34 bil. $ valuace, ne cena akcie). Kotaci Bybitu po rebase a po listingu jsem nenašel. |
| Anthropic (ANT) (ipo) | Hyperliquid – trade.xyz xyz:ANT (HIP-3) | 110.48 USD za akcii třídy A | 83.0 USD za akcii (ipo_price) | +33 % | listováno | Kotace 110,48 $ v ≈ 16:44 UTC 19. 11., o 0,91 % pod otevírací cenou akcie 111,50 $. 11. 11. mark 103,93 $ (+33 % nad horní hranici rozpětí 78 $). Cenu kontraktu po 1 a 7 dnech nemám; akcie zavřela 1. den 97,17 $, 27. 11. 91,88 $. |
| SpaceX (SPCX) (ipo) | Hyperliquid SPCX pre-IPO perps | None USD za akcii (podle titulků, specifikaci kontraktu jsem neověřil) | 135.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Média uvádějí perps ≈ 155–183 $ 12. 6. (≈ +15 až +36 % nad IPO); akcie 1. den +19 % (Morningstar). Allium: blízko otevírací ceny; Block Scholes: perps otevření nepředpověděly přesně. Zdroje se rozcházejí. |
| OpenAI (ipo) | Hyperliquid – Entropy io:OAI (HIP-3) | 1214.4 mld. USD plně zředěné valuace (1 214,4 = 1,21 bil. $), ne cena akcie | 852.0 mld. USD valuace (last_round) | +42 % | před listingem | – |

## Titulky o airdropech a unlockech (7 dní, měřeno)

- unlock · nový projekt · [Bittensor slides around 12.5% as heavy selling pressure follows token unlock - Traders Union](https://news.google.com/rss/articles/CBMioAFBVV95cUxOdFNSOFJRcUFsU3B4cURFTGZKV2YwWFI0aFhsX2U4amVUekxGaWtENm00STllb2o3Y3VyaTZJNzNBQVBZSmhObVRTVHlHbVBPdHpoMzlRNzdZUEc3aFZYYmMtT3QzSldzRzR2NWNzYmVVdUVxd1diM3RTdXItQ3RfVFhaQzNvLXlOZmk4VHhHSlE0Ukw0ME5vRHdMMlZhWFIz?oc=5) (Traders Union)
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

## Supply (150 největších mincí)

Plně v oběhu (≥ 99 % max. supply): QNT, OKB, PEPE, SKY, NEXO, 币安人生, ETHFI, VET, APEPE, BEAM, NFT, KOGE, BONK

Nejvíc tokenů teprve přijde (v oběhu < 60 % max. supply): BTW 10 %, PI 11 %, STABLE 18 %, PEARL 19 %, SENT 21 %, M 23 %, HYPE 24 %, KITE 24 %, LIT 25 %, UB 25 %, BP 25 %, WLFI 27 %, PIEVERSE 27 %, TRUMP 29 %, WBT 30 %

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
