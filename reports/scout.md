# 🔭 Lovec talentů – o čem se mluví, unlocky a supply

Aktualizováno 2026-12-31T16:32:28+00:00 · zdroje 13/17 · Agentown: Draft City (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8). Kód `research/scout.py`, AI část agent `talent-scout`.

Je to popis a seznam kandidátů ke sledování, ne vstupní signál. Pravidlo kandidáta „o čem se mluví“ (předem): ≥ 5 zmínek za 24 h z ≥ 3 zdrojů a ≥ 3× víc než průměr 7 dní. Každý kandidát se měří po 7 a 30 dnech proti BTC; měřítkem je náhodná mince z top 100.

## Úspěšnost kandidátů (proti BTC)

| druh | kandidátů | 7 d: změřeno | 7 d: lepší než BTC | 7 d: Ø proti BTC | 30 d: změřeno | 30 d: úspěšnost | 30 d: Ø |
|---|---:|---:|---:|---:|---:|---:|---:|
| 📣 o čem se mluví | 11 | 9 | 22,2 % | -3,12 % | 0 | – % | – |
| 🔥 CoinGecko trending | 67 | 50 | 24,0 % | -13,03 % | 4 | 25,0 % | -49,38 % |
| 🤖 kandidáti AI lovce | 51 | 40 | 62,5 % | -3,19 % | 6 | 33,3 % | +5,57 % |
| 🐒 náhodná kontrola | 29 | 22 | 40,9 % | -4,50 % | 1 | 100,0 % | +27,38 % |

Pod 30 změřenými kandidáty je to malý vzorek – nic z toho neplatí jako ověřené.

## O čem se mluví (24 h)

| mince | zmínek 24 h | obvykle/den | × | zdrojů | témata | 24 h |
|---|---:|---:|---:|---:|---|---:|
| TAO (Bittensor) | 3 | 0,4 | 6,0 | 3 | – | +0,4 % |
| BTC (Bitcoin) | 30 | 41,6 | 0,7 | 18 | etf, upgrade, lawsuit | +0,8 % |
| ETH (Ethereum) | 8 | 8,7 | 0,9 | 5 | etf, upgrade | +0,7 % |
| STRK (Starknet) | 2 | 0,7 | 2,8 | 2 | – | +5,9 % |
| ZEC (Zcash) | 4 | 3,7 | 1,1 | 4 | etf | +6,9 % |
| DOGE (Dogecoin) | 2 | 1,4 | 1,4 | 2 | etf | -0,7 % |
| SOL (Solana) | 3 | 4,1 | 0,7 | 2 | etf, hack | -0,9 % |
| BGB (Bitget Token) | 1 | 0,3 | 2,0 | 1 | listing | +0,2 % |
| PEPE (Pepe) | 1 | 0,0 | 2,0 | 1 | – | -2,8 % |
| NIGHT (Midnight) | 1 | 0,1 | 2,0 | 1 | – | -4,5 % |
| BCH (Bitcoin Cash) | 1 | 0,1 | 2,0 | 1 | – | -0,6 % |
| SUI (Sui) | 1 | 0,4 | 2,0 | 1 | – | -2,3 % |
| CRV (Curve DAO) | 1 | 0,1 | 2,0 | 1 | upgrade | -6,8 % |
| VSN (Vision) | 1 | 0,0 | 2,0 | 1 | – | -0,8 % |
| ADA (Cardano) | 1 | 0,6 | 1,8 | 1 | – | -0,1 % |

## Průzkum AI lovce (2026-12-31)

