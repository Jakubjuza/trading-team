# 🔮 ADA – predikce ceny (24. 12. 2026, cena $0.1302)

Celkově 7 dní: ↑ 29 % · → 37 % · ↓ 34 %   (růst = nad $0.1362, pokles = pod $0.1245; práh ±4,57 %)
Celkově 30 dní: ↑ 28 % · → 32 % · ↓ 40 %   (růst = nad $0.1428, pokles = pod $0.1187; práh ±9,7 %)
Kam se přiklání většina: spíš opatrně až medvědí. Fear & Greed je 10 (Extreme Fear, 30denní průměr 9,5; alternative.me, 23. 12. 2026). Kalshi dává ~82 % na další zvýšení sazeb Fedu 27. 1. 2027 ([coinpaper.com, 18. 12. 2026](https://coinpaper.com/40723/will-the-fed-raise-interest-rates-again-in-january-2027)). Funding ADA na Hyperliquid byl za 24 h v průměru −16,1 % p.a., takže shortů je mírně víc. Predikční trh na cenu ADA, long/short ratio z CoinGlass ani cílové ceny bank jsem ověřit nedokázal.

> Pozor na data: živý datový list v sandboxu selhal, protože síť blokuje burzy a zprávy. Rozbor stojí na datovém listu z **23. 12. 2026 ~12:41 UTC** (research/predict_input/fs_ADA.json). Podklad počítá se svíčkami ze zálohy, poslední close je z 22. 12. 2026. Výsledek Core PCE (23. 12., 14:30 SEČ) v datovém listu ještě není. Podle titulků v radaru vyprávění ho trh vzal jako „hot“ (Bitcoin Magazine, 23. 12.).

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 26 % · → 33 % · ↓ 41 %. Sestupný trend na 1D i 4H: 1D close $0.1302 je pod EMA50 $0.148 a 34,8 % pod EMA200, na 4H jsou nižší vrcholy i dna (LH+LL). Na týdnu je cena pod EMA21 se sklonem −11,3 % za 4 týdny, RSI 35,9 a pozice v 52týdenním rozpětí 5 %. Cena stojí u POC $0.1301. Test na desku ukázal, že směr podle režimu se nepotvrzuje, proto se od základu odchyluji jen málo (structure, scenarios.state).
- 👥 Tradeři a deriváty: ↑ 29 % · → 33 % · ↓ 38 %. Funding na Hyperliquid je teď +6,3 % p.a., ale za 24 h v průměru −16,1 % a za 7 dní −4,9 %, tedy lehce přeplněné shorty. OI je jen $18,2 mil. a máme jen snímek bez historie. V knize je mírná převaha asků (imbalance −0,06 do 1 %). Opce na ADA nejsou. Jde o slabý kontrariánský fakt, jistota je nízká (derivatives, orderbook).
- 💬 Sentiment a o čem se mluví: ↑ 29 % · → 32 % · ↓ 39 %. F&G 10 a 🌡️ nálada 23 (pásmo medvědí, mood_log 23. 12.) ukazují dlouhodobý extrémní strach. Ten je kontrariánský, ale trvá už měsíc. K ADA vyšly zprávy: Leios má první mainnet release candidate (PrimeXBT, 22. 12.), EMURGO a Yoroi skončily jako DRep s ~554 mil. ADA hlasovací síly (CryptoSlate, 22. 12.) a návrh Cardano Foundation na 25 mil. ADA neprošel (Kriptofoni, 22. 12.). Zmínek v médiích je běžně, poměr 1,17× k obvyklému průměru, žádný buzz (scout.json, 24. 12.).
- 🏦 Makro a ekonomická politika: ↑ 25 % · → 32 % · ↓ 43 %. Fed 9. 12. zvýšil sazby o 25 b. b. na 4,00–4,25 % a JPMorgan čeká v roce 2027 aspoň dvě další zvýšení ([longbridge.com, 21. 12. 2026](https://longbridge.com/news/309325426)). Kalshi dává ~82 % na zvýšení 27. 1. Výnos US10Y je 5,01 % a DXY 106,35, oba nad MA50. Proti tomu QQQ +7,3 % za 5 dní a VIX 17,2 (macro). Korelace ADA s QQQ je 0,63. Mírně medvědí sklon.
- 🌍 Geopolitika a události: ↑ 26 % · → 32 % · ↓ 42 %. 🧊 Křehkost trhu je K +0,61 (křehký, před týdnem +0,35): špatné zprávy se dotahují (+0,94), dobré se smažou (−1,13). CryptoSlate (23. 12.) psal, že výprodej po inflačních datech byl dvakrát silnější než obvykle. Kvartální expirace opcí na Deribitu je 25. 12. Nová konkrétní geopolitická událost, kterou by potvrdily dva zdroje do 72 h a která by se týkala krypta, v datech není.
- ⛓️ On-chain: ↑ 26 % · → 32 % · ↓ 42 %. Stablecoinů v oběhu ubylo o 0,7 % za 7 dní a 1,19 % za 30 dní ($278,5 mld.), kapitál tedy odtéká. TVL Cardana je $0,04 mld. a za 30 dní kleslo o 18,65 % (DefiLlama). Titulek „Cardano fees surge 75 %“ (Kriptofoni, 23. 12.) jsem neověřil z druhého zdroje.
- 📜 Historie (základ): ↑ 28,4 % · → 32,5 % · ↓ 39,1 % (n = 3271; 7 dní: ↑ 29,1 % · → 37,2 % · ↓ 33,7 %, n = 3294).

Vyřazené vrstvy: žádné. layer_track_record je zatím prázdný, takže žádná vrstva nemá ❌. Všechny vrstvy mají nízkou jistotu, proto mají stejnou váhu. Celek = 0,5 × historie + 0,5 × průměr vrstev.

## Scénáře 30 dní
1. Pokračování v pásmu (32 %): $0.1187 – $0.1428. Spouštěč: sváteční nízká likvidita a cena osciluje kolem POC $0.130 mezi VAL $0.1246 a týdenním maximem $0.1361. Zneplatní ho denní close mimo pásmo.
2. Medvědí pokračování (32 %): $0.100 – $0.1187. Spouštěč: cena ztratí liquidity pool $0.1192 a 52týdenní minimum $0.1137, k tomu jestřábí data (NFP 8. 1. 2027) nebo vyšší nacenění zvýšení sazeb. Zneplatní ho denní close zpět nad $0.1246.
3. Býčí průraz (28 %): $0.1428 – $0.187 (horní mez = 90. percentil 4týdenního pásma). Spouštěč: denní close nad $0.1342 (VAH) a $0.1361, pak nad $0.1428. Pomohlo by vymačkání shortů při záporném fundingu nebo chladnější lednová data. Zneplatní ho návrat pod $0.1301 nebo denní close pod $0.1246.
4. Šok (8 %): $0.080 – $0.100, tedy pod 10. percentil 4týdenního pásma ($0.0999). Spouštěč: výprodej akcií, makro překvapení nebo hack na křehkém trhu. Zneplatní ho stabilizace nad $0.1137.

## Klíčová data a události v horizontu
- 24. 12.: projev guvernéra BOJ Uedy. 25. 12.: Tokyo Core CPI a čtvrtletní expirace opcí BTC/ETH na Deribitu (09:00 SEČ).
- 23. 12.: výsledek Core PCE (prognóza 0,2 % m/m) v datovém listu chybí. Kalendář na příští týden se nenačetl (HTTPError).
- 8. 1. 2027: NFP (podle verdiktů desku). Lednové CPI je pravděpodobně v polovině měsíce, datum jsem neověřil.
- 27. 1. 2027: FOMC, už mimo 30denní horizont (Kalshi ~82 % na zvýšení).
- Cardano: Leios má mainnet release candidate, datum hard forku jsem neověřil.

## Spolehlivost
Zatím málo dat: layer_track_record je prázdný a žádná predikce ADA ještě nebyla vyhodnocena.
FAKTA (se zdrojem): ceny, úrovně, funding, F&G, stablecoiny, TVL, křehkost a události z datového listu z 23. 12. 2026. Rozhodnutí Fedu a kurz Kalshi z coinpaper.com a longbridge.com. Titulky z narrative_log a events.
ODHAD: všechny pravděpodobnosti vrstev a scénářů. Odchylky od základu jsou malé (≤ 4 p. b.), protože žádná vrstva nemá silnou a nezávislou asymetrii.
Nejde o finanční poradenství.
