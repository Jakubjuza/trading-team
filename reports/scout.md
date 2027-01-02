# 🔭 Lovec talentů – o čem se mluví, unlocky a supply

Aktualizováno 2027-01-02T15:32:10+00:00 · zdroje 12/17 · Agentown: Draft City (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8). Kód `research/scout.py`, AI část agent `talent-scout`.

Je to popis a seznam kandidátů ke sledování, ne vstupní signál. Pravidlo kandidáta „o čem se mluví“ (předem): ≥ 5 zmínek za 24 h z ≥ 3 zdrojů a ≥ 3× víc než průměr 7 dní. Každý kandidát se měří po 7 a 30 dnech proti BTC; měřítkem je náhodná mince z top 100.

## Úspěšnost kandidátů (proti BTC)

| druh | kandidátů | 7 d: změřeno | 7 d: lepší než BTC | 7 d: Ø proti BTC | 30 d: změřeno | 30 d: úspěšnost | 30 d: Ø |
|---|---:|---:|---:|---:|---:|---:|---:|
| 📣 o čem se mluví | 11 | 9 | 22,2 % | -3,12 % | 0 | – % | – |
| 🔥 CoinGecko trending | 70 | 56 | 25,0 % | -13,26 % | 4 | 25,0 % | -49,38 % |
| 🤖 kandidáti AI lovce | 54 | 43 | 60,5 % | -3,63 % | 6 | 33,3 % | +5,57 % |
| 🐒 náhodná kontrola | 31 | 24 | 37,5 % | -4,78 % | 1 | 100,0 % | +27,38 % |

Pod 30 změřenými kandidáty je to malý vzorek – nic z toho neplatí jako ověřené.

## O čem se mluví (24 h)

| mince | zmínek 24 h | obvykle/den | × | zdrojů | témata | 24 h |
|---|---:|---:|---:|---:|---|---:|
| DOT (Polkadot) | 2 | 0,0 | 4,0 | 2 | – | -8,3 % |
| BTC (Bitcoin) | 12 | 40,9 | 0,3 | 9 | – | -4,4 % |
| ADA (Cardano) | 1 | 0,4 | 2,0 | 1 | – | -8,5 % |
| BNB (BNB) | 1 | 0,3 | 2,0 | 1 | – | -3,6 % |
| BCH (Bitcoin Cash) | 1 | 0,1 | 2,0 | 1 | – | -3,7 % |
| ARB (Arbitrum) | 1 | 0,0 | 2,0 | 1 | – | -8,6 % |
| SOL (Solana) | 2 | 3,4 | 0,6 | 2 | – | -5,6 % |
| ETH (Ethereum) | 3 | 8,1 | 0,4 | 2 | etf | -6,3 % |
| XRP (XRP) | 2 | 5,1 | 0,4 | 2 | – | -3,9 % |
| MAGMA (Magma Finance) | 1 | 4,1 | 0,2 | 1 | – | +3,9 % |

## Průzkum AI lovce (2027-01-02)