- **risk** BTC : 28. 12. Mt. Gox přesunul ≈ 34 358 BTC (≈ 1,66 mld. $) po šesti měsících klidu na nové adresy (ne burzy); v peněženkách zbývá ≈ 29 BTC – [The Cryptonomist – Mt. Gox transfer moves $1.66B; repayments unconfirmed (28. 12.)](https://en.cryptonomist.ch/2026/12/28/mt-gox-transfer/)
- **risk** Coinbase – vánoční exploit : Coinbase 25. 12.: chyba ve zpracování vkladů, útočník vybral ≈ 81 M$ USDC a ≈ 5 M$ cbBTC (odhad ≈ 85–86 M$) z firemních prostředků – [CryptoSlate – Coinbase suffers $85 million Christmas Day exploit](https://cryptoslate.com/coinbase-suffers-85-million-christmas-day-exploit-as-crypto-thefts-approach-9-billion-in-2026/)
- **buzz** BTC : BTC 31. 12. zpět nad 51 tis. $ (high ≈ 51,6 tis. $, +5 až +7 % za 24 h): likvidace shortů ≈ 343–350 M$ (≈ 83 % ze ≈ 413–425 M$); Matt Corallo 30. 12. upravil postkvantový návrh Waystone – [crypto.news – Why is Bitcoin price rallying, December 31?](https://crypto.news/bitcoin-price-rally-quantum-upgrade-short-liquidations/)
- **buzz** STRK : STRK trending #3, +28 až +30 % za 24 h (31. 12.); nezávazné hlasování o PoW s Bitcoin merged mining pro vlastní L1 schváleno 29. 12. – 94,1 % pro – [Crypto Economy – Starknet community backs Bitcoin merged mining with 94% vote (29. 12.)](https://crypto-economy.com/starknet-community-backs-bitcoin-merged-mining-with-94-vote/)
- **listing** ICNT : Upbit 29. 12. listoval ICNT na trhu KRW (14:30 KST); Bithumb přidal DIA na KRW – [Coinsprobe – Upbit lists ICNT, MAGMA, FRAX; Bithumb adds DIA (29. 12.)](https://coinsprobe.com/korean-exchanges-add-new-tokens-upbit-lists-icnt-magma-frax-bithumb-adds-dia/)
- **risk** TAO : Bittensor 30. 12.: útočník přes chybu v RISC Zero 3.1.0 připojil nové klíče k cizím účtům a vybral ≈ 195–230 tis. TAO (≈ 32–36 M$); řetězec zastaven od 06:22 UTC – [Cryptonews – Bittensor halts chain after 230,000 TAO exploit (30. 12.)](https://cryptonews.com/news/bittensor-tao-exploit-chain-halt-risc-zero/)
- **buzz** ZEC : ZEC CoinGecko trending #1, +11 až +13 % za 24 h na ≈ 1 040–1 050 $ (31. 12.), +46 % za 7 dní; v roce 2026 +28 % (k 23. 12.) proti BTC ≈ −50 % – [Brave New Coin – Crypto winners 2026: HYPE +146 %, NEAR a ZEC proti poklesu (26. 12.)](https://bravenewcoin.com/insights/crypto-winners-2026-hype-surges-146-near-and-zec-defy-market-downturn)
- **unlock** WPAY 2027-01-08: Velký unlock ≈ 169,9 mil. WPAY (≈ 172–174 M$) 8. 1. 2027 – nadace 35 %, insideři 33 %, komunita 32 % – [Tokenomics.com – Wirex Pay (WPAY) unlocks](https://app.tokenomics.com/tokenomics/wirex-pay/unlocks)
- **unlock** FF 2027-01-01: Unlock 203,06 mil. FF (2,03 % celkové supply, ≈ 6,6 M$, 5,4 % tržní hodnoty) – CryptoRank uvádí 1. 1. 2027, jiné kalendáře 29. 12. – [EconoTimes – Top 6 token unlocks 28. 12. – 3. 1. (CryptoRank)](https://econotimes.com/Top-6-Token-Unlocks-of-the-Week-December-28-2026-to-January-3-2027-1790239)
- **unlock** Q 2027-01-02: Velký unlock 242,43 mil. Q (2,42 % celkové supply, ≈ 5,8 M$, 4,7 % tržní hodnoty) 2. 1. 2027 – [EconoTimes – Top 6 token unlocks 28. 12. – 3. 1. (CryptoRank)](https://econotimes.com/Top-6-Token-Unlocks-of-the-Week-December-28-2026-to-January-3-2027-1790239)
- **buzz** VVV : VVV CoinGecko trending #1, nové ATH 37,71 $ (+12 až +15 % za 24 h, +45 % za měsíc); Arthur Hayes od 23. 12. nakupuje – [CoinCodex – Daily Market Update 29. 12. 2026](https://coincodex.com/article/97621/daily-market-update-for-december-29-2026)
- **unlock** VVV 2027-01-27: Unlock 554 tis. VVV (1,12 %, ≈ 20 M$) 27. 1. 2027 – poslední vestingové proudy týmu – [MrNasDog – Token unlocks January 2027](https://mrnasdog.com/token-unlocks/january-2027)
- **buzz** MAGMA : MAGMA 29. 12. listing na Upbitu (trhy BTC a USDT, 19:00 KST) → +250 až +330 % za 24 h; zmínky 28× nad průměrem, CoinGecko trending #2 – [The Crypto Times – MAGMA surges over 250% after Upbit listing (29. 12.)](https://www.cryptotimes.io/2026/12/29/magma-coin-surges-over-250-in-24-hours-following-upbit-listing/)
- **buzz** FRAX : FRAX: 29. 12. listing na Upbitu (BTC a USDT, start posunut na 22:10 KST); od poloviny prosince > +150 % – Frax chystá žádost u OCC o licenci emitenta platebních stablecoinů – [Coinsprobe – Upbit lists ICNT, MAGMA, FRAX (29. 12.)](https://coinsprobe.com/korean-exchanges-add-new-tokens-upbit-lists-icnt-magma-frax-bithumb-adds-dia/)
- **buzz** HOME : HOME 29. 12. +38 % (top gainer CoinCodex) po short squeeze 22. 12. (+117 %, OI +339 % na 64,6 M$) – [CoinCodex – Daily Market Update 29. 12. 2026](https://coincodex.com/article/97621/daily-market-update-for-december-29-2026)
- **buzz** AAVE : Aave DAO schválila až ≈ 39,6 tis. ETH (≈ 63 M$) na vyrovnání špatného dluhu z exploitu Kelp; nový návrh zrychlit odbourání pákové ETH pozice ≈ 477 M$ – [Cointelegraph – Aave approves up to $63M to settle Kelp exploit debt (28. 12.)](https://cointelegraph.com/news/aave-approves-up-to-63m-settle-kelp-exploit-debt-ethereum)
- **upgrade** LDO : Lido zveřejnilo plán postkvantové migrace, hlasování DAO plánováno na leden 2027; Ethereum spustilo postkvantový testnet orb-devnet-1 – [KuCoin – Crypto Daily Market Report 29. 12. 2026](https://www.kucoin.com/news/articles/crypto-daily-market-report-december-29-2026)
- **risk** BTC 2027-01-08: Putin 28. 12. podepsal zákon: neregistrovaná těžba kryptoměn trestným činem od 8. 1. 2027 (nad 3,5 mil. rublů příjmů/škod) – [Gate – Crypto Daily Market Report 29. 12. 2026](https://www.gate.com/news/detail/BTC/gate-crypto-daily-market-report-december-29-2026-26551741)
- **unlock** TRUMP 2027-01-01: Velký unlock TRUMP 1. 1. 2027 (≈ 21 M$, 7,6 % tržní hodnoty) – [KuCoin – 38 altcoinů, 459 M$ unlocků 28. 12. – 3. 1. (27. 12.)](https://www.kucoin.com/news/flash/38-altcoins-to-see-459m-in-token-unlocks-between-december-28-and-january-3)
- **unlock** WLD 2026-12-31: Velký unlock WLD 31. 12. (≈ 22,5 M$, 2,31 % tržní hodnoty) – [KuCoin – 38 altcoinů, 459 M$ unlocků 28. 12. – 3. 1. (27. 12.)](https://www.kucoin.com/news/flash/38-altcoins-to-see-459m-in-token-unlocks-between-december-28-and-january-3)

## 🎟️ Pre-market a pre-IPO × skutečnost

Prémie jen při ověřené stejné jednotce kontraktu, jinak „nesrovnatelné“.

| aktivum | burza | kotace | reference | prémie | stav | po listingu |
|---|---|---|---|---:|---|---|
| DeepSeek (ipo) | Polymarket Perps DEEPSEEK (+ LBank, MEXC; Bybit DEEPSEEKUSDT od 22. 12.) | 334.86 mld. USD plně zředěné valuace (1 $ = 1 mld. $), ne cena akcie | 90.0 mld. USD valuace (soukromé kolo, říjen 2026) (last_round) | +272 % | před listingem | – |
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
| Variational (VAR) (token) | Polymarket – „Variational FDV above … one day after launch“ | None pravděpodobnost (Yes) pro prahy FDV, ne cena tokenu: > 800 M$ 59,5 %, > 1 mld. $ 38 %, > 1,5 mld. $ 13,5 % – implikovaný medián FDV ≈ 0,9 mld. $ | 1.5 mld. USD valuace firmy (Series B 110 M$, 18. 11. 2026) (last_round) | nesrovnatelné | před listingem | – |
| Kalshi (ipo) | Liquid Trading – pre-IPO perpetual | 47.0 implikovaná valuace v mld. USD (jednotka kontraktu v článku neuvedena) | 40.0 mld. USD post-money (Series G, 1 mld. $) (last_round) | nesrovnatelné | před listingem | – |
| Variational (VAR) (token) | Hyperliquid – Paragon para:VAR (HIP-3, pre-launch perp) | 0.8431 USD za token (podle stránky; čas snímku neuveden) | 1.5 mld. USD valuace firmy (Series B, 18. 11. 2026) (last_round) | nesrovnatelné | před listingem | – |

## Titulky o airdropech a unlockech (7 dní, měřeno)

- unlock · nový projekt · [FIGHT: Scheduled unlock releases at least 181.94 million tokens - Jul 2027 - TradingView](https://news.google.com/rss/articles/CBMi0AFBVV95cUxOdEd3QW9iY05JZDZUNUhwcFVNZG8wVGFSZlR4aWJoVjI4c1hDVkRjUFVvOHk5V3ZVNFk4NHFid0REaXFPUFkwYlEyTGRocFRNUFRVeUZCMnVDc2JmQXF2bmJrVlBNOFFGdGQ3VHpnaldXOHZwZHdhZW5rQ2xQNDVJbjN1ek1vR2NCN1hGUWV3cmdUaVBIc2ZSdy1vcEhva1hVTDVYSy1kRmxXZEhkUmllWnNIMk9WSXZ3cmljTTY2TF9ydVBRMFFfZEl2NE5adDYz?oc=5) (TradingView)
- unlock · nový projekt · [FIGHT: Token unlock frees at least 181.94 million tokens - Apr 2027 - TradingView](https://news.google.com/rss/articles/CBMixwFBVV95cUxPSWs4U3N5SzhUN1hJTmxvZ1E5cmpKb3NnZzM4TjNwOWlKSlhEX2kweC1uQUFPQ25XZnhqN09PNG1vUjlTcXlqc0lBU2lHU21GYnAyc1Zid0ZMVVhWenhRXzFEck9JbEdWNDZicmwwV2NJRjdsbEd1ZldPUWhELVVBekNQT1cxT3NELVE1eUE2YUU3LWhKTGI3blEtUXM1elhkRHg4TzdBbGw3bEpkUDNtNWp1WGF2R3NueVNqNWE4Zmk3dWJYRG5j?oc=5) (TradingView)
- airdrop · nový projekt · [Teneo Scam Warning: Are Fake Airdrop Checkers Putting Users at Risk? - CoinGabbar](https://news.google.com/rss/articles/CBMikgFBVV95cUxOX2lvMFgwcDhoeGhpTHN1dXdhRkJDME9heXVTdy1GRnEzekRjdTlGTzJqUjBSMkVlSlpKVkxYVnk4LWtCSFlMYnNhc2UzVFN3Rm5WbDloalJvUkNyVEc0UEV6cW5VR1AxVmpMd08xYXUyOXlLWmJjcGlFamtVSzFSNWhBUE9lSHA3YWVGRlliOXBlQQ?oc=5) (CoinGabbar)
- unlock · nový projekt · [Aria.AI: Token unlock releases 34.17 million ARIA - May 2027 - TradingView](https://news.google.com/rss/articles/CBMivgFBVV95cUxPMk1mZE5NdmEzTjYtTFVjM3hFZ2VaN1M3Z19LNV84OXAyTHFwdUJ1Y05LUkpPV21KbnhQc3B2T2lQTEdZc0d6SFdfZVlvaS1kbmhteEVPY1Yxd2JwdTVwSmwzc21zWGYwTC1LTjcxZWhqdkdocFE4UXZNcVdpbm0wVnc2WExMSEctdENoSTN4MzJkX0FjQmFYRlY1Z2pfbEZtbU9HSGFTa0tNWGpLYkFfWTZMWVRkcnlkM3dnOGp3?oc=5) (TradingView)
- unlock · nový projekt · [RE: At least 16.71 million tokens unlock - 18 Jun 2027 - TradingView](https://news.google.com/rss/articles/CBMitgFBVV95cUxOM3ltU0tZcVRnWXcyVloyaU9HU1FsVTZxZEczbWhHenJrak1QS3E4eVB3cVhwZ3BoVGlHTjBMaWpVWnpXZGMzeTlnejQzVVdPenBTaE1KZm9uYVVvWm54dnZNcy1qWHBPVUJoeVI0dGZYYzdJLVl6eFJJMmRCaWdWRXhfYjRVYnFaeUNyNmlnTWlLakUwODJXUG52T0U2cE1IMnU5V2c3aGE0eGpRQVpVQktSdWVhdw?oc=5) (TradingView)
- airdrop · nový projekt · [Remittix Launches Airdrop Pass: Everything Investors Need to Know About RTX Token Distribution - TechBullion](https://news.google.com/rss/articles/CBMiugFBVV95cUxPdlBTRmpBbWxPalVJZzMzVW5nOEJPX0hBLUtmU3BvZVJ4MkRrVTFSeTlZUU1OTEZTUHFFWGxDZ0JlNXZaaU5neTVheGxGUHJaU2Jyc2ljY1ZxS0YtWmVFcUNFTEw0Nk1NNFh1aExyR2wyeWx2NUoxdkI0YzYyMUthdlJhUDNLZ2ZRQ0lvb3hZemRtZ1EtdU5mR3pySUlncTE2ekMtWHhDVURNNmliR014dzRma00xWm0wa1E?oc=5) (TechBullion)
- airdrop · nový projekt · [Automatic RTX Delivery Becomes an Option for Holders Through the Remittix Airdrop Pass - TechBullion](https://news.google.com/rss/articles/CBMisAFBVV95cUxQUnZwMnpRYzMtMHA0Y2RsbFI0cFdvd3liRjhRTTA2WjA3dnJNaDZvY1RlaWo0Q2dQTUdSc1dpWEJENDBOUHk2Wl9zcThCRzVmcEhmZld2ckNNX2lXejd2eHMxNlhlOWdkVWxkX2Y0bVlyZUVSTFdxazJRbnhFdEFTLWJyLVd3SUhDdTJ0SUg5d1ViTEhDbGVTZDV3QmxCVmEtbmdHVW05Z3FqZ0dteF9BdQ?oc=5) (TechBullion)
- airdrop · nový projekt · [What the $29.99 Remittix Airdrop Pass means for the future RTX distribution process - Crypto News](https://news.google.com/rss/articles/CBMie0FVX3lxTE5UdlB3VE8xNXFXRllTRXRlQS1EUkxSNU0waXc4dy0tUkJJSzRLSmQtNlJmVTNEeEQ1UGVPN2NjNkZXSDhYSkktMFI0dFFvTl9HUUlFVUUtSDYzT2pNMVZQMXpJLTZvMjhkaHNUbzdkVTRTVmh5cDNzZzloMA?oc=5) (Crypto News)
- airdrop · nový projekt · [Remittix Airdrop Pass Goes Live as the PayFi Project Continues to Expand Its Ecosystem - Big News Network.com](https://news.google.com/rss/articles/CBMizAFBVV95cUxPZHVmSzhBa2w0TW9XdFAtNzA0dWZGRjRmRld2NkVpc05LWUlYVWJsVlZXdWo4dkN6blR2YTF2NlNVQm5hTUJNUFFkTWZTX1hxSUNVM0x3bkZWMFJlR3BvalFDR05DSVc2RkJfOGZXSWdjWWtDa0pFLUdmSWNOcDlJWDJaTXl5Y0x2cVpsWHJZV2Fvbl95S1pWQVhiMjhYeDkzbmhiRVZJaHYyd2Q4UWRjdnl3Vm5lWmRpWm9GUGJXS1FBOG5sTUZVeEV6Ylg?oc=5) (Big News Network.com)
- airdrop · nový projekt · [Making Cryptocurrency More Accessible Through the New Remittix Airdrop Pass - FinanceFeeds](https://news.google.com/rss/articles/CBMihAFBVV95cUxQZVVhcTBlaHdmUDN5cXowRnFsMWR1SkVlN2pleUNvVlhiQVBMU0hld1loUnV4SmtBYm11R2QtQzRDQW1wd05qZThjWHJscDRFRnplVUZPMDIwQXlDMmQzMTRYdVNKTTVFYy05Y2RGVFJfTHRpNWRFaXhCd0hCbE52Z09vWTE?oc=5) (FinanceFeeds)
- airdrop · nový projekt · [Remittix Launches $29.99 Airdrop Pass Through Presale Dashboard Ahead of RTX Token Distribution - StreetInsider](https://news.google.com/rss/articles/CBMi7AFBVV95cUxOT056MTY1b21UeElhNUtqQXJtMWlYc2I5Q2hza2hfbHhTV3NmTHFaVk9PRzB2dmNjZ1dGdmNuT21SZmZWY1dtT3g5YUlKbVF0aGZ6RlFrTFBFUjh4Z3JRX2g0Mm5ZWlRyRXVXdndJU25kVFFDeW5WSnJZeWI0QTBzbjlmZXBhMjY5UWEweDBJdkZsWnNfdHdKdUxzT2o3T19QbG9iVmt2M290dnM5bHd6U0ZhVENIa2kwU01uSmFmRkZvSHFCdGlKSnhfYU9zZUkxYkhUTDdNeXBnbmxNT0oySXBlcW93b1BhWFk4eQ?oc=5) (StreetInsider)
- unlock · nový projekt · [Cryptocurrencies at risk in 2027: five coins facing deadlines and unlocks - CryptoTicker.io](https://news.google.com/rss/articles/CBMiaEFVX3lxTFB0YnNObGQ4Tm10OC1mQlZUZkpieTBybkZXal95UjlSVHhHZjVqRVF4Y01WV1dIUk9qVkpIZm5nVk9fTUZwYngwTmlDaFNzZFhuSVkzXzE2cXFWQzlSdEVwWi1uOGt5NG1I?oc=5) (CryptoTicker.io)

## Supply (150 největších mincí)

Plně v oběhu (≥ 99 % max. supply): OKB, QNT, PEPE, 币安人生, NEXO, VET, ETHFI, APEPE, OZO, BEAM, BONK, KOGE, NFT

Nejvíc tokenů teprve přijde (v oběhu < 60 % max. supply): ADI 4 %, BTW 7 %, PI 12 %, STABLE 18 %, MAGMA 19 %, PEARL 20 %, SENT 21 %, M 23 %, HYPE 23 %, BP 25 %, LIT 25 %, WLFI 27 %, PIEVERSE 28 %, WBT 30 %, KITE 30 %

## Zdroje

- CoinGecko trhy: ok (228)
- CoinGecko trending: ok (15)
- CoinDesk: chyba: HTTPError
- Cointelegraph: ok (30)
- The Block: ok (20)
- Decrypt: ok (33)
- CryptoSlate: ok (10)
- Blockworks: ok (40)
- Bitcoin Magazine: ok (10)
- Google News: altcoiny: ok (40)
- Google News: airdropy: ok (23)
- Google News: unlocky: ok (14)
- Google News: partnerství: ok (40)
- Google News: listingy: ok (40)
- Reddit r/CryptoCurrency: chyba: HTTPError
- Reddit r/CryptoMarkets: chyba: HTTPError
- Reddit r/altcoin: chyba: HTTPError

Nejde o finanční poradenství.
