# 🔮 LINK – predikce ceny (1. 1. 2027, $7,40)
Celkově 7 dní: ↑ 34 % · → 35 % · ↓ 31 %   (růst = nad $7,72, pokles = pod $7,09; práh ±4,36 %)
Celkově 30 dní: ↑ 34 % · → 35 % · ↓ 31 %   (růst = nad $8,08, pokles = pod $6,77; práh ±9,23 %)
Kam se přiklání většina: k opatrnosti. CME FedWatch ~85 % na zvýšení o 25 bb 27. 1. 2027 ([bitrue.com](https://www.bitrue.com/blog/fed-rate-decision-january-2027), 28. 12. 2026); Fear & Greed 19 Extreme Fear (alternative.me, 1. 1. 2027); funding LINK na Hyperliquid +11 % p.a., mírně long, ne přeplněné (datový list). Ověřitelný kurz Polymarketu/Kalshi ani cílové ceny bank pro LINK jsem nenašel.

> Datový list je z ranního běhu GitHub Actions (2027-01-01 ~13:58 UTC). Živý factsheet v sandboxu nejde spustit (chybí ccxt), proto čísla mohou být několik hodin stará. Cena v podkladu: $7,40 (close 31. 12.); 1H close v datovém listu $7,53.

Celek = historický základ: všechny vrstvy mají v `layer_track_record` verdikt ❌ (n = 40), takže jsou **vyřazené** z průměru. Níže jsou jen pro informaci.

## Podle vrstev (30 dní)
- 📈 Indikátory (vyřazená): ↑ 32 % · → 35 % · ↓ 33 % – 1D i týden/měsíc dolů (cena 25 % pod EMA200 1D, pod EMA21 týdne se sklonem −9 % za 4 týdny, RSI 1D 41,6). 4H ale dělá HH+HL a order book má víc bidů (imbalance +0,20 v pásmu 1 %). Režim týden/měsíc se v testu jako směr nepotvrdil, proto jen −1 p. b.
- 👥 Tradeři a deriváty (vyřazená): ↑ 33 % · → 36 % · ↓ 31 % – funding +11 % p.a. (7 d Ø 10,7 %), OI $26,4 mil. bez historie, premium ~0 (Hyperliquid). Opce pro LINK nejsou (Deribit jen BTC/ETH). Polymarket ani cíle bank jsem neověřil, takže jsem zůstal u základu.
- 💬 Sentiment a o čem se mluví (vyřazená): ↑ 34 % · → 35 % · ↓ 31 % – F&G 19 (30 d Ø 10,2) a 🌡️ nálada 17 „silně medvědí“ (mood_log 1. 1.). Titulky k LINK jsou neutrální až pozitivní: 24/7 datové feedy pro RWA (Crypto Briefing, 31. 12.), rezerva 7,51 mil. LINK (Pluang, 31. 12.). Extrémní strach je kontrariánský kontext, ne signál. Bez změny.
- 🏦 Makro a ekonomická politika (vyřazená, jistota střední): ↑ 30 % · → 35 % · ↓ 35 % – trh čeká zvýšení sazeb 27. 1. (~85 %, bitrue). US10Y 5,20 % (+3,4 % za 5 d), DXY 107,4 nad MA50, QQQ pod MA50 a −2,2 % za 5 d, korelace LINK–QQQ 0,54 (yfinance). Tři fakta jedním směrem, proto −4 p. b. u růstu.
- 🌍 Geopolitika a události (vyřazená): ↑ 32 % · → 34 % · ↓ 34 % – cla 15 % na rafinovanou měď (Bloomberg, 31. 12.) a úvahy o úderech na Írán (titulek CoinDesk, 31. 12.). 🧊 křehkost K +0,57 „křehký“: špatné zprávy se dotahují (+1,07), dobré mizí (−0,79). Kalendář ForexFactory selhal (HTTPError).
- ⛓️ On-chain (vyřazená): ↑ 32 % · → 35 % · ↓ 33 % – stablecoiny $278,1 mld., −0,86 % za 30 d (DefiLlama). Rezerva Chainlinku roste (~7,37 mil. LINK k 17. 12.), ale roční emise je ~7 % max. supply (~70 mil. LINK), tedy +9 % oběhu v roce 2027 ([coinpaper](https://coinpaper.com/41178/chainlink-price-prediction-can-link-buybacks-outpace-token-unlocks-in-2027), 24. 12. 2026). GLNK ETF má AUM odhadem $115–152 mil., FLNK od Fidelity je podaný 25. 11. a zatím se neobchoduje ([Crypto Briefing](https://cryptobriefing.com/grayscale-chainlink-etf-glnk-one-year), 2. 12. 2026).
- 📜 Historie (základ): ↑ 34,3 % · → 35,0 % · ↓ 30,7 % (n = 3280; 7 d: 34,0 / 35,1 / 30,9, n = 3303).

## Scénáře 30 dní
1. Býčí průraz (30 %): $8,08 – $10,50. Spouštěč: denní close nad $8,10 (max. minulého týdne $8,096) a mírné CPI 13. 1. Zneplatní: close pod $7,33.
2. Pokračování v pásmu (37 %): $6,78 – $8,08. Spouštěč: NFP 8. 1. a CPI 13. 1. bez překvapení, FOMC 27. 1. podle očekávání. Zneplatní: close mimo pásmo.
3. Medvědí pokles (25 %): $5,97 – $6,78. Spouštěč: ztráta 52t minima $6,71 po silném NFP/CPI nebo jestřábím FOMC. Zneplatní: návrat nad $7,70 (EMA20 1D).
4. Šok (8 %): $5,00 – $5,97. Spouštěč: eskalace kolem Íránu nebo cel, další výprodej dluhopisů a BTC pod $45 000. Zneplatní: BTC stabilně nad $50 000 a VIX pod 20.

Pásma se opírají o 4týdenní percentily z datového listu (10 % $5,97 / 90 % $9,92) a o prahy podkladu.

## Klíčová data a události v horizontu
- 8. 1. 2027 NFP (prosinec), 13. 1. CPI (prosinec), 26.–27. 1. FOMC, rozhodnutí 19:00 UTC (bitrue.com)
- FOMC historicky zvětšuje 4h rozkmit LINK 1,57× (n = 16, reports/events.md). Směr se jako signál nepoužívá.
- Úrovně: POC 7d $7,38, VAH $7,78, likvidita nad $7,73–7,87, pod $7,43–7,33, 52t minimum $6,71, maximum prosince $9,43.

## Spolehlivost
Vrstvy po 40 vyhodnoceních: technika −0,061, tradeři −0,022, sentiment −0,010, makro 0,000, geopolitika +0,014, on-chain +0,010, historie 0,000 (skill vs. základ). Všechny mají ❌ „zatím nepřidává“, proto celek = základ a žádný výsledek nepřekračuje 0,65.
FAKTA jsou čísla s uvedeným zdrojem (datový list z rána 1. 1., podklad, odkazy výše). ODHAD jsou pravděpodobnosti vrstev a scénářů.
Nejde o finanční poradenství.
