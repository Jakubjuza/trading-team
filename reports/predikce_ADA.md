# 🔮 ADA – predikce ceny (2. 1. 2027, cena $0,1225)

> Základ predikce je denní close 1. 1. 2027 ($0,12246). **Datový list je z ranního běhu GitHub Actions** (2. 1. 2027, ~12:40 UTC), protože živý datový list v sandboxu nejde spustit. V té chvíli byla cena už $0,1179 (1H close 11:00 UTC), tedy **−3,7 % pod základem** a jen ~0,7 % nad 7denním prahem poklesu $0,1171. Celek to podle pravidel nemění (všechny vrstvy ❌ → celek = historie), pro 7 dní je to ale hlavní riziko směrem dolů.

Celkově 7 dní: ↑ 29,1 % · → 37,2 % · ↓ 33,7 %   (růst = nad $0,1281, pokles = pod $0,1171; práh ±4,59 %)
Celkově 30 dní: ↑ 28,3 % · → 32,4 % · ↓ 39,3 %   (růst = nad $0,1344, pokles = pod $0,1116; práh ±9,74 %)
Kam se přiklání většina: měřitelný konsensus chybí. Funding na Hyperliquid je −95 % p.a. (24h průměr −38 %, 7d −18 %), takže shorty jsou přeplněné (datový list, derivatives). Cíle v článcích: 247wallst (26. 12. 2026) dává na konec ledna $0,10 / $0,14 / $0,19 (medvěd / základ / býk), CoinEdition (31. 12. 2026) bere close nad $0,135 jako býčí a pod $0,12 jako medvědí signál s cílem $0,111. Trh Polymarketu nebo Kalshi na ADA pro leden 2027 jsem nenašel.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 24 · → 28 · ↓ 48 % (střední jistota). Trend je dolů na 1H, 4H i 1D, denní swingy tvoří LH+LL. Cena je 36 % pod 1D EMA200, týden je pod EMA21 (sklon −11,5 %/4 t.) a měsíc pod SMA10. Cena leží 2,7 % nad spodkem 52týdenního rozpětí (minimum $0,1137). Order flow: delta za 24 h −28 % objemu při 2× vyšším objemu. Proti tomu mluví přeprodanost na 1H (RSI 26,8). Vše z datového listu: structure, scenarios.state, orderflow.
- 👥 Tradeři a deriváty: ↑ 30 · → 32 · ↓ 38 % (nízká). Funding −95 % p.a. a prémie −0,16 % ukazují přeplněné shorty, což dává riziko squeeze. Order book má na 0,5 % převahu bidů (imbalance 0,63). Měřeno ale jen na jedné burze, OI na Hyperliquid je malé (17 mil. $) a nemá historii. Opce pro ADA na Deribitu nejsou.
- 💬 Sentiment a o čem se mluví: ↑ 28 · → 32 · ↓ 40 % (nízká). Fear & Greed je 12 (Extreme Fear, 30denní průměr 10,2). 🌡️ nálada je 17, silně medvědí (mood_log 2. 1.). Titulky jsou negativní, např. „Why is Cardano price down 8.3% today?“ (Traders Union, 2. 1.) a Gemini řadí ADA mezi nejhorší altcoiny roku 2026 (scout.json). Zmínky v médiích jsou nízké (n24 = 1, není hot). 📡 radar vyprávění se týká BTC, ne ADA. Extrémní strach beru jako kontrariánský kontext, ne signál.
- 🏦 Makro a ekonomická politika: ↑ 25 · → 32 · ↓ 43 % (nízká). DXY 107,4 je nad MA50 (+1 % za 5 dní), US10Y je 5,2 % a roste, QQQ je pod MA50 (−2,2 % za 5 dní) a VIX 17,7 stoupá (+12,8 % za 5 dní). Korelace ADA s QQQ je 0,55 (datový list, macro). Ostatní agenti dnes uvádějí u Kalshi ~88 % na zvýšení sazeb o 25 bb na FOMC 26.–27. 1. Sám jsem to neověřoval.
- 🌍 Geopolitika a události: ↑ 26 · → 32 · ↓ 42 % (nízká). 🧊 Trh je křehký (K +0,37, před týdnem +0,58): špatné zprávy se dotahují (+0,64), dobré se smažou (−0,80). Kalendář na příští týden se nenačetl (HTTPError). Pro ADA je konkrétní hlasování DRepů o stropu výdajů z pokladny 520 mil. ADA s termínem 9. 1. 2027 (247wallst). Spotové ADA ETF v USA podle CryptoSlate (11. 8. 2026) nemá aktivní žádost, protože Grayscale ji stáhl 7. 8. 2026.
- ⛓️ On-chain: ↑ 25 · → 32 · ↓ 43 % (nízká). TVL Cardana podle DefiLlama klesl za 30 dní o 26,8 % (za 7 dní −9,1 %). Stablecoiny celkem 278,4 mld. $ (−0,67 % za 30 dní), tedy bez přítoku kapitálu.
- 📜 Historie (základ): ↑ 28,3 · → 32,4 · ↓ 39,3 % (n = 3281, stejná volatilita).

