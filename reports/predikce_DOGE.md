# 🔮 DOGE – predikce ceny (20. 12. 2026, referenční cena $0.047942)

Celkově 7 dní: ↑ 32,0 % · → 37,4 % · ↓ 30,6 %   (růst = nad $0.050589, pokles = pod $0.045434; práh ±5,52 %)
Celkově 30 dní: ↑ 30,7 % · → 33,5 % · ↓ 35,8 %   (růst = nad $0.053583, pokles = pod $0.042895; práh ±11,77 %)
Kam se přiklání většina: Na trhu převládá strach. Fear & Greed je 12 (Extreme Fear), průměr za 30 dní 9,4 (alternative.me, datový list 19. 12.), a 🌡️ nálada 17, tedy silně medvědí (mood_log 19. 12.). Funding na Hyperliquid je +11 % p.a., za 7 dní +2,4 % p.a., takže longy nejsou přeplněné. Podle [24/7 Wall St. (Webull, 30. 11.)](https://www.webull.com/news/16013563159061504) skončí DOGE na konci prosince 2026 pravděpodobně mezi 5 a 7 centy. Grok tam uvádí základ 6,2 c v rozpětí 4,8–8,5 c. Polymarket, Kalshi ani long/short z CoinGlass jsem neověřil. Stránky Public.com a Kalshi News se nenačetly, protože povolení nebylo včas potvrzeno.

> **Referenční cena a stáří dat:** Prahy vycházejí z denního close 18. 12. ($0.047942). Svíčky jsou ze zálohy predict_input, protože živá burzovní data v sandboxu nejdou. **Datový list je z 19. 12. ráno** (GitHub Actions 11:00 UTC). V něm je 1H close $0.05027, tedy 4,9 % nad referencí a jen 0,6 % pod prahem 7denního růstu. Scout (CoinGecko, 20. 12. 05:21 UTC) ukazuje $0.0493651, tedy +3,0 % nad referencí. Proto AI vrstvy začínají od výchozího bodu z normálního modelu, který počítá od ~$0.0494 (σ 4,72 %/den, mírný medvědí drift podle base_rates). Pro 7 dní to dává ~↑39/→33/↓28, pro 30 dní ~↑34/→33/↓33. Vrstva Historie zůstává na `base_rates` a táhne celek k neutrálu.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 32 · → 33 · ↓ 35 (střední; 7d ↑38/→33/↓29). Denní graf klesá (LH+LL) a cena je 38 % pod EMA200, RSI 1D 40,9. Týdenní graf je pod EMA21 se sklonem −11,6 % za 4 týdny, RSI 31, cena je na 5 % 52týdenního rozpětí. Krátkodobě je ale silný odraz: 1H HH+HL a RSI 74,8 (překoupeno), 4H na 100 % rozpětí 20 svíček, delta za 24 h +34 % objemu. Nad cenou chybí zásoby likvidity, pod cenou leží $0.0476–0.0481 (datový list, levels).
- 👥 Tradeři a deriváty: ↑ 33 · → 34 · ↓ 33 (nízká; 7d ↑38/→34/↓28). Funding na Hyperliquid je +11 % p.a. (24 h +9,7 %, 7 dní +2,4 %) a roste, ale nepřehřívá se. OI je $19,3 mil. (jen snímek). Za 24 h cena +9,8 %. V order booku převažují asky do 0,5 % (imbalance −0,37), do 1 % je kniha vyrovnaná. Opce pro DOGE nejsou. Cílové pásmo 24/7 Wall St. 5–7 c leží nad dnešní cenou, ale je ze 30. 11., kdy DOGE stál na 5,8 c.
- 💬 Sentiment a o čem se mluví: ↑ 33 · → 33 · ↓ 34 (nízká; 7d ↑38/→33/↓29). F&G je 12 a nálada 17, což jsou extrémy, které fungují kontrariánsky, ale signál to není. 📡 Radar za 17.–20. 12. je celkem +22,5, ale táhnou ho „Analytici (Google News)“ s úspěšností jen 48 % (235/492). Zdroje s n ≥ 10 a úspěšností nad 55 % (CoinDesk, @WatcherGuru, @wublockchainenglish, @glassnode, @cointelegraph, The Block) dávají dohromady −2, tedy mírně medvědí. DOGE má ve scoutu 2 zmínky za 24 h, 3,5× víc než obvykle, ale jen z jednoho zdroje (24/7 Wall St.). Trending na CoinGecko DOGE není.
- 🏦 Makro a ekonomická politika: ↑ 32 · → 33 · ↓ 35 (střední; 7d ↑39/→33/↓28). Krátkodobě se nálada zlepšuje: VIX 17,4 (za 5 dní −25 %), QQQ za 5 dní +5,8 %, ale pořád pod MA50. Korelace DOGE s QQQ je 0,65. Proti tomu stojí DXY 106,3 nad MA50, US10Y 4,98 % a titulky „FOMC recap: Hawkish statement“ (Forex.com, 17. 12.) a „Traders brace for more rate hikes as ECB and BoE flag inflation risks“ (Reuters, 17. 12.) z datového listu.
- 🌍 Geopolitika a události: ↑ 32 · → 33 · ↓ 35 (nízká; 7d ↑37/→33/↓30). 🧊 Křehkost K +0,39 znamená křehký trh: špatné zprávy se dotahují (+0,58), dobré se smažou (−0,69). Válka s Íránem se objevuje v titulcích Investing.com (19. 12.) a EnergyNow (17. 12.). EU zakázala KuCoin a odřízla krypto sektor Kyrgyzstánu v 22. balíku sankcí (Cryptonews 19. 12., CoinDesk 17. 12.). Blíží se svátky s nízkou likviditou a 25. 12. je čtvrtletní expirace opcí BTC/ETH. Kalendář na příští týden se nenačetl (HTTPError).
- ⛓️ On-chain: ↑ 31 · → 33 · ↓ 36 (nízká; 7d ↑37/→33/↓30). Stablecoiny jsou na 278,8 mld. USD, za 7 dní −0,75 % a za 30 dní −1,98 % (DefiLlama), takže kapitál odtéká. Spotové DOGE ETF mají od 26. 10. nulové toky kromě odtoku ~$409 tis. 19. 11. (SoSoValue podle [24/7 Wall St.](https://www.webull.com/news/16013563159061504)). Data přímo ze sítě DOGE nemám.
- 📜 Historie (základ): 7d ↑ 25,9 · → 41,9 · ↓ 32,3; 30d ↑ 29,3 · → 33,8 · ↓ 36,9 (n ≈ 3 270 dní při stejné volatilitě).

Celek = 0,5 × historie + 0,5 × vážený průměr AI vrstev (váhy podle jistoty 2/1/1/2/1/1). `layer_track_record` je zatím prázdný, takže se žádná vrstva nevyřazuje. Strop 0,65 se neuplatnil.

## Scénáře 30 dní
1. Býčí průraz (29 %): $0.0536 – $0.0739. Spouštěč: denní close nad high minulého týdne $0.05107 a nad $0.0536, BTC udrží odraz nad ~$47k, short squeeze z extrémního strachu. Zneplatní ho denní close pod $0.0454.
2. Pokračování v pásmu (34 %): $0.0429 – $0.0536. Spouštěč: sváteční nízká likvidita a funding u nuly. Zneplatní ho close nad $0.0536 nebo pod $0.0429.
3. Medvědí pokračování (29 %): $0.0349 – $0.0429. Spouštěč: ztráta 52týdenního minima $0.04182, jestřábí Fed, pokles BTC, nulové toky do ETF. Zneplatní ho týdenní close nad $0.0511.
4. Šok (8 %): $0.025 – $0.0349. Spouštěč: pád pod 10. percentil 4týdenního pásma ($0.0349), tedy kapitulace BTC, hack nebo regulační či geopolitický šok. Zneplatní ho rychlý návrat nad $0.040.

Pásma $0.0349 a $0.0739 jsou 10. a 90. percentil 4týdenního rozpětí (datový list, scenarios).

## Klíčová data a události v horizontu
- 25. 12. 08:00 UTC: čtvrtletní expirace opcí BTC/ETH na Deribitu (datový list).
- 27. 12.: vyhodnocení 7denního horizontu.
- Konec roku a svátky: nízká likvidita. CME gap je uzavřený (datový list).
- Leden 2027: zasedání FOMC. Datum ani pravděpodobnost z FedWatch nebo Kalshi jsem v tomto běhu neověřil.
- 17. 1. 2027: vyhodnocení 30denního horizontu.

## Spolehlivost
`layer_track_record` je zatím prázdný, takže dat je zatím málo. První predikce DOGE (19. 12.) ještě není vyhodnocená.
FAKTA: čísla ze sekcí datového listu z 19. 12. ráno, z research/scout.json (20. 12.), z mood_log a narrative_log a z článku 24/7 Wall St. ze 30. 11. (odkaz výše).
ODHAD: všechny pravděpodobnosti vrstev a scénářů. Odchylky vrstev od výchozího bodu jsou ±1–2 p. b., protože fakta se navzájem ruší: krátkodobý odraz a extrémní strach proti dennímu a týdennímu sestupnému trendu, odtoku stablecoinů a jestřábím centrálním bankám.
Nejde o finanční poradenství.
