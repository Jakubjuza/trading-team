# 🔮 AVAX – predikce ceny (23. 12. 2026, $5,73)
Celkově 7 dní: ↑ 28 % · → 37 % · ↓ 35 %   (růst = nad $5,97, pokles = pod $5,50; práh ±4,14 %)
Celkově 30 dní: ↑ 29 % · → 33 % · ↓ 38 %   (růst = nad $6,23, pokles = pod $5,27; práh ±8,76 %)

Kam se přiklání většina: trh na cenu AVAX na Polymarketu ani Kalshi jsem nenašel. Veřejné cílové ceny analytiků jsem taky neověřil. Tradeři na Hyperliquidu jsou v shortu: funding −8,1 % p.a., 24h průměr −12,4 % p.a., 7denní +0,1 % p.a. (`derivatives`, 22. 12.). Denní konsenzus na [blockchain.news](https://blockchain.news/prediction/avalanche) je „Strong Bearish“ (1 býk, 6 medvědů, staženo 23. 12.). Polymarket dává 82,5 % na zvýšení sazeb Fedu o 25 b. b. 27. 1. 2027 ([FinanceFeeds, 18. 12. 2026](https://financefeeds.com/fed-hike-in-january-polymarket-bettors-put-the-probability-at-82-5/), data ze 17. 12.).

Cena a prahy jsou z podkladu `predictions.py prepare`: svíčky ze zálohy `research/predict_input`, poslední close 21. 12. 2026 = $5,730. **Datový list je z 22. 12. 2026, ~13:00 UTC (záloha z GitHub Actions).** Živá data v sandboxu nejdou. V tu chvíli byl AVAX na $5,669, tedy 1,1 % pod referenční cenou. Večer 22. 12. byl podle repo logů short squeeze: BTC ~$47,5–48,7k, „$180M in leveraged positions“ (Telegram @WatcherGuru, `narrative_log.jsonl`, 22. 12. 22:29 UTC). Jak se v tom pohnul AVAX, jsem neověřil.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 26 % · → 33 % · ↓ 41 % (jistota střední). Trend je dolů na 1H, 4H i 1D. 4H je na 5,9 % 20svíčkového rozpětí, 1H tvoří LH+LL. RSI je 39 / 37 / 41 (1H / 4H / 1D). Cena je pod EMA50 1D ($6,69) i EMA200 ($8,13), týden pod EMA21 (sklon −9,5 %/4 t.), měsíc pod SMA10. 52týdenní pozice je 7 % a minimum $5,04 (`structure`, `scenarios.state`). Proti tomu stojí nákupní delta za 24 h +45,9 % objemu (odhad ze svíček, `orderflow`). Na 7 dní: ↑ 25 · → 37 · ↓ 38. Režim týden/měsíc se v testu jako směrový signál nepotvrdil.
- 👥 Tradeři a deriváty: ↑ 31 % · → 33 % · ↓ 36 % (nízká). Funding je záporný, shorty jsou tedy přeplněné, a večerní squeeze 22. 12. ukazuje, že se dají vymačkat. V order booku převažují bidy (imbalance +0,15 v 0,5 %, +0,10 v 1 %, jen jedna burza). OI je malé ($9,1 mil., jen snímek) a opce na AVAX nejsou (`options`). Na 7 dní: ↑ 32 · → 37 · ↓ 31.
- 💬 Sentiment a o čem se mluví: ↑ 31 % · → 33 % · ↓ 36 % (nízká). Fear & Greed je 12 (Extreme Fear), před týdnem 5, 30denní průměr 9,5, což je kontrariánský kontext. 🌡️ Nálada je 22 („medvědí“, 22. 12.), za tři dny vzrostla z 19. 📡 Radar má po squeezi býčí titulky (Bitcoin Magazine, Analytici/Benzinga 23. 12.). „Analytici“ ale mají úspěšnost 48 % na 7 dní (254/526), takže je neváži víc. K minci vyšly technické titulky o medvědím trendu (TokenPost, Cryptonomist, 22. 12.) a o tom, že registrace ETF je účinná, ale cena zůstává pod odporem $5,84 (Blockchain News, 22. 12.; `events.news`). V `scout.json` AVAX není.
- 🏦 Makro a ekonomická politika: ↑ 27 % · → 33 % · ↓ 40 % (nízká). Fed zvýšil sazby 9. 12. na 4,00–4,25 % a na leden je naceněné další zvýšení (82,5 %, Polymarket). US10Y je 5,01 % (+3,1 % za 5 dní) a DXY 106,2 nad MA50. Proti tomu VIX klesl na 17,7 (−30 % za 5 dní) a QQQ přidal 7,3 % za 5 dní. AVAX má s QQQ korelaci 0,68 (`macro`). Dnes 23. 12. ve 14:30 vychází Core PCE m/m (prognóza 0,2 %, minule 0,3 %) a finální HDP (4,3 %). Výsledek jsem neviděl.
- 🌍 Geopolitika a události: ↑ 27 % · → 33 % · ↓ 40 % (nízká). 🧊 Křehkost K je +0,61 („křehký“, před týdnem +0,35): špatné zprávy se dotahují (+0,95), dobré se smažou (−1,13) (`fragility`). V titulcích je válka s Íránem / Hormuz (EnergyNow 22. 12., engine.online 22. 12.) a možná dohoda o příměří USA–Írán (EnergyNow 21. 12., jen jeden zdroj). Kongres schválil zákaz sázek na válku na predikčních trzích (BBC, TechSpot, 22. 12.), pro cenu AVAX je to irelevantní. 25. 12. je čtvrtletní expirace opcí BTC/ETH na Deribitu. Svátky znamenají tenkou likviditu. Kalendář na příští týden se nenačetl.
- ⛓️ On-chain: ↑ 27 % · → 33 % · ↓ 40 % (nízká). Stablecoiny jsou na $278,9 mld. (−0,64 % za 7 dní, −0,97 % za 30 dní, mírný odliv). TVL Avalanche je $0,40 mld. (+0,7 % za 7 dní, −4,9 % za 30 dní) (DefiLlama, `onchain`). Podle titulku na blockchain.news (18. 12.) šly z AVAX ETF odlivy, objem jsem neověřil. Na Aave na Avalanche jedna pozice tvoří skoro všechny depozity USDe (TokenPost, 22. 12.), což je koncentrační riziko.
- 📜 Historie (základ): ↑ 29,3 % · → 33,7 % · ↓ 37,1 % (n = 2224). Na 7 dní ↑ 28,7 % · → 37,5 % · ↓ 33,8 % (n = 2247).

Vyřazené vrstvy: žádné, `layer_track_record` je zatím prázdný. `final` = 0,5 × historie + 0,5 × vážený průměr vrstev (technika váha 2, ostatní 1).

## Scénáře 30 dní
1. Býčí průraz (27 %): $6,23 – $8,08 · spouštěč: denní close nad $6,21 (maximum minulého týdne) a $6,23, pokračování short squeeze (záporný funding), mírný Core PCE 23. 12., start obchodování AVAX ETF (datum jsem neověřil) · zneplatní: denní close zpět pod $5,73
2. Pokračování v pásmu (34 %): $5,27 – $6,23 · spouštěč: sváteční tenká likvidita, kolísání kolem POC 7d ($5,61) a $6,00 · zneplatní: close nad $6,23 nebo pod $5,27
3. Medvědí pokračování (30 %): $4,45 – $5,27 · spouštěč: ztráta VAL ($5,45) a minima minulého týdne ($5,44), horký PCE, US10Y nad 5 %, odlivy z ETF · zneplatní: denní close nad $5,98
4. Šok (9 %): $3,72 – $4,45 · spouštěč: prolomení 52týdenního minima ($5,04), kapitulace BTC nebo eskalace Írán/Hormuz · zneplatní: týdenní close nad $5,04

Krajní body pásem jsou z `scenarios`: 4 týdny 10. percentil $4,45 a 90. percentil $8,08, 13 týdnů 10. percentil $3,72. Hranice uvnitř jsou prahy z podkladu.

## Klíčová data a události v horizontu
- st 23. 12. 14:30 (Praha): Core PCE m/m (prognóza 0,2 %), finální HDP q/q (4,3 %)
- čt 24. 12. 02:05: projev guvernéra BOJ Uedy
- pá 25. 12. 00:30: Tokyo Core CPI (prognóza 3,2 %). V 09:00 čtvrtletní expirace opcí BTC/ETH (Deribit)
- CME gap AVAX $5,97 → $6,07 (−1,65 %) není zavřený, hladiny gapu jsou nad cenou. Historicky se do 5 dní zavře 83 % gapů, náhodná hladina 64 % (`sessions`)
- 26.–27. 1. 2027: FOMC, už mimo 30denní horizont

## Spolehlivost
Úspěšnost dosavadních predikcí zatím neznám, je málo dat: `layer_track_record` je prázdný a první vyhodnocení po 7 dnech teprve přijdou. FAKTA jsou čísla z datového listu z 22. 12., podkladu, logů desku a dvou ověřených webových zdrojů (odkazy výše). ODHADEM jsou všechny pravděpodobnosti vrstev a scénářů. Odchylky od základu jsou malé (max. 4 p. b.), protože fakta jdou proti sobě: slabá struktura, jestřábí Fed a křehký trh proti přeplněným shortům a extrémnímu strachu. Datový list je den starý a nezachycuje večerní squeeze 22. 12. ani výsledek PCE.

Nejde o finanční poradenství.
