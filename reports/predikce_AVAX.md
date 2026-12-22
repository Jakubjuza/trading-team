# 🔮 AVAX – predikce ceny (22. 12. 2026, $5,98)
Celkově 7 dní: ↑ 28 % · → 37 % · ↓ 35 %   (růst = nad $6,22, pokles = pod $5,74; práh ±4,07 %)
Celkově 30 dní: ↑ 29 % · → 34 % · ↓ 37 %   (růst = nad $6,49, pokles = pod $5,50; práh ±8,6 %)

Kam se přiklání většina: konsenzus k ceně AVAX jsem neověřil. Trh na Polymarketu ani Kalshi pro AVAX jsem nenašel, veřejné cílové ceny analytiků taky ne. Tradeři na Hyperliquidu jsou mírně v shortu: funding −7,3 % p.a., 24h průměr −10,7 % p.a., 7denní průměr +0,8 % p.a. (`derivatives`). Fear & Greed je 14 (Extreme Fear, před týdnem 6). Na lednovém FOMC (27. 1. 2027) stojí zvýšení o 25 b. b. 84 ¢ a beze změny 17 ¢ ([Robinhood](https://robinhood.com/us/en/prediction-markets/economics/events/fed-rate-decision-in-january-2027-jan-27-2027/), staženo 22. 12., stránka neukazuje časové razítko).

Cena a prahy jsou z podkladu `predictions.py prepare`: svíčky ze zálohy, poslední close 20. 12. 2026 = $5,976. **Datový list je ze včerejška (záloha z GitHub Actions, 21. 12. 2026 13:33 UTC).** Živý datový list v sandboxu selhal. Pozor: 21. 12. odpoledne byl AVAX už na $5,80 (`structure` 1h), tedy 2,9 % pod referenční cenou a jen 1 % nad hranicí poklesu pro 7 dní.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 26 % · → 34 % · ↓ 40 % – 1D i 4H trend dolů, 4H na 0 % 20svíčkového rozpětí, 1H LH+LL, RSI 1D 45,8 / 4H 40,4. Cena je pod EMA50 ($6,73) i EMA200 ($8,15), týden pod EMA21 (sklon −9,5 %/4 t.), měsíc pod SMA10, 52týdenní pozice 9 % (`structure`, `scenarios.state`). Hlavní důvod sklonu dolů je, že 21. 12. byla cena už $5,80. Na 7 dní je tato vrstva nejsilnější: ↑ 23 · → 35 · ↓ 42 (jistota střední). Režim týden/měsíc se jako směrový signál v testu nepotvrdil.
- 👥 Tradeři a deriváty: ↑ 30 % · → 34 % · ↓ 36 % – záporný funding znamená mírně přeplněné shorty a v order booku převažují bidy (imbalance +0,33 v 1 %). Proti tomu stojí prodejní delta za 24 h (−27,5 % objemu) a pokles o 5,6 % za 24 h. OI je malé ($9,4 mil.) a jde jen o jeden snímek. Opce na AVAX nejsou. Asymetrie je slabá.
- 💬 Sentiment a o čem se mluví: ↑ 31 % · → 34 % · ↓ 35 % – Fear & Greed 14, 30denní průměr 9,5 (kontrariánský kontext). 🌡️ Nálada 21 („medvědí“), roste ze 17 (19. 12.). 📡 Radar od 19. 12.: vážený součet +18 (převaha býčích), od 21. 12. ale −4. K minci vyšel titulek „UAE Puts National ID, Court Records and Remittances on Avalanche“ (eGamers.io, 19. 12., `events.news`). V `scout.json` AVAX není.
- 🏦 Makro a ekonomická politika: ↑ 28 % · → 34 % · ↓ 38 % – Fed je jestřábí a na leden trh čeká zvýšení (Robinhood 84 ¢). Rozhodnutí 27. 1. ale padne až po 30denním horizontu. DXY 106,2 nad MA50, US10Y 4,98 %. Proti tomu VIX klesl na 17,4 (−29 % za 5 dní) a QQQ přidal 5,8 % za 5 dní. AVAX má s QQQ korelaci 0,72 (`macro`). 23. 12. vychází Core PCE (prognóza 0,2 %, minule 0,3 %) a finální HDP.
- 🌍 Geopolitika a události: ↑ 27 % · → 33 % · ↓ 40 % – 🧊 křehkost K +0,49 („křehký“, před týdnem +0,26): špatné zprávy se dotahují (+0,94), dobré se smažou (−0,84) (`fragility`). V titulcích: „Oil Extends Advance as Iran Steps Up Tanker Attacks in Mideast“ (Bloomberg, 21. 12.) a Trumpova 50% cla na kanadské automobily (Yahoo Finance, 19. 12.). Druhý zdroj ≤ 72 h jsem neověřil, proto jen malá váha. Kalendář ForexFactory na příští týden se nenačetl.
- ⛓️ On-chain: ↑ 28 % · → 33 % · ↓ 39 % – stablecoiny $279,1 mld. (−0,7 % za 7 dní, −0,9 % za 30 dní = mírný odliv). TVL Avalanche $0,41 mld. (+0,3 % za 7 dní, −2,2 % za 30 dní) (DefiLlama, `onchain`). Titulek „Bitcoin slips below $46k after $900M in weekly ETF outflows“ (Cointelegraph, 21. 12.). Aktuální prosincové toky do AVAX ETF jsem neověřil.
- 📜 Historie (základ): ↑ 29,3 % · → 33,7 % · ↓ 37,0 % (n = 2223). Pro 7 dní ↑ 28,8 % · → 37,4 % · ↓ 33,8 % (n = 2246).

Vyřazené vrstvy: žádné (`layer_track_record` je zatím prázdný). Všechny AI vrstvy mají nízkou jistotu, jen technika na 7 dní střední. `final` = 0,5 × historie + 0,5 × vážený průměr vrstev.

## Scénáře 30 dní
1. Býčí průraz (28 %): $6,49 – $8,41 · spouštěč: denní close nad $6,21 (maximum minulého týdne) a pak nad $6,49, mírný PCE 23. 12. nebo oznámení data obchodování REX-Osprey AVAX + Staking ETF (registrace účinná od 18. 12. 2026, datum obchodování neoznámeno – [Coinranking, 13. 12.](https://coinranking.com/news/avalanche-avax-etf-registration-takes-effect-december-18-2026)) · zneplatní: denní close pod $5,74
2. Pokračování v pásmu (34 %): $5,50 – $6,49 · spouštěč: sváteční tenká likvidita, cena kolísá kolem POC 7d ($5,63) a $6,00 · zneplatní: close nad $6,49 nebo pod $5,50
3. Medvědí pokračování (29 %): $4,65 – $5,50 · spouštěč: ztráta minima minulého týdne ($5,44) a VAL ($5,46), další odlivy z BTC ETF, horký PCE · zneplatní: denní close zpět nad $5,98
4. Šok (9 %): $3,88 – $4,65 · spouštěč: prolomení 52týdenního minima ($5,04), kapitulace BTC nebo geopolitický šok (Írán, ropa) · zneplatní: týdenní close nad $5,04

Krajní body pásem jsou z percentilů v sekci `scenarios`: 4 týdny 10. percentil $4,65 a 90. percentil $8,41, 13 týdnů 10. percentil $3,88.

## Klíčová data a události v horizontu
- út 22. 12. 16:00 (Praha): CB Consumer Confidence (prognóza 101,6)
- st 23. 12. 14:30: Core PCE m/m (prognóza 0,2 %), finální HDP q/q (4,3 %)
- čt 24. 12. 02:05: projev guvernéra BOJ Uedy
- pá 25. 12. 09:00: čtvrtletní expirace opcí BTC/ETH na Deribitu, svátky a tenká likvidita
- CME gap z 21. 12. ($6,07 → $5,97, −1,65 %) zatím není vyplněný. Historicky se do 5 dnů vyplnilo 83 % gapů, náhodná úroveň se zasáhne v 64 % případů (`sessions`).
- 27. 1. 2027 FOMC: mimo 30denní horizont, ale trh ho bude nacenovat předem
- REX-Osprey AVAX + Staking ETF: datum zahájení obchodování zatím není oznámené

## Spolehlivost
Úspěšnost dosavadních predikcí: zatím málo dat (`layer_track_record` je prázdný), takže `final` je omezený na max. 0,65 a historie má váhu 0,5.
FAKTA (se zdrojem): ceny, indikátory, funding, order book, makro, on-chain a křehkost jsou z datového listu z 21. 12. Fed odds jsou z Robinhoodu a ETF registrace z Coinrankingu. ODHAD: všechny pravděpodobnosti vrstev a scénářů. Hlavní nejistota je, kde je cena teď: datový list je den starý a cena byla 21. 12. blízko hranice poklesu pro 7 dní.
Nejde o finanční poradenství.
