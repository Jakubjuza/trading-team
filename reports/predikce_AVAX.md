# 🔮 AVAX – predikce ceny (1. 1. 2027, cena $5,51)

Celkově 7 dní: ↑ 29 % · → 38 % · ↓ 34 %   (růst = nad $5,73, pokles = pod $5,29; práh ±4,14 %)
Celkově 30 dní: ↑ 29 % · → 34 % · ↓ 37 %   (růst = nad $5,99, pokles = pod $5,06; práh ±8,75 %)
Kam se přiklání většina: k medvědímu výhledu. Fear & Greed je 19, Extreme Fear (alternative.me, průměr za 30 dní 10,2) a 🌡️ nálada 17, silně medvědí (research/mood_log.jsonl, 1. 1.). Deriváty jsou neutrální: funding AVAX na Hyperliquid je za 7 dní −2,2 % p.a., za 24 h +7,4 % p.a. Predikční trh na cenu AVAX ani cílové ceny analytiků jsem dnes neověřil. Kalshi má trh na FOMC 27. 1. 2027 ([kalshi.com](https://kalshi.com/markets/kxfeddecision/fed-decision-in-jan-2027/kxfeddecision-27jan)), aktuální kurz jsem ve výsledcích vyhledávání neviděl.

> Celek = historický základ. Všechny vrstvy mají v `layer_track_record` verdikt ❌ (n = 40), takže jsou z celku **vyřazené**. Odhady vrstev se zapisují a dál měří.
> Datový list je z ranního běhu GitHub Actions (1. 1. 2027, 13:59 UTC). Živý factsheet v sandboxu nejde spustit, protože chybí ccxt. Cena v podkladu ($5,507) je denní close z 31. 12. Hodinová svíčka v datovém listu už byla na $5,622.

## Podle vrstev (30 dní)
- 📈 Indikátory (vyřazené): ↑ 26 · → 33 · ↓ 41. Denní trend je dolů: cena je pod EMA20 1D (5,79), EMA50 (6,37) i EMA200 (7,90, −29,8 %), RSI 1D je 39,7. Týden je pod EMA21 (sklon −9,6 % za 4 týdny) a měsíc pod SMA10. Cena je 4,7 % z 52týdenního rozpětí nad dnem 5,04. Proti tomu stojí hodinový odraz (RSI 1H 60,9, cena v horních 93 % 20hodinového rozpětí). Odhad delty za 24 h je ale −62,5 % objemu.
- 👥 Tradeři a deriváty (vyřazené): ↑ 29 · → 34 · ↓ 37. Funding je neutrální a OI na Hyperliquid je malé, 10,2 mil. USD. Order book má převahu nabídek (+0,25 v pásmu 1 %), ale jen na jedné burze a s malou hloubkou (36 tis. USD). Opce na AVAX nejsou. Jasná asymetrie tu není, proto vrstva zůstává u základu.
- 💬 Sentiment a o čem se mluví (vyřazené): ↑ 30 · → 33 · ↓ 37. F&G 19 (před týdnem 15) a nálada 17 jsou extrémně nízko. To je spíš kontrariánský kontext, proto vrstva zůstává téměř u základu. Titulky za 72 h: 3 pozitivní a 9 negativních (mood_log). V scout.json AVAX zmíněný není. Radar vyprávění dává smíšené signály: titulek o možném dnu BTC (+) a odliv z BTC ETF −32,3 mil. USD 31. 12. podle SoSoValue přes @wublockchainenglish (−).
- 🏦 Makro a ekonomická politika (vyřazené): ↑ 25 · → 33 · ↓ 42. US10Y je na 5,20 % (+3,4 % za 5 dní) a DXY na 107,44 nad MA50. QQQ je za 5 dní −2,2 % a pod MA50 (yfinance). Korelace AVAX s QQQ za 30 dní je 0,59. Titulky z 30.–31. 12. hlásí jestřábí zápis z FOMC a další zvýšení sazeb: Cointelegraph „Fed officials float larger rate hikes“, Bloomberg „US Futures Slump as Surging Copper, Oil Reignite Inflation Fears“ (datový list, events).
- 🌍 Geopolitika a události (vyřazené): ↑ 26 · → 33 · ↓ 41. 31. 12. zavedl Trump 15% clo na rafinovanou měď (Bloomberg, 1310 WIBA) a zvažuje údery na Írán (CoinDesk „NYE day massacre“). Obojí je v datovém listu s titulky ≤ 72 h. 🧊 Křehkost K = +0,57 („křehký“): špatné zprávy se dotahují (+1,07), dobré se smažou (−0,79). FOMC 27. 1. padá do horizontu. Kalendář v datovém listu selhal (HTTPError).
- ⛓️ On-chain (vyřazené): ↑ 27 · → 33 · ↓ 40. TVL Avalanche je 0,41 mld. USD (za 7 dní −3,9 %, za 30 dní −4,4 %, DefiLlama). Stablecoiny celkem jsou na 278,1 mld. USD (za 30 dní −0,86 %). TokenPost 31. 12. píše, že Avalanche vede top 10 odlivů ze stakingu.
- 📜 Historie (základ): ↑ 29,1 · → 33,6 · ↓ 37,3 (n = 2234). Za 7 dní ↑ 28,7 · → 37,5 · ↓ 33,8 (n = 2257).

## Scénáře 30 dní
1. Býčí průraz (26 %): $5,99 – $7,26. Spouštěč: denní close nad 6,115 (high minulého týdne) a nad horním prahem, návrat nad EMA20 1D 5,79. Zneplatní ho denní close pod 5,48 (likvidita pod cenou).
2. Pokračování v pásmu (34 %): $5,06 – $5,99. Spouštěč: žádná nová zpráva a čekání na FOMC 27. 1., cena kolem POC za 7 dní 5,76. Zneplatní ho close mimo pásmo.
3. Medvědí pokračování (28 %): $4,50 – $5,06. Spouštěč: ztráta 52týdenního dna 5,04 a kulaté úrovně 5,0, jestřábí FOMC nebo další růst výnosů. Zneplatní ho close nad 5,87 (VAH).
4. Šok (12 %): $3,89 – $4,50. Spouštěč: prudký výprodej BTC (Cointelegraph 31. 12.: „Bitcoin battles for $50K“) nebo šok z cel či Íránu na křehkém trhu. Zneplatní ho rychlý návrat nad 5,04.

Pásma vycházejí z percentilů v sekci `scenarios`: 10. percentil za 4 týdny je 4,50, 90. percentil 7,26 a 10. percentil za 13 týdnů 3,89.

## Klíčová data a události v horizontu
- 27. 1. 2027: FOMC. Titulky hlásí jestřábí zápis a úvahy o dalším zvyšování sazeb.
- CME gap −2,88 % (pátek 5,912 → neděle 5,742) zatím není zavřený. Historicky se do 5 dní zavře 83 % gapů (n = 95), náhodná úroveň ale 64 %, takže to je slabá informace.
- Otevření NYSE 1. 1. je svátek. Podle `sessions` přináší otevření historicky větší rozkmit (1,31×), ne směr.
- Unlocky a upgrady Avalanche s datem v lednu jsem dnes neověřil.

## Spolehlivost
Za 40 vyhodnocení žádná vrstva nepřekonala základ. Skill proti základu: technika −0,061, tradeři −0,022, sentiment −0,010, makro 0,000, geopolitika +0,014, on-chain +0,010. Všechny mají verdikt ❌, proto celková predikce = historický základ.
FAKTA: čísla z datového listu (ranní běh Actions), z logů desku a z titulků s uvedeným zdrojem. ODHAD: rozložení pravděpodobností vrstev a scénářů.
Nejde o finanční poradenství.
