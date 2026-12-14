# 🔭 Lovec talentů – o čem se mluví, unlocky a supply

Aktualizováno 2026-12-14T03:52:58+00:00 · zdroje 13/17 · Agentown: Draft City (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8). Kód `research/scout.py`, AI část agent `talent-scout`.

Je to popis a seznam kandidátů ke sledování, ne vstupní signál. Pravidlo kandidáta „o čem se mluví“ (předem): ≥ 5 zmínek za 24 h z ≥ 3 zdrojů a ≥ 3× víc než průměr 7 dní. Každý kandidát se měří po 7 a 30 dnech proti BTC; měřítkem je náhodná mince z top 100.

## Úspěšnost kandidátů (proti BTC)

| druh | kandidátů | 7 d: změřeno | 7 d: lepší než BTC | 7 d: Ø proti BTC | 30 d: změřeno | 30 d: úspěšnost | 30 d: Ø |
|---|---:|---:|---:|---:|---:|---:|---:|
| 📣 o čem se mluví | 5 | 0 | – % | – | 0 | – % | – |
| 🔥 CoinGecko trending | 23 | 11 | 18,2 % | -22,93 % | 0 | – % | – |
| 🤖 kandidáti AI lovce | 27 | 14 | 50,0 % | +6,10 % | 0 | – % | – |
| 🐒 náhodná kontrola | 12 | 4 | 50,0 % | -1,73 % | 0 | – % | – |

Pod 30 změřenými kandidáty je to malý vzorek – nic z toho neplatí jako ověřené.

## O čem se mluví (24 h)

| mince | zmínek 24 h | obvykle/den | × | zdrojů | témata | 24 h |
|---|---:|---:|---:|---:|---|---:|
| BTW (Bitway) | 3 | 0,0 | 6,0 | 2 | – | -1,4 % |
| UNI (Uniswap) | 3 | 0,3 | 6,0 | 3 | – | +2,4 % |
| CFX (Conflux) | 3 | 0,0 | 6,0 | 3 | upgrade | +5,2 % |
| BTC (Bitcoin) | 24 | 48,7 | 0,5 | 15 | etf, upgrade | -1,2 % |
| STRK (Starknet) | 2 | 1,7 | 1,2 | 2 | unlock | +7,7 % |
| ARB (Arbitrum) | 1 | 0,3 | 2,0 | 1 | – | +2,8 % |
| LIT (Lighter) | 1 | 0,1 | 2,0 | 1 | – | +2,9 % |
| DOGE (Dogecoin) | 1 | 0,0 | 2,0 | 1 | – | +0,3 % |
| PIEVERSE (Pieverse) | 1 | 0,0 | 2,0 | 1 | unlock | +8,5 % |
| XRP (XRP) | 3 | 5,3 | 0,6 | 3 | lawsuit | +0,3 % |
| SOL (Solana) | 2 | 2,9 | 0,7 | 2 | hack | +0,2 % |
| ADA (Cardano) | 1 | 0,9 | 1,2 | 1 | – | +1,1 % |
| BNB (BNB) | 1 | 0,9 | 1,2 | 1 | – | -1,5 % |
| ENA (Ethena) | 1 | 1,1 | 0,9 | 1 | – | +7,2 % |
| HYPE (Hyperliquid) | 1 | 1,3 | 0,8 | 1 | – | +1,3 % |

## Průzkum AI lovce (2026-12-13)

