# 🔮 LINK – predikce ceny (22. 12. 2026, 7,86 $)
Celkově 7 dní: ↑ 33,5 % · → 35,4 % · ↓ 31,1 %   (růst = nad 8,20 $, pokles = pod 7,53 $; práh ±4,4 %)
Celkově 30 dní: ↑ 33,6 % · → 35,0 % · ↓ 31,4 %   (růst = nad 8,59 $, pokles = pod 7,19 $; práh ±9,32 %)
Kam se přiklání většina: ověřitelný konsenzus k LINK chybí. Kurzy Polymarketu ani Kalshi a ani aktuální cílové ceny analytiků se zdrojem jsem nenašel. Web search vracel jen články z roku 2025. Funding na Hyperliquid je +11 % p.a. (7denní Ø 9,8 %), longy tedy mírně převažují, ale trh jimi není přeplněný. Fear & Greed je 14 (Extreme Fear, alternative.me).

Odkud jsou data: cena a prahy pocházejí z podkladu `predictions.py prepare`, poslední denní close je z 20. 12. 2026. **Datový list je ze včerejška**: záloha z GitHub Actions, vygenerovaná 21. 12. 2026 ve 13:33 UTC, kdy byl LINK na 7,71 $. Živý datový list v sandboxu selhal, protože síť je blokovaná.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 31 · → 35 · ↓ 34 (střední jistota). Denní graf je v sestupném trendu (LH+LL). Cena je pod EMA50 8,77 $ a pod EMA200 10,11 $, drží se jen kolem EMA20 7,75 $. Týden je pod EMA21 se sklonem −8,4 % a RSI 39,8. Cena je 12,7 % nad 52týdenním dnem 6,71 $. Na 1H graf klesá (LH+LL, RSI 37), 4H je smíšený (RSI 51). Delta za 24 h je −9,6 % objemu. Zdroj: datový list, sekce `structure`, `scenarios` a `orderflow`. Za 7 dní: ↑ 32 · → 36 · ↓ 32.
- 👥 Tradeři a deriváty: ↑ 34,4 · → 35,1 · ↓ 30,5 (= základ, nízká jistota). Funding +11 % p.a. je neutrální až mírně long. OI 25,8 mil. $ je jen snímek z jedné perp DEX. V order booku je do 1 % víc bidů (imbalance +0,24), ale jde o jednu burzu. Opce na LINK neexistují. Predikční trhy ani cílové ceny nemám ověřené.
- 💬 Sentiment a o čem se mluví: ↑ 37 · → 34 · ↓ 29 (nízká jistota). F&G je 14, před týdnem 6 a 30denní Ø 9,5. Beru to jako kontrariánský kontext. 🌡️ Nálada je 21 („medvědí“) a roste ze 17 (mood_log 19.–21. 12.). 📡 Radar má za 19.–22. 12. 42 titulků se součtem skóre +12, tedy mírně býčí. Patří sem třeba Arthur Hayes „bullish na 3 měsíce“ (@wublockchainenglish, úspěšnost 66 %, n30 = 35). Chainlink Reserve přikoupil 151 576 LINK a drží 7,37 mil. (TokenPost / CryptoTicker 21. 12., `events`).
- 🏦 Makro a ekonomická politika: ↑ 34,4 · → 35,1 · ↓ 30,5 (= základ, nízká jistota). Pro růst mluví VIX 17,4 (−29 % za 5 dní) a QQQ +5,8 % za 5 dní (korelace s LINK 0,66). Proti stojí DXY 106,2 nad MA50 a US10Y 4,98 %. Reálný 10letý výnos je podle @glassnode (21. 12.) 2,8 %. Celkový režim je neutrální (`macro`). Ve středu 23. 12. vychází Core PCE (prognóza 0,2 %, minule 0,3 %).
- 🌍 Geopolitika a události: ↑ 32 · → 35 · ↓ 33 (nízká jistota). Trh je 🧊 křehký: K +0,49, před týdnem +0,26. Špatné zprávy se dotahují (+0,94), dobré se smažou (−0,84). V titulcích z 19.–21. 12. jsou útoky Íránu na tankery (Bloomberg 21. 12.) a cla 50 % na kanadská auta (Yahoo 19. 12.). Senát potvrdil nové komisaře SEC a CFTC (Yahoo, TechBullion 21. 12.). Každou zprávu mám jen z jednoho zdroje, proto jim dávám malou váhu.
- ⛓️ On-chain: ↑ 30 · → 35 · ↓ 35 (nízká jistota). Stablecoiny mají 279,1 mld. $, za 7 dní −0,7 % a za 30 dní −0,9 % (DefiLlama), kapitál tedy odtéká. Peněženka spojená s týmem Chainlink poslala na Coinbase 30,96 mil. $ v LINK (Kriptofoni, CoinGabbar 19. 12.). To je možná nabídka k prodeji. Z BTC ETF odteklo za týden 0,9 mld. $ (titulek 21. 12., `events`). Toky do ETF na LINK jsem aktuálně neověřil.
- 📜 Historie (základ): ↑ 34,4 · → 35,1 · ↓ 30,5 (7 dní: ↑ 34,0 · → 35,1 · ↓ 30,9; n ≈ 3 270).

