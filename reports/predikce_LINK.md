# 🔮 LINK – predikce ceny (20. 12. 2026, 7,83 $)
Celkově 7 dní: ↑ 34 % · → 35 % · ↓ 31 %   (růst = nad 8,18 $, pokles = pod 7,49 $; práh ±4,52 %)
Celkově 30 dní: ↑ 34 % · → 35 % · ↓ 31 %   (růst = nad 8,58 $, pokles = pod 7,14 $; práh ±9,57 %)
Kam se přiklání většina: ověřitelný konsenzus k LINK chybí (Polymarket/Kalshi ani cílové ceny analytiků se zdrojem jsem nenašel). Funding na Hyperliquid je +11 % p.a. (7denní Ø 9,6 %), tedy mírná převaha longů bez přeplnění. Fear & Greed je 12 (Extreme Fear, alternative.me) a trh jako celek je medvědí.

Cena a prahy: podklad `predictions.py prepare` (poslední denní close 18. 12.). Datový list je z ranního běhu GitHub Actions 19. 12. 2026 v 11:00 UTC. LINK byl tehdy na 7,998 $, tedy o 2 % nad cenou podkladu. Živá data v sandboxu nebyla k dispozici.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 31 % · → 35 % · ↓ 34 % (střední jistota). Denní graf je v sestupném trendu (LH+LL, pod EMA50 8,85 $ i EMA200 10,16 $). Týden je pod EMA21 se sklonem −8,2 % a RSI 36. Cena je 85 % pod maximem a 10 % nad 52týdenním dnem 6,91 $. Proti tomu jde krátkodobý odraz: 1H HH+HL, RSI 4H 69,5, 4H na 92 % rozpětí (datový list, `structure`/`scenarios`). V 7denním horizontu odraz převažuje: ↑ 35 · → 34 · ↓ 31.
- 👥 Tradeři a deriváty: ↑ 34 · → 35 · ↓ 31 (= základ, nízká jistota). Funding +11 % p.a. je neutrální až mírně long. OI 26,8 mil. $ je jen snímek. Order book je do 0,5 % na straně bidů (imbalance 0,63), ale jde o jednu burzu. Opce na LINK nejsou (Deribit jen BTC/ETH). Predikční trhy ani cílové ceny nemám ověřené.
- 💬 Sentiment a o čem se mluví: ↑ 37 · → 34 · ↓ 29 (nízká jistota). F&G je 12 (před týdnem 7, 30denní Ø 9,4). Extrémní strach beru jako kontrariánský kontext. 🌡️ Nálada 17 je „silně medvědí“ (mood_log 19. 12.). 📡 Radar ukazuje u analytiků smíšené titulky (Cowen „bottom process has begun“ × McGlone „10K BTC“). Zmínky o LINK ve scout.json nejsou.
- 🏦 Makro a ekonomická politika: ↑ 34 · → 35 · ↓ 31 (= základ, nízká jistota). VIX klesl na 17,4 (−25 % za 5 dní) a QQQ přidal +5,8 % za 5 dní (korelace s LINK 0,66). Proti tomu stojí DXY 106,3 nad MA50 a US10Y 4,98 %. Režim je neutrální (`macro`). Podle titulku z 17. 12. ECB zvýšila sazby (CoinDesk/RSS v `events`).
- 🌍 Geopolitika a události: ↑ 32 · → 35 · ↓ 33 (nízká jistota). Trh je 🧊 křehký (K +0,39, před týdnem +0,35): špatné zprávy se dotahují (+0,58), dobré mizí (−0,69). Z kalendáře je v horizontu jen čtvrteční expirace opcí BTC/ETH v pá 25. 12. Kalendář ForexFactory na příští týden selhal. FOMC je 27. 1. 2027, tedy mimo horizont ([thriveinmarkets](https://thriveinmarkets.com/calendar/dates/fomc-2027/), [forexfundamentals](https://forexfundamentals.com/economic-calendar/fomc/2027-01-27)). Konkrétní geopolitické zprávy ≤ 72 h v datech nejsou.
- ⛓️ On-chain: ↑ 32 · → 35 · ↓ 33 (nízká jistota). Stablecoiny 278,8 mld. $ klesly o −0,75 % za 7 dní a −1,98 % za 30 dní (DefiLlama), tedy kapitál odtéká. Data o tocích LINK na burzy nemám.
- 📜 Historie (základ): ↑ 34,4 · → 35,1 · ↓ 30,5 (7 dní: ↑ 34,0 · → 35,1 · ↓ 30,9; n ≈ 3 270).

Vyřazené vrstvy: žádné (layer_track_record je zatím prázdný).
Výpočet: final = 0,5 × historie + 0,5 × vážený průměr vrstev (technika váha 2, ostatní 1).

## Scénáře 30 dní
1. Býčí průraz (32 %): 8,58 – 11,50 $. Spouštěč: denní close nad 8,58 $ a návrat nad EMA50 1D 8,85 $, k tomu pokračující rally akcií. Zneplatní: denní close pod 7,72 $ (EMA20 1D).
2. Pokračování v pásmu (36 %): 7,14 – 8,58 $. Spouštěč: odraz vyprchá pod EMA50 1D, svátková likvidita, expirace 25. 12. Zneplatní: denní close mimo pásmo.
3. Medvědí pokračování (25 %): 5,90 – 7,14 $. Spouštěč: ztráta poolů likvidity 7,35 / 7,18 / 7,11 $ a nové 52týdenní minimum pod 6,91 $. Zneplatní: denní close nad 8,00 $.
4. Šok (7 %): 4,80 – 5,90 $. Spouštěč: prudký výprodej BTC nebo makro či bezpečnostní šok v křehkém trhu. Zneplatní: rychlý návrat nad 7,14 $.

Pásma se opírají o prahy z podkladu a o 10. a 90. percentil rozpětí za 4 týdny z `scenarios` (5,90 $ / 11,52 $).

## Klíčová data a události v horizontu
- pá 25. 12. 09:00 (Praha): čtvrtletní expirace opcí BTC/ETH na Deribitu (datový list)
- svátky: nižší likvidita (odhad)
- 27. 1. 2027 FOMC: až po konci 30denního horizontu (19. 1.)
- Data CPI a NFP pro leden jsem neověřil, kalendář v datovém listu selhal.

## Spolehlivost
Úspěšnost dosavadních predikcí: zatím málo dat, layer_track_record je prázdný. Proto se drží strop 0,65 a historie má váhu 0,5.
FAKTA (se zdrojem): čísla ze sekcí datového listu z 19. 12. 11:00 UTC, z podkladu a z mood_log. Datum FOMC je z webu (odkazy výše).
ODHAD: posuny vrstev oproti základu (±1–4 p. b.) a pravděpodobnosti scénářů. Fakta se navzájem ruší, takže celek je prakticky roven historickému základu.
Nejde o finanční poradenství.