- **unlock** M 2027-01-12: Unlock 56,11 mil. M (1,98 % uvolněné supply, ≈ 24,8 M$) 12. 1. 2027 – komunita, investoři, nadace, core contributors – [Tokenomist – MemeCore unlock events](https://tokenomist.ai/memecore/unlock-events)
- **risk** CC 2027-01-04: 21Shares 4. 1. 2027 končí obchodování šesti ETF v USA vč. Canton Network ETF (TCAN, 6,98 M$) a 2× HYPE/SUI/DOGE; výplata v hotovosti 8. 1. – [The Cryptonomist – Crypto ETF closures (28. 12.)](https://en.cryptonomist.ch/2026/12/28/crypto-etf-closures/)
- **risk** Akciové perpy v USA – soudní příkaz 2027-01-05: Soud SDNY (soudkyně Schofield) 29. 12. předběžně zastavil schválení akciových perpetuals CFTC (Kalshi, Bitnomial, Coinbase); CFTC musí vyhovět do 5. 1. 2027 – [Crypto Briefing – US court blocks stock perpetuals on Kalshi, Coinbase and Bitnomial](https://cryptobriefing.com/us-court-blocks-trading-exchanges/)
- **risk** TUSD 2027-01-06: Binance Loans 6. 1. 2027 10:00 UTC končí s REQ a TUSD jako kolaterálem – otevřené půjčky s nimi zavře bez dalšího upozornění – [U.Today přes TradingView – Binance announces asset delistings in 2027](https://www.tradingview.com/news/u_today:90e2a7a15094b:0-binance-platform-announces-asset-delistings-in-2027-this-stablecoin-affected/)
- **listing** POPCAT : Upbit 31. 12. (15:00 KST) otevřel trhy KRW, BTC a USDT pro USDGO, POPCAT a TURBO – [OneKey – Upbit to list USDGO, POPCAT and TURBO (31. 12.)](https://onekey.so/blog/ecosystem/upbit-to-list-usdgo-popcat-and-turbo-with-krw-btc-and-usdt-pairs-5784165a697f/)
- **buzz** AVNT : AVNT CoinGecko trending #6, +34 % za 24 h (2. 1.); Avantis se přejmenoval na Veranta (ticker AVNT beze změny, bez swapu) – [Reku – Rebranding aset AVNT (30. 12.)](https://reku.id/en/information/rebranding-aset-avnt)
- **risk** BTC : 28. 12. Mt. Gox přesunul ≈ 34 358 BTC (≈ 1,66 mld. $) po šesti měsících klidu na nové adresy (ne burzy); v peněženkách zbývá ≈ 29 BTC – [The Cryptonomist – Mt. Gox transfer moves $1.66B; repayments unconfirmed (28. 12.)](https://en.cryptonomist.ch/2026/12/28/mt-gox-transfer/)
- **risk** Coinbase – vánoční exploit : Coinbase 25. 12.: chyba ve zpracování vkladů, útočník vybral ≈ 81 M$ USDC a ≈ 5 M$ cbBTC (odhad ≈ 85–86 M$) z firemních prostředků – [CryptoSlate – Coinbase suffers $85 million Christmas Day exploit](https://cryptoslate.com/coinbase-suffers-85-million-christmas-day-exploit-as-crypto-thefts-approach-9-billion-in-2026/)
- **buzz** BTC : BTC 1.–2. 1. pod 47 tis. $ (min. ≈ 46,5–46,6 tis. $) po nových úderech USA a Izraele na Írán; likvidace 305–515 M$ (≈ 86 % longy) – [BeInCrypto – US-Israel strikes on Iran wipe out Bitcoin’s New Year recovery (1. 1. 23:36 UTC)](https://beincrypto.com/bitcoin-price-crash-us-israel-iran-strikes-2027/)
- **buzz** STRK : STRK trending #3, +28 až +30 % za 24 h (31. 12.); nezávazné hlasování o PoW s Bitcoin merged mining pro vlastní L1 schváleno 29. 12. – 94,1 % pro – [Crypto Economy – Starknet community backs Bitcoin merged mining with 94% vote (29. 12.)](https://crypto-economy.com/starknet-community-backs-bitcoin-merged-mining-with-94-vote/)
- **listing** ICNT : Upbit 29. 12. listoval ICNT na trhu KRW (14:30 KST); Bithumb přidal DIA na KRW – [Coinsprobe – Upbit lists ICNT, MAGMA, FRAX; Bithumb adds DIA (29. 12.)](https://coinsprobe.com/korean-exchanges-add-new-tokens-upbit-lists-icnt-magma-frax-bithumb-adds-dia/)
- **risk** TAO : Bittensor 30. 12.: exploit při postkvantové migraci klíčů (chyba RISC Zero) – ≈ 229 tis. TAO (≈ 32–39 M$) z pěti účtů; řetězec obnoven, Coinbase TAO znovu obchoduje – [ChainCatcher – OpenTensor Foundation: ≈ 70 000 TAO secured (31. 12.)](https://www.chaincatcher.com/en/article/2316497)
- **buzz** ZEC : ZEC 2. 1. −12 až −13 % na ≈ 889–904 $ v poklesu trhu po úderech na Írán (CoinGecko trending #2); velryba za týden nakoupila ≈ 26,3 M$ ZEC a přes polovinu přesunula do shielded poolu – [Time News – altcoiny po úderech na Írán (ZEC −12 %)](https://time.news/us-israel-strikes-push-bitcoin-below-47-000-liquidations-top/)
- **unlock** WPAY 2027-01-08: Velký unlock ≈ 169,9 mil. WPAY (≈ 172–174 M$) 8. 1. 2027 – nadace 35 %, insideři 33 %, komunita 32 % – [Tokenomics.com – Wirex Pay (WPAY) unlocks](https://app.tokenomics.com/tokenomics/wirex-pay/unlocks)
- **unlock** Q 2027-01-02: Velký unlock 242,43 mil. Q (2,42 % celkové supply, ≈ 5,8 M$, 4,7 % tržní hodnoty) 2. 1. 2027 – [EconoTimes – Top 6 token unlocks 28. 12. – 3. 1. (CryptoRank)](https://econotimes.com/Top-6-Token-Unlocks-of-the-Week-December-28-2026-to-January-3-2027-1790239)
- **buzz** VVV : VVV CoinGecko trending #1, nové ATH 37,71 $ (+12 až +15 % za 24 h, +45 % za měsíc); Arthur Hayes od 23. 12. nakupuje – [CoinCodex – Daily Market Update 29. 12. 2026](https://coincodex.com/article/97621/daily-market-update-for-december-29-2026)
- **unlock** VVV 2027-01-27: Unlock 554 tis. VVV (1,12 %, ≈ 20 M$) 27. 1. 2027 – poslední vestingové proudy týmu – [MrNasDog – Token unlocks January 2027](https://mrnasdog.com/token-unlocks/january-2027)
- **buzz** MAGMA : MAGMA: ATH 7,995 $ 30. 12., pak −50 %+; 1. 1. znovu +41 % na 3,66 $ (+1 582 % za 7 dní, tržní hodnota > 1 mld. $); rezervy MAGMA v hlavním poolu na Sui −99,94 % – [The Crypto Times – MAGMA surges 1,582% as token reserves in Sui pool fall 99.9% (2. 1.)](https://www.cryptotimes.io/2027/01/02/magma-surges-1582-as-token-reserves-in-sui-pool-fall-99-9/)
- **buzz** FRAX : FRAX: 29. 12. listing na Upbitu (BTC a USDT, start posunut na 22:10 KST); od poloviny prosince > +150 % – Frax chystá žádost u OCC o licenci emitenta platebních stablecoinů – [Coinsprobe – Upbit lists ICNT, MAGMA, FRAX (29. 12.)](https://coinsprobe.com/korean-exchanges-add-new-tokens-upbit-lists-icnt-magma-frax-bithumb-adds-dia/)
- **buzz** HOME : HOME 29. 12. +38 % (top gainer CoinCodex) po short squeeze 22. 12. (+117 %, OI +339 % na 64,6 M$) – [CoinCodex – Daily Market Update 29. 12. 2026](https://coincodex.com/article/97621/daily-market-update-for-december-29-2026)

## 🎟️ Pre-market a pre-IPO × skutečnost

Prémie jen při ověřené stejné jednotce kontraktu, jinak „nesrovnatelné“.

| aktivum | burza | kotace | reference | prémie | stav | po listingu |
|---|---|---|---|---:|---|---|
| DeepSeek (ipo) | Polymarket Perps DEEPSEEK (+ LBank, MEXC; Bybit DEEPSEEKUSDT od 22. 12.) | 373.22 mld. USD plně zředěné valuace (1 $ = 1 mld. $), ne cena akcie | 90.0 mld. USD valuace (soukromé kolo, říjen 2026) (last_round) | +315 % | před listingem | – |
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
| Variational (VAR) (token) | Polymarket – „Variational FDV above … one day after launch“ | None pravděpodobnost (Yes) pro prahy FDV, ne cena tokenu: > 500 M$ 86 %, > 800 M$ 54 %, > 1 mld. $ 34 %, > 1,5 mld. $ 12 %, > 2 mld. $ 5 % (2. 1.) – implikovaný medián FDV ≈ 0,8–0,9 mld. $ | 1.5 mld. USD valuace firmy (Series B 110 M$, 18. 11. 2026) (last_round) | nesrovnatelné | před listingem | – |
| Kalshi (ipo) | Liquid Trading – pre-IPO perpetual | 47.0 implikovaná valuace v mld. USD (jednotka kontraktu v článku neuvedena) | 40.0 mld. USD post-money (Series G, 1 mld. $) (last_round) | nesrovnatelné | před listingem | – |
| Variational (VAR) (token) | Hyperliquid – Paragon para:VAR (HIP-3, pre-launch perp) | 0.8431 USD za token (podle stránky; čas snímku neuveden) | 1.5 mld. USD valuace firmy (Series B, 18. 11. 2026) (last_round) | nesrovnatelné | před listingem | – |

## Titulky o airdropech a unlockech (7 dní, měřeno)

- unlock · nový projekt · [Anoma: XAN supply unlock releases up to 208.33 million tokens - Dec 2027 - TradingView](https://news.google.com/rss/articles/CBMizgFBVV95cUxOUHE1YXpmcEozVGZrLVBNNnUtTWxQZUpXd3lDQV81ckRHNTlhQzd0bVVxM2Q0bDRqVTY2NlZFT0Y0MnpjV1NOOVdiOFpoMjZqQjg1cXZVbkNPejVWdW1CbFd5OWo4NXVlVk9zTWlmdjNFMXVkd1FlM1JJSFpfQkxhUGhLWnhTSnlBM3ZvUzJmR0VNQkZLNDBtdTFMNVBlN01GQ1JSVjVGM0N4bHlBYm40MXI3MWlJRUU1WXJZd3dtcktYelJ5Mi1pVTJ3NnVFQQ?oc=5) (TradingView)
- unlock · nový projekt · [Aria.AI: Unlocks 12.92 million ARIA for the community - Dec 2027 - TradingView](https://news.google.com/rss/articles/CBMiwwFBVV95cUxNWUtUS0tDeGtEUWhYM2N0eTFJaFg1dDVsSlNuc0FLQkFaZ3JxdWhNYzl1UkdYNkliVEZZSWdNSjNEM3h6ci0wQlk4aGV3ZkxUZDFBU1FoTFdzY0VtbU5xNGF5VHZjU0RleU05N0ZBUmlRcU9UbmtteVhhTnM5MkpqNnBwZTZBYmJBRkg3ZW91TG1BUVhteklHQ3dKZDA3ZWZkc2RyQ1dWa1p3eVNaTVpyeEdVbnlMbS00OExLVVd1VllybU0?oc=5) (TradingView)
- unlock · nový projekt · [Aria.AI: A monthly unlock frees up 12.92 million ARIA for the community - Oct 2027 - TradingView](https://news.google.com/rss/articles/CBMi2wFBVV95cUxQbVYyWWV6cEsxX3BkZGxvVjRiUHJIRkFMS3RJUEJBSFlXS29EdlFySUxsUWs1RUt2Nlg4RTZSY1JnSXlLV2RfSjY4NERuQXNRaTJOdVRDc0RMS3Q1T2ZOVGhkcVBzeG1JUzJmeENDdU54V0EwaWVaNHBJdWQ3NHZFd0NsWGZqU2JxdUJ0NTRiMjBqTzJWMHZhZUVwSVRfZnY5cTN1NnliQ2F1TjRnQXdrT296amU2cGZscDN0OUlmQjJzMkwwalV1MmtDMDh5MHg1bklFUmlITTNHcFE?oc=5) (TradingView)
- airdrop · nový projekt · [The Remittix Airdrop Pass Offers a Convenient Solution for Holders Unable to Be Online During Distribution - TechBullion](https://news.google.com/rss/articles/CBMiywFBVV95cUxPZU5ybHk1T0t4cmFwZXdoWElTNDlsZnc4Sk1rd1ZZUG9lalFyOHpKRVpEMjJlVjVCYXZIb25RSmRLZ2JtdUs4VXVLbGZqZU4wbnJkcl9TSGx2MDBhVHVjUExLbnJvcWlYcnlpdC1zRHN5MW9lYXVOaVVyNGRRcndvcnVpR0dPSGFCYlJvRC15U3JPMFgxQWtiM3VPb2Z5NW5YU1RQSE9sVTN0bXlVWmVBa21mRDdPdkttQmo0RWFoTzBFQ3NCVmNUV0FNYw?oc=5) (TechBullion)
- unlock · nový projekt · [Aria.AI: Monthly community unlock releases about 12.92 million tokens - Jun 2027 - TradingView](https://news.google.com/rss/articles/CBMi2AFBVV95cUxNS0VtUVByd05VM3JJMkRzclZ1ZGs4UEFkUjQzS2JLTFVQeWxMSG4zR1pzRXhiTnZsYzBMY2NveWEtR0U4Zk53ZGJQNjBKMTY1dE1ybTBFemFrWmVwVlRZYmlxVG5WN2NycmNHQ0NHelVsTko0UDJBMUk0VjRXZkFDUXlQTVdjR1djU2FlUzBlV1dpRUVHWW4zVjlZSFp6NndCVkp2V3l2RHBtNXIxQnVSTm5ydzU3bUh2WEo1T0FFZ1hlaTVsakFVMVlvekN4c2ZOOWxVUzFKa2g?oc=5) (TradingView)
- unlock · nový projekt · [Aria.AI: Community unlock releases about 12.92 million tokens - Jul 2027 - TradingView](https://news.google.com/rss/articles/CBMizgFBVV95cUxQckNwajFNaVZ4OTktUmhBZ1Y3N1I1VHhFZTdOeEI3eGY4dnRnVGMybk9oWU5zaXhlNDRwdlZCeUZvVjJtdGdEcl9CWk1wQ210UnBqVDgtUkpHRmFQSGx5c0NZMkVOeW1qeVU3aW5WYUgtT0RGTEp6c1NoQVdaMHd3MEhYMUo5TEJ4cU1CVmtJYXpHbWF1ZEwyMzJrdkYxOXZ3T3d6RlhQYnQ5RG9Nak9nNWh2SmhXclVpZC1kSmh3NDVqaGg1QnZOQnhGd2I5UQ?oc=5) (TradingView)
- unlock · nový projekt · [Aria.AI: Monthly unlock releases about 12.92 million ARIA - Jan 2027 - TradingView](https://news.google.com/rss/articles/CBMiyAFBVV95cUxQWHU0NVFQaXRNWUYyNGxyeUREQm5wVHN1bWhmcExBUXZwSnBZakxVR0pZUGZtdUdJdzBVTkdEcWhNRW44TjY4OTlfTTFiYXRadmQ0dXJJa3Z5WVhnRUFsVmctWHkzOS1OSUFYel9zb2NNZVAyZi1EbEJ4aWJYSTVxSzJfVGh0N09NaDBrc1NPNFdIVFBNdlRfZHhtem15dDVTb3M1bi12a1ZUTS1CWWxKOFJHdEZOeUF1eFFmS3F3UU1NMm1mZ284Ug?oc=5) (TradingView)
- airdrop · nový projekt · [Receiving RTX Without Connecting to a Claiming Portal Becomes an Option With the Remittix Airdrop Pass - StreetInsider](https://news.google.com/rss/articles/CBMi9AFBVV95cUxONTVYcWpuMmd5NEV4bkFNS0RiRXRxR2JMTExadDRySk5hYTBmS095UW4zamR2YlNhRlVOa3FDMk5wcGV6YzE1MXRIdlhacmVEc3ltbE1iUkU2aklXOWZzWlFqX1pGOVJfUTVhUjZsRVBSa1VuOG5pZExtS18yZ000MGg1T1QwcGNTaUUwSUJQbTkya2ttNVRrZEJWQlFQWXRmSU1McDRfWEZ6ektpYl9pZTV1YW5rVVRwX04wRU1UREEwS256SzlTTHpGeUZwU2o1VmJHcDZ2VUNzSi1QSDJoVHBGQ0xzRjNScFFLWUJCTU5udnRl?oc=5) (StreetInsider)
- airdrop · nový projekt · [Remittix Builds on Its Commitment to Cryptocurrency Accessibility With $29.99 Airdrop Pass - TechBullion](https://news.google.com/rss/articles/CBMitAFBVV95cUxPb25kV1l6a1oxaHdoTXhPeGIwQ21UU0E0N2xkdWl4cDhyVk5vT3FjQnFlNVM2dUdGTEFPa3QwVW9TMjctdUlYcXhYMEZrY0ZraDJ5R2JZdlEwZjVCVDd0MnYyZm01WE1ZN2trZzlDRnFOaEZaOURHY2NsY1I5ZXR6SXI2b3Q0LW9NWjJubWc3MjZrQ29GMlpwX05uaERPVGc5T0FVbzA4em9JcFVHTXE2RVl6bVU?oc=5) (TechBullion)
- unlock · nový projekt · [Sogni AI: Supply unlock releases at least 231.46 million SOGNI - 02 Mar 2027 - TradingView](https://news.google.com/rss/articles/CBMi0wFBVV95cUxPNnlzQ0MteVljUDlVV0EtUDZBTWRhbHQ2ZDNiWE9FSWhrbTVDeTNoVWRadHlubzdJTFpOa1RUQ1o5YUZ0dWl5bTltU0pjTTFOcjltdG5ESEhKWk1XX2gxY1E2VkwxUW45dE43NE1vNlg5VzdjUWM3WUxOUE5MME90WDB3ZEZEZDlpdFBfeVFtYnRGNmdWM09rX0M1Ul9hYVI0Nm54dGhhb0k1YVNfc0xJdFNvQ2NWSmxyYW9QQmVkOUdPV0RJYmw1MmlDUERXWVBBU1RJ?oc=5) (TradingView)
- unlock · nový projekt · [Sogni AI: Supply unlock releases at least 231.46 million SOGNI - 02 Feb 2027 - TradingView](https://news.google.com/rss/articles/CBMi0wFBVV95cUxOVGEwQU9laGtIaU5QWmthMlBESENjOHliaTVLRzQxWTgtcVJ4ZWoxUmZuYm16dGhWYUxhMl8xWFhYMHo5aTJocU56b01BQjRmY1NiTmgtdk00ZkhJTXhnRkl3VDlrY2o0T0NNQklNSHhmVzBVeFhCSHhSczl6TklhZHBNVWdyR051aEtwY001Y0o3OWpZbDVRZTNkSnl3OTJEV1g5eHRQQ19BaDJ4blZoUWpoZ3dOZUdNR1ZWaWVLemg1QmVlVGJjdWk2RmJOZzBXTkNz?oc=5) (TradingView)
- unlock · MAGMA · [Magma Finance: Schedules a MAGMA supply unlock - Jun 2027 - TradingView](https://news.google.com/rss/articles/CBMiugFBVV95cUxNSkJnZnF5b3ZfeTBNNVA3Vl9XVkpYclkwcWxsclBDa3FrR0FyT3lQSTRlRXh2WEg3RVpqZjV5eTA4LUVuMzZtSGZkUnV6eVh2bjFxYWhXUURWZ2JLQ054Q1JEQ3BaOVBybERNSkhTLTJ4cG5jdHVTY1E2emxNdmpCc0lDaFBoYnJWQm16ckU0eHRidVJYM2l0WFgwRE1nenV5NElkcTlXWktGbkpOMl8wSjVqNHhDcUk3Q1E?oc=5) (TradingView)

## Supply (150 největších mincí)

Plně v oběhu (≥ 99 % max. supply): OKB, QNT, PEPE, 币安人生, NEXO, VET, ETHFI, APEPE, OZO, BEAM, NFT, BONK, KOGE

Nejvíc tokenů teprve přijde (v oběhu < 60 % max. supply): ADI 4 %, BTW 7 %, PI 12 %, STABLE 18 %, MAGMA 19 %, PEARL 20 %, SENT 21 %, M 23 %, HYPE 23 %, BP 25 %, LIT 25 %, WLFI 27 %, PIEVERSE 28 %, WBT 30 %, KITE 31 %

## Zdroje

- CoinGecko trhy: ok (228)
- CoinGecko trending: ok (15)
- CoinDesk: chyba: HTTPError
- Cointelegraph: ok (30)
- The Block: ok (20)
- Decrypt: ok (33)
- CryptoSlate: chyba: ReadTimeout
- Blockworks: ok (40)
- Bitcoin Magazine: ok (10)
- Google News: altcoiny: ok (14)
- Google News: airdropy: ok (16)
- Google News: unlocky: ok (9)
- Google News: partnerství: ok (40)
- Google News: listingy: ok (40)
- Reddit r/CryptoCurrency: chyba: HTTPError
- Reddit r/CryptoMarkets: chyba: HTTPError
- Reddit r/altcoin: chyba: HTTPError

Nejde o finanční poradenství.
