# 🔮 ADA – predikce ceny (30. 12. 2026, cena $0,1225)

> Podklad je z close 29. 12. 2026. **Datový list je z ranního běhu GitHub Actions** (30. 12. 2026, 13:12 UTC). Živý datový list v sandboxu nešel spustit. V době datového listu byla cena $0,1250 (1H close).

Celkově 7 dní: ↑ 29,0 % · → 37,0 % · ↓ 34,0 %   (růst = nad $0,1282, pokles = pod $0,1172; práh ±4,58 %)
Celkově 30 dní: ↑ 27,6 % · → 32,3 % · ↓ 40,1 %   (růst = nad $0,1345, pokles = pod $0,1117; práh ±9,72 %)

Kam se přiklání většina: medvědím směrem.
- Fear & Greed je 10 (Extreme Fear, 30denní průměr 9,7; alternative.me v datovém listu).
- 🌡️ Nálada je 25, medvědí pásmo (mood_log, 30. 12.).
- Funding na Hyperliquidu se teď otočil na +11 % p.a. Průměr za 24 h je ale −8,7 % a za 7 dní −15,8 % p.a., takže shorty byly přeplněné a teď se zavírají (datový list).
- CME FedWatch dává asi 85 % na zvýšení sazeb o 25 b. b. 27. 1. 2027 ([Longbridge/CoinLive podle Reuters](https://longbridge.com/en/news/309835854), 28. 12.).
- Predikční trh na cenu ADA, long/short napříč burzami ani cílové ceny bank jsem neověřil. Admiral Markets (22. 12.) bankovní prognózu pro ADA nenašel.

## Podle vrstev (30 dní)
- 📈 **Indikátory: ↑ 27 · → 32 · ↓ 41 (nízká).**
  - Na 1D je trend dolů. Cena je pod EMA20 $0,1284, EMA50 $0,1428 a EMA200 $0,1946 a RSI je 39.
  - Na 4H jsou klesající swingy LH+LL.
  - Týden i měsíc jsou ↓ (týdenní RSI 34,5, pozice v 52T rozpětí 2,7 %, 52T minimum $0,1137).
  - Proti tomu: na 1H je cena v 85 % rozpětí s RSI 60 a delta za 24 h je +5,4 % objemu.
  - Neuzavřený CME gap −4,0 % k $0,1298. Historicky se do 5 dní zavřelo 77 % gapů, náhodná úroveň se zasáhla v 67 % případů.
  - Proto jsem 7d vrstvu mírně zvedl (↑ 31 %).
  - Zdroje: `structure`, `scenarios.state`, `sessions`, `orderflow`.
- 👥 **Tradeři a deriváty: ↑ 29 · → 32 · ↓ 39 (nízká).**
  - Funding se obrátil ze záporného na kladný. Short squeeze tak z velké části proběhl a další palivo je slabší.
  - OI je jen $18,2 mil. a jde o jednu burzu, bez historie.
  - Order book je v pásmu 1–2 % vyrovnaný (imbalance +0,01). V pásmu 0,5 % převažují asky (−0,21).
  - Opce pro ADA nejsou.
  - Zdroje: `derivatives`, `orderbook`, `options`.
- 💬 **Sentiment a o čem se mluví: ↑ 28 · → 32 · ↓ 40 (nízká).**
  - F&G 10 je kontrariánský kontext, ne signál.
  - 📡 Radar: nejlépe hodnocený aktivní zdroj @wublockchainenglish (úspěšnost 68 % na 30 d, n = 44) hlásí odlivy z BTC ETF: $12,6 mil. 29. 12. a $7 mld. za rok 2026. Býčí titulky pocházejí od „Analytiků“ (50 %, n = 608) a od Cointelegraphu (50 %, n = 80).
  - Zprávy k ADA v datovém listu jsou neutrální: Volatility Shares dělá reverzní split 1:10 u ADA ETF, PALM Economy zastavil staking po incidentu s kontraktem na Cardanu (The Defiant, 29. 12.) a fork Dijkstra se aktivoval na testnetu Preview (TradingView, 29. 12.).
- 🏦 **Makro a ekonomická politika: ↑ 26 · → 32 · ↓ 42 (střední).**
  - Fed 9. 12. zvýšil sazby na 4,00–4,25 % ([regardsofwallstreet.com](https://www.regardsofwallstreet.com/news/fomc-minutes-december-30-2026-what-time-january-hike)). FedWatch dává ~85 % na další zvýšení 27. 1. (Longbridge, 28. 12.).
  - Zápis z FOMC vychází dnes 30. 12. ve 20:00 SEČ, tedy po datovém listu.
  - US10Y je 5,06 % a roste (+1,1 % za 5 dní). DXY je 106,9 a je nad MA50.
  - QQQ je nad MA50 a VIX 15,5. Korelace ADA s QQQ je 0,57 (`macro`).
- 🌍 **Geopolitika a události: ↑ 26 · → 32 · ↓ 42 (nízká).**
  - Válka USA–Írán dál tlačí na ropu a LNG (EnergyNow.com, 29. 12., více titulků).
  - Bloomberg (29. 12.): „Treasuries Fall as Attack on Cuba Fuels Fiscal, Inflation Fears“. CBS (29. 12.) píše o možném zvýšení cel na kanadská auta.
  - 🧊 Křehkost je K +0,57 („křehký“, před týdnem +0,62). Špatné zprávy se dotahují (+1,07), dobré se smažou (−0,80).
  - Kalendář ForexFactory v datovém listu selhal. Termíny jsou z webu, viz níže.
- ⛓️ **On-chain: ↑ 27 · → 32 · ↓ 41 (nízká).**
  - TVL Cardana je $0,03 mld.: −3,9 % za 7 dní a −22,6 % za 30 dní.
  - Stablecoiny jsou na $278,7 mld., za 30 dní −0,6 % (DefiLlama, `onchain`).
  - Toky do ADA ETF ani na burzy pro ADA nemám.
- 📜 **Historie (základ): ↑ 28,3 · → 32,5 · ↓ 39,2** (n = 3278, podklad).

7 dní (↑/→/↓, stejné zdroje):

| vrstva | ↑ | → | ↓ | jistota |
|---|---|---|---|---|
| technika | 31 | 36 | 33 | nízká |
| tradeři | 30 | 37 | 33 | nízká |
| sentiment | 29 | 37 | 34 | nízká |
| makro | 28 | 37 | 35 | střední |
| geopolitika | 28 | 37 | 35 | nízká |
| on-chain | 28 | 37 | 35 | nízká |
| historie | 29,1 | 37,2 | 33,7 | – |

Vyřazené vrstvy: žádné, žádná vrstva zatím nemá verdikt ❌.

## Scénáře 30 dní
1. **Býčí průraz / short squeeze (27 %): $0,1345 – $0,1664.**
   - Spouštěč: zavření CME gapu $0,1298 a denní close nad VAH $0,1292 a týdenním high $0,1345, k tomu mírnější NFP 8. 1. nebo CPI 13. 1.
   - Zneplatní: denní close pod VAL $0,1215.
2. **Pokračování v pásmu (33 %): $0,1117 – $0,1345.**
   - Spouštěč: tenký sváteční trh, zápis FOMC bez překvapení a BTC bez nového šoku do CPI 13. 1.
   - Zneplatní: denní close mimo pásmo.
3. **Medvědí pokračování (30 %): $0,0979 – $0,1117.**
   - Spouštěč: ztráta 52T minima $0,1137, jestřábí zápis FOMC nebo CPI, potvrzení zvýšení sazeb 27. 1., další odliv TVL.
   - Zneplatní: návrat nad $0,1292.
4. **Šok (10 %): $0,080 – $0,0979.**
   - Spouštěč: eskalace s Íránem nebo kolem Kuby, případně výprodej dluhopisů v křehkém trhu a likvidační kaskáda.
   - Zneplatní: rychlý návrat nad $0,1117 do týdne.

Pásma vycházejí ze 4týdenních percentilů v datovém listu (10. percentil $0,0979, 90. percentil $0,1664) a z prahů v podkladu.

## Klíčová data a události v horizontu
- **30. 12. 2026, 20:00 SEČ:** zápis z FOMC za zasedání 8.–9. 12. ([regardsofwallstreet.com](https://www.regardsofwallstreet.com/news/fomc-minutes-december-30-2026-what-time-january-hike)).
- **1. 1. 2027:** americké trhy zavřené.
- **8. 1. 2027, 14:30 SEČ:** NFP za prosinec.
- **9. 1. 2027:** konec hlasování o limitu výdajů treasury Cardana, 520 mil. ADA na rok 2027 ([Admiral Markets](https://admiralmarkets.com/analytics/traders-blog/cardano-price-today-22-december-2026), 22. 12.).
- **13. 1. 2027, 14:30 SEČ:** CPI za prosinec.
- **27. 1. 2027, 20:00 SEČ:** rozhodnutí FOMC (~85 % na +25 b. b.). Padne na samém konci 30denního horizontu.
- **Q1 2027:** hard fork Dijkstra, cíl bez přesného data (scout, Cryptonews.net; Admiral Markets).

## Spolehlivost
- Každá vrstva má zatím 24 z 30 potřebných vyhodnocení (🧪 málo dat).
- Technika (skill −0,079) a tradeři (−0,047) jsou zatím horší než historický základ, proto mají nízkou jistotu.
- Geopolitika (+0,017) a on-chain (+0,014) jsou nepatrně lepší. Sentiment a makro jsou na úrovni základu.
- Váha historie proto zůstává 0,5 a odchylky vrstev od základu jsou malé (max. 3 p. b.).
- Datový list je z rána a zápis z FOMC (večer 30. 12.) v něm není.

FAKTA (se zdrojem): ceny, EMA, RSI, funding, OI, order book, TVL, F&G, nálada, křehkost a CME gap (datový list a logy desku), sazby a FedWatch (Longbridge, regardsofwallstreet.com), termíny a hlasování treasury (Admiral Markets, regardsofwallstreet.com), titulky zpráv (RSS v datovém listu).
ODHAD: všechny pravděpodobnosti vrstev, celku a scénářů.
Nejde o finanční poradenství.