- **risk** BTC : Ledger 11. 12. potvrdil chybu ve starších verzích aplikace Bitcoin (Taproot, bc1p); ohroženo ≈ 52 tis. adres s ≈ 1 211 BTC (Galaxy) – [The Block – Ledger confirms flaw in older Bitcoin app versions, urges Taproot users to move funds](https://theblock.co/news/business/2026-12-11-ledger-confirms-flaw-in-older-bitcoin-app-versions-urges-affected-taproot-users-to-move-funds-today-454711)
- **upgrade** NEAR 2026-12-14: Hlasování validátorů o protokolu v89 od 14. 12. 00:00 UTC: externí volání kontraktů (NEP-667) – peněženky bez klíče a relayeru – [Coinranking – NEAR votes December 14 on letting smart contracts accept calls](https://coinranking.com/news/near-votes-december-14-letting-smart-contracts-accept-calls)
- **risk** AT : APRO (AT) po pákové rally ≈ +266 % (12. 12.) spadl ≈ −49 % za 24 h (CoinGecko trending #10) – [CoinMarketCap AI – Latest APRO (AT) news update](https://coinmarketcap.com/cmc-ai/apro/latest-updates/)
- **listing** PONS 2026-12-09: PONS spuštěn ke spotovému obchodování na Robinhood Crypto (US) 9.–10. 12.; měřený nárůst zmínek 4× (scout.py) – [The Cryptonomist – Robinhood lists PONS token](https://en.cryptonomist.ch/2026/12/11/robinhood-pons-token/)
- **risk** BTC : Fed 9. 12. zvýšil sazby na 4,00–4,25 %; CPI za listopad (10. 12.) 3,7 % r/r podle čekání, jádro 2,9 % – lednové zvýšení zůstává ve hře – [Crypto Briefing – Bitcoin gets little macro relief as inflation keeps January rate hike in play](https://cryptobriefing.com/inflation-effect-on-bitcoin/)
- **buzz** BTC : Kvantové vyprávění dál hýbe trhem: 83 firem (Coinbase, Ripple, a16z…) se 9. 12. zavázalo k postkvantovým plánům – [The Block – Coinbase, Ripple and 81 crypto firms commit to post-quantum security](https://theblock.co/news/regulation/2026-12-09-coinbase-ripple-81-crypto-firms-commit-post-quantum-security-joint-letter-452800)
- **unlock** SAHARA 2026-12-26: Velký unlock: první cliff týmu 26. 12. – ≥ 416 mil. SAHARA (≈ 9,3 % oběžné supply), pak měsíčně od ledna 2027 – [Sahara AI – $SAHARA Token Unlock and Lockup Calendar](https://saharaai.com/blog/sahara-token-unlock-and-lockup-calendar)
- **unlock** XDC 2027-01-01: Velký unlock 841,18 mil. XDC (4,22 % oběžné supply, ≈ 20,4 M$) 1. 1. 2027 pro zakladatele, tým a ekosystém – [DefiLlama – XDC Network unlocks](https://defillama.com/unlocks/xdc-network)
- **unlock** ADI 2027-01-09: Velký měsíční unlock ≈ 11,44 mil. ADI (≈ 1,1 % celkové supply, ≈ 80 M$) 9. 1. 2027 – [Tokenomics.com – ADI Chain unlocks](https://app.tokenomics.com/tokenomics/adi-chain/unlocks)
- **unlock** STABLE 2027-01-07: Unlock STABLE ≈ 4,94 % oběžné supply (≈ 14,1 M$) 7. 1. 2027 – [TokenToria – unlock calendar](https://tokentoria.com/en/unlocks/)
- **unlock** GRAM 2027-01-05: Měsíční unlock ≈ 36,6 mil. GRAM (≈ 1,2–1,3 % oběhu, ≈ 27–35 M$) z TON Believers Fund – datum se liší (23. 12. vs. 5. 1.) – [Bitrue – GRAM token unlock](https://www.bitrue.com/blog/gram-token-unlock)
- **risk** BTC 2026-12-14: Coinbase přesouvá úschovu na jednorázové klíče: UTXO sítě od 14. 12., Prime Vault BTC od 16. 12., ETH/USDC/XRP/ERC-20 od 6. 1. 2027 – [Crowdfund Insider – Coinbase quantum-resistant bitcoin custody rollout](https://www.crowdfundinsider.com/2026/12/329053-coinbases-quantum-resistant-bitcoin-custody-rollout-signals-series-of-large-digital-asset-on-chain-transfers/)
- **risk** WAVES 2027-01-11: Upbit 11. 1. 2027 (06:00 UTC) končí obchodování WAVES (KRW i BTC trh) kvůli nevyřešenému bezpečnostnímu incidentu – [CoinGabbar – Upbit WAVES delisting, trading ends January 11](https://www.coingabbar.com/en/upbit-waves-delisting-trading-ends-january-11-2027)
- **risk** Hylo (Solana) – exploit hyUSD : Exploit Hylo 11. 12.: spáleno 9,86 mil. hyUSD z Earn Poolu, útočník ≈ 5,19 M$; nabídnuta 10% bounty – [Coinspectator – Hylo offers 10 % bounty after exploit](https://coinspectator.com/cryptonews/2026/12/12/hylo-offers-10-bounty-after-exploit-burns-9-86m-hyusd/)
- **unlock** BTW 2027-01-02: Velký měsíční unlock ≈ 101,6 mil. BTW (≈ 3,2 % uvolněné supply; při ceně 3,42 $ ≈ 350 M$) pro komunitu a ekosystém – [Tokenomist – Weekly unlock digest 30. 11.–6. 12. 2026 (Bitway)](https://tokenomist.ai/research/weekly-unlock-digest-nov-30-dec-6-2026-bitways-130m-release-follows-its-bithumb-rally-2)
- **upgrade** VVV 2027-01-05: Venice snižuje emise VVV: 2 mil./rok → 1,8 mil. (5. 1.) → 1,5 mil. (5. 2.) → 1 mil. (5. 3. 2027) – [Bankless – Venice to halve VVV emissions to 1M a year by March](https://www.bankless.com/read/news/venice-to-halve-vvv-emissions-to-1m-a-year-by-march)
- **upgrade** ATOM : Návrh 1063 schválen 11. 12.: emise ATOM z ≈ 12,8 % zpět na ≈ 10 % (≈ −15,5 mil. ATOM/rok, −22 % na blok) – [Cryptopolitan – Cosmos voters pull ATOM inflation back to its 10 % cap](https://www.cryptopolitan.com/cosmos-atom-inflation-back-10-cap/)
- **unlock** IRYS 2026-12-25: Velký unlock ≈ 120,5 mil. IRYS (≈ 6 % oběžné supply, ≈ 2 M$) pro tým a investory – [CoinGabbar – December 2026 token unlocks: selling pressure](https://www.coingabbar.com/en/december-2026-token-unlocks-altcoins-selling-pressure)
- **unlock** FF 2026-12-29: Velký měsíční unlock ≈ 203 mil. FF (≈ 20 M$) 29. 12.; listopadová tranše 210 mil. = ≈ 6 % oběhu – [Infopovod – Token unlocks December 2026](https://infopovod.org/crypto/en/token-unlocks-december-2026/)
- **unlock** MON 2026-12-24: Unlock 992 mil. MON (1,46 % uvolněné supply, ≈ 7,8 M$) pro tým, investory a treasury Category Labs – [Tokenomist – Monad](https://tokenomist.ai/monad)

## 🎟️ Pre-market a pre-IPO × skutečnost

Prémie jen při ověřené stejné jednotce kontraktu, jinak „nesrovnatelné“.

| aktivum | burza | kotace | reference | prémie | stav | po listingu |
|---|---|---|---|---:|---|---|
| Predict.fun (PREDICT) (token) | Aspecta Pre-Market (V3) | 1.1 USD za token (≈ FDV 1,1 mld. $ při 1 mld. supply) | 0.692 USD za token (listing_price) | +59 % | listováno | Kotace 1,10 $ = konec listopadu (rg.org); pre-market start říjen při FDV 800 M$, vrchol ≈ 1,90 $ 28. 10. Debut 0,692 $ (−37 % pod pre-marketem), ≈ 15 h po startu 0,894 $ (scout.py/CoinGecko). Poslední kotaci pre-marketu těsně před TGE jsem neviděl. ≈ 1 den po debutu 0,82 $ (−25 % pod pre-marketem 1,10 $, +18 % nad debutem), 7 dní −19,6 %, oběh 160 mil. (16 %), MC ≈ 131 M$ (DropsTab, jeden zdroj). |
| Anthropic (ANT) (ipo) | MEXC ANTUSDT Pre-IPO Futures | 100.6 USD za akcii (po rebase 17. 11.) | 83.0 USD za akcii (ipo_price) | +21 % | listováno | Kotace 100,60 $ v 02:50 UTC 19. 11. (před prvním obchodem). Perp zavřel 1. den na 98,33 $ (+18 % nad IPO), ≈ 1 % od uzávěru akcie 97,17 $. Po 7 dnech cenu kontraktu nemám; akcie 24. 11. pod 83 $, 27. 11. uzávěr 91,88 $. |
| Anthropic (ANT) (ipo) | Bybit ANTHROPICUSDT → ANTUSDT Pre-IPO perpetual | 1340.0 USD za 1/1 000 000 000 odhadované tržní kapitalizace (≈ implikovaná valuace v mld. $) | 83.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Nesrovnatelné – jiná jednotka (1 340 = ≈ 1,34 bil. $ valuace, ne cena akcie). Kotaci Bybitu po rebase a po listingu jsem nenašel. |
| Anthropic (ANT) (ipo) | Hyperliquid – trade.xyz xyz:ANT (HIP-3) | 110.48 USD za akcii třídy A | 83.0 USD za akcii (ipo_price) | +33 % | listováno | Kotace 110,48 $ v ≈ 16:44 UTC 19. 11., o 0,91 % pod otevírací cenou akcie 111,50 $. 11. 11. mark 103,93 $ (+33 % nad horní hranici rozpětí 78 $). Cenu kontraktu po 1 a 7 dnech nemám; akcie zavřela 1. den 97,17 $, 27. 11. 91,88 $. |
| SpaceX (SPCX) (ipo) | Hyperliquid SPCX pre-IPO perps | None USD za akcii (podle titulků, specifikaci kontraktu jsem neověřil) | 135.0 USD za akcii (ipo_price) | nesrovnatelné | listováno | Perps večer před IPO 162–180 $ za akcii (≈ +20 až +33 % nad IPO 135 $, Yahoo Finance/Barchart); akcie 1. den +19 % (Morningstar). Závěr 4. 12.: 132,01 $ – pod IPO i pod kotací perpů. Poslední 180denní lock-up skončil po závěru 8. 12.: až 797,6 mil. akcií (≈ 105 mld. $) volných od 9. 12. |
| OpenAI (ipo) | Hyperliquid – Entropy io:OAI (HIP-3) | 1189.2 mld. USD plně zředěné valuace (1 175 = 1,175 bil. $), ne cena akcie | 1250.0 mld. USD valuace (last_round) | -5 % | před listingem | – |
| Unitree Robotics (688836) (ipo) | Hyperliquid – trade.xyz xyz:UNITREE (HIP-3) | 93.0 USD za akcii (odvozeno: 92–94 $ ≈ 38 mld. $ valuace, Allium) | 22.37 USD za akcii (150,80 CNY) (ipo_price) | +316 % | listováno | Akcie otevřela na 1 100 CNY (163,12 $, +629 % nad IPO) – o ≈ 75 % výš než pre-market; kontrakt pak ≈ 121 $ (krátce > 140 $). Pre-market tedy výrazně PODCENIL debut. Cenu po 7 dnech nemám. |
| Moonshot AI (ipo) | Aster MOONSHOTUSD1 | 52.66 neověřeno (snad mld. USD valuace) | 50.0 mld. USD valuace (last_round) | nesrovnatelné | před listingem | – |
| OpenAI (ipo) | tokenizované pre-IPO (Bitget PREOPAI/USDT, Gate OPENAI/USDT) a perpy (Gate, Binance, Bitget, Hyperliquid) | 863.22 USD za tokenizovaný podíl (spot); perpy ≈ 1 274–1 343 $ | 1250 mld. $ valuace (jednání o kole ≈ 30 mld. $, 22. 10. 2026, neuzavřeno) (last_round) | nesrovnatelné | před listingem | – |

## Titulky o airdropech a unlockech (7 dní, měřeno)

- unlock · STRK · [Starknet Price Erases December Rally Before 127M Unlock - Coindoo](https://news.google.com/rss/articles/CBMiW0FVX3lxTE9WYTV1ZlJEdGFKNTlFcmxZSUdIb2tUbDB0alBFM0wtU0RWYlFCd0pmLW9UZjdsRFFkb2p2TDVaLThwUVEwZVVkRzIxdm4yVURCdFVCaGlXZDFRck0?oc=5) (Coindoo)
- unlock · PIEVERSE · [Pieverse to Unlock 36.19 Million Tokens Valued at About $166 Million on Dec. 14 - Wisevoter](https://news.google.com/rss/articles/CBMif0FVX3lxTE5KMmNDdnRxMnZLUGNyUl91cGM2S002VFVZOHlld3p3MGZmejFfZGtYQVNDcEJXbWxHU1BYUkNtV1hybE05N25lMFJ5anJzUlFfTjBaTGQwdFdUTk1ZX01SUEt0bkY2bGVhNnBEcFRYUkZUQ1ZRcllRMWs2SWN5ZzQ?oc=5) (Wisevoter)
- unlock · STRK · [Starknet (STRK) Falls 40% Ahead of 127M Token Unlock on December 15 - Cryptonews.net](https://news.google.com/rss/articles/CBMiWkFVX3lxTFBXcDRDSXBvVl9JRmkwQmUwMGtwd1RuX2xSNXRwWW9NOTl0ZzhCN0pYVDZyZE5jTXd2X2lJYl9POGJINVNxU0RXZmxRTFZldEE2V1hRQTU5RnhSQQ?oc=5) (Cryptonews.net)
- airdrop · nový projekt · [Chasing easy money: Can you still make money from airdrops? - Traders Union](https://news.google.com/rss/articles/CBMiggFBVV95cUxONWlSaVRweVJndThoTVpYNUFiaDJ5UVNGZ1hNb0g0bE1RODRObnNhTE5SNkxLRzVVRGNIUmNhMnU1X1RfVXU2ZUlCVVVzYnhxQzVjM1NVLUFXeE4tMWdOSXE0SGpobXo4OVdHYzlUN0p2bVBVNlYzbmhXd2dzQTk3MDBR?oc=5) (Traders Union)
- unlock · nový projekt · [Unlock Protocol Developer Unlock Labs to Cease Operations - TradingView](https://news.google.com/rss/articles/CBMivAFBVV95cUxQSllFTUtielFWekhPY2FVTldhRDFEMVBmSXNFbEZGdWdpSTB5c2d2Z3NfLUtJclM4SnFXS0ZuRDdtM3hTMk00T1U0cVhEZml3U0ZOYU1EUThJeHR4c1RDc3ZoWk4tV1ZSOFhBRlFfUFVjdkMtWUs3Z2kwdXZ0aXJCT09JOHVqckh3QVlKZGROUHJ5cmtkcE5PWlZpRkRNaTFhTGw0OEdPMFF5TExDOFp4TWNPZlpRclN2LWpQOQ?oc=5) (TradingView)
- unlock · ZRO · [What Is LayerZero? How ZRO Works Ahead of Its Next Token Unlock - CoinGabbar](https://news.google.com/rss/articles/CBMihwFBVV95cUxPU0RzVFFER1N5WTdyYTFvY3EwaXprX1lxM0IzS0RUZ2lmQUhqM2k0c1lfYkxHQ0F1M3JhT3lVbHRkYkFma0ZJNnZKTmZyUmlfNGZCWUVMNjVteDc4aGx3TFRwaW1EQy1xN2dUT3hDSDZzQlVSbGZHbHk1eDdwSVljSTZaRlFYVG8?oc=5) (CoinGabbar)
- unlock · UB · [Unibase (UB) Drops 15.90% Ahead of $27.1 Million Token Unlock - www.tokenpost.com](https://news.google.com/rss/articles/CBMiWkFVX3lxTE54SURfN1VoNXVYcERvdkd0UEdTYVZoVGs4VnhYTU1vUGtRZEVycktoNmc1NVNPN0NYd1Qwa2NPUGM1Q3pESW51dHJjWl9JUmM3VHFMWTNGMTFRUQ?oc=5) (www.tokenpost.com)
- airdrop · nový projekt · [Jumper to Airdrop 50 Million JUMP Tokens to 7,748 Early Users - bloomingbit](https://news.google.com/rss/articles/CBMiVEFVX3lxTE9CdzAzQml0NkVldC0xNWJ6N3FlenhyQUl4R054UkhjbUF3bGpobWtIS2xPMHBINFFoQ3dic05PQnpISXhZaU1WeDJON01TbVRzSTZGWg?oc=5) (bloomingbit)
- airdrop · PREDICT · [Predict.fun opens $PREDICT claims for Season 1 airdrop after November delay - Cryptopolitan](https://news.google.com/rss/articles/CBMic0FVX3lxTE9qVUkyOF9fa0Y3V0liVi1ucEFyLUNEc3E5Y0xDNkVxaTZYTmgwREg5NTgycmZYOFM4eEcxMTFjV2FpalFCSXJ1V2tfLWJOb214b3V3TmR5SGxiYlc2RUVzUlQ4OFdUQ29hNFpOWFhMZ1dTdUk?oc=5) (Cryptopolitan)
- airdrop · nový projekt · [Blazpay TGE 2027: Launch Timeline, BLAZ Unlock and Claim Process - CoinGabbar](https://news.google.com/rss/articles/CBMilwFBVV95cUxNS2FucnIwOXMydUlhaU1WdkFwRVg5SmJWNV9ORk1rR3hRWUl6RmhPR1dUMmlvTmtGamZjVXNXOHRjSnJ2TlVtUkhnck1tSTc2WWNrNXM5THRSYVI1X0xKOUozdGh6VnBsSHJCV0tPRUJuSUV6RDVXbElzdlotbTBxRWFNa2JRUXNfcXphRHFsUEU0U3dxaGtF?oc=5) (CoinGabbar)
- airdrop · ETH · [Biconomy announces $WASTED airdrop promotion for 15-day ethereum lock - Traders Union](https://news.google.com/rss/articles/CBMipwFBVV95cUxQT21mbTV2ck1HQ0ZQRlhpaXNmelVqSGJrdFp5ckVuQUx2ZFJhY3ZEQzZ2STNDdTRHUkxVSFdfa3cydF81cjRqWlRRVEplZDNQWWhxV3RySjFGY01GUVZpNm9iaXljcVI3bi1KLWtRWXd2NGY1VHFvaFBMaWVxa3NkS2VWc1RGU0ZxTG5GWUFDS0VyYV82RWRSTmNUNDZFN0xwckd5ejVDWQ?oc=5) (Traders Union)
- unlock · VVV · [Venice Token to halve emissions – Can VVV crypto hit $40 next? - Cryptonews.net](https://news.google.com/rss/articles/CBMiW0FVX3lxTE45Yi1VdmZ3aDFtSmlvRE9waWRQaHBCamdQdjBYX0ZNa2RpMGVFTTZjSHlmS2VvN1ZYWlM4cmFpSlFUR1cxNExMTlg4Ui0yZ2dnRnZIVWhnMlZ5UVk?oc=5) (Cryptonews.net)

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
- Google News: airdropy: ok (26)
- Google News: unlocky: ok (10)
- Google News: partnerství: ok (40)
- Google News: listingy: ok (40)
- Reddit r/CryptoCurrency: chyba: HTTPError
- Reddit r/CryptoMarkets: chyba: HTTPError
- Reddit r/altcoin: chyba: HTTPError

Nejde o finanční poradenství.