Vyřazené vrstvy: žádné, protože `layer_track_record` je zatím prázdný.
Výpočet: final = 0,5 × historie + 0,5 × vážený průměr vrstev (technika má váhu 2, ostatní 1).

## Scénáře 30 dní
1. Býčí průraz (32 %): 8,59 – 11,30 $. Spouštěč: denní close nad 8,59 $, tedy nad týdenním maximem a VAH 8,09 $, a pokračující rally akcií po PCE 23. 12. Zneplatní: denní close pod 7,56 $ (POC za 7 dní).
2. Pokračování v pásmu (35 %): 7,19 – 8,59 $. Spouštěč: svátková likvidita, odraz vyprchá pod EMA50 1D 8,77 $, expirace opcí BTC/ETH 25. 12. Zneplatní: denní close mimo pásmo.
3. Medvědí pokračování (26 %): 6,02 – 7,19 $. Spouštěč: ztráta poolů likvidity 7,18 / 7,11 $, test 52týdenního minima 6,71 $, prodej LINK přesunutých na Coinbase. Zneplatní: denní close nad 8,09 $.
4. Šok (7 %): 4,90 – 6,02 $. Spouštěč: prudký výprodej BTC v křehkém trhu nebo eskalace kolem tankerů či cel. Zneplatní: rychlý návrat nad 7,19 $.

Pásma se opírají o prahy z podkladu a o 10. a 90. percentil rozpětí za 4 týdny z `scenarios` (6,02 $ / 11,29 $).

## Klíčová data a události v horizontu
- út 22. 12. 16:00 (Praha): CB Consumer Confidence (prognóza 101,6)
- st 23. 12. 14:30: Core PCE m/m (prognóza 0,2 %) a finální HDP q/q (prognóza 4,3 %), obojí s vysokým dopadem
- čt 24. 12. 02:05: projev guvernéra BOJ Uedy; pá 25. 12. 00:30: Tokyo Core CPI
- pá 25. 12. 09:00: čtvrtletní expirace opcí BTC/ETH na Deribitu
- kalendář na příští týden (ForexFactory) selhal, události po 27. 12. v datech chybí. Svátky obvykle znamenají nižší likviditu (odhad).

## Spolehlivost
Úspěšnost vrstev ještě není změřená (`layer_track_record` je prázdný), dat je zatím málo. Proto zůstává celek blízko historického základu a žádná vrstva se od něj neodchyluje o víc než 5 p. b.
FAKTA: čísla z datového listu (ze včerejška, 21. 12. 13:33 UTC), podkladu, logů desku a uvedených titulků.
ODHAD: pravděpodobnosti vrstev, celek a scénáře.
Nejde o finanční poradenství.