Vyřazené z celku: technika, tradeři, sentiment, makro, geopolitika, on-chain i historie. Všechny mají po 48 vyhodnoceních verdikt ❌. Celek proto = historický základ.

## Scénáře 30 dní
1. Medvědí pokračování (34 %): $0,095 – $0,1116 · spouštěč: denní close pod 52týdenním minimem $0,1137, tlak z makra (NFP 8. 1., CPI 13. 1.) · zneplatní: denní close nad $0,128
2. Pokračování v pásmu (33 %): $0,1116 – $0,1344 · spouštěč: obrana zóny $0,113–0,118 a funding se vrátí k nule · zneplatní: close mimo pásmo
3. Býčí odraz / short squeeze (28 %): $0,1344 – $0,165 · spouštěč: denní close nad $0,135 (CoinEdition) při fundingu −95 % p.a., cíle 50D EMA ~$0,141 a 90. percentil 4 týdnů $0,164 · zneplatní: návrat pod $0,1176
4. Šok / kapitulace (5 %): $0,075 – $0,095 · spouštěč: jestřábí překvapení na FOMC 26.–27. 1. nebo kapitulace BTC v křehkém trhu · zneplatní: udržení nad $0,0988 (10. percentil 4 týdnů)

## Klíčová data a události v horizontu
- 8. 1. NFP, 13. 1. CPI, 26.–27. 1. FOMC. Data převzatá z kontextu desku; kalendář datového listu na příští týden selhal.
- 9. 1. 2027: termín hlasování DRepů o stropu výdajů z pokladny Cardana 520 mil. ADA (247wallst, 26. 12. 2026).
- Úrovně: likvidita nad cenou $0,1238 / $0,1281 / $0,1311. POC za 7 dní je $0,1292. Pod cenou žádné likviditní body (levels).

## Spolehlivost
Všech 7 vrstev má po n = 48 vyhodnoceních verdikt ❌. Brier je 0,610–0,657 a nejlepší „skill“ proti základu je +0,015 (geopolitika), takže vrstvy zatím nepřidávají hodnotu a celek = historie (layer_track_record).
FAKTA (se zdrojem): ceny, úrovně, funding, F&G, TVL, makro a křehkost z datového listu 2. 1. 12:40 UTC, nálada z mood_log, cíle a termín hlasování z 247wallst a CoinEdition, stav ETF z CryptoSlate.
ODHAD: pravděpodobnosti vrstev a scénářů.
Zdroje: [247wallst](https://247wallst.com/investing/cryptocurrency/2026/12/26/cardano-price-prediction-for-january-2027/), [CoinEdition](https://coinedition.com/cardano-price-prediction-can-ada-start-2027-with-a-breakout-above-0-135/), [CryptoSlate](https://cryptoslate.com/cardano-finally-cleared-the-sec-shortcut-for-a-spot-etf-but-its-last-remaining-sponsor-quit-two-days-too-early/).
Popis, ne signál. Nejde o finanční poradenství.
