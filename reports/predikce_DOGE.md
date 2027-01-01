# 🔮 DOGE – predikce ceny (1. 1. 2027, cena $0,046118)
Celkově 7 dní: ↑ 25,9 % · → 41,9 % · ↓ 32,2 %   (růst = nad $0,048723, pokles = pod $0,043653; práh ±5,65 %)
Celkově 30 dní: ↑ 29,2 % · → 33,7 % · ↓ 37,1 %   (růst = nad $0,051673, pokles = pod $0,04116; práh ±12,05 %)

Celek se rovná historickému základu. Všech šest AI vrstev má v `layer_track_record` verdikt ❌ (n = 40), proto jsou z celku **vyřazené**. Jejich odhady níž slouží jen k dalšímu měření.

Kam se přiklání většina: přeplnění není vidět, trh čeká jestřábí Fed.
- Funding na Hyperliquid je +8,8 % p.a., 24h průměr −2,7 %, 7denní +2,8 %. OI je $16,7 mil. (`derivatives`). Je to neutrální pásmo.
- Podle CME FedWatch je 85 % na zvýšení sazeb o 25 b. b. na FOMC 26.–27. 1. 2027 (data z 25. 12., [Cointribune, 26. 12. 2026](https://www.cointribune.com/en/fed-markets-price-in-an-85-chance-of-another-rate-hike-in-january/)).
- Fear & Greed je 19, Extreme Fear (před týdnem 15, průměr 30 dní 10,2; alternative.me).
- Long/short ratio napříč burzami jsem aktuálně neověřil. Stránka blockchain.news z 29. 12. se v tomto běhu neotevřela. Čerstvý kurz predikčního trhu (Polymarket, Kalshi, Robinhood) na DOGE jsem také neviděl.

> Podklady: **datový list je z ranního běhu GitHub Actions (1. 1. 2027, ~13:58 UTC)**. Živý v sandboxu stáhnout nešel, chybí ccxt.
> - Cena v podkladu je denní close z 31. 12. 2026 ($0,046118). Hodinový close v datovém listu byl $0,04649, tedy o 0,8 % výš.
> - V datovém listu chybí kalendář ForexFactory a CoinDesk RSS (HTTPError).

## Podle vrstev (30 dní)
- 📈 **Indikátory:** ↑ 28 % · → 34 % · ↓ 38 % (nízká jistota; vyřazená).
  - Trend je dolů na 1H, 4H i 1D. Cena je 37,3 % pod EMA200 1D a RSI 1D je 40,4.
  - Týden je pod EMA21 (sklon −11,9 % za 4 týdny, RSI 31,4), měsíc pod SMA10. Pozice v 52týdenním rozpětí je jen 3,8 %, minimum je $0,04182 (`structure`, `scenarios.state`).
  - Krátkodobě je nad cenou otevřený CME gap $0,04831. Historicky se do 5 dní zavře v 75,5 % případů (n = 94, `sessions`). Proto na 7 dní ↑ 27 / → 42 / ↓ 31.
  - 24h delta je +61 % objemu, ale při objemu 0,47× průměru 7 dní (odhad ze svíček, `orderflow`).
- 👥 **Tradeři a deriváty:** ↑ 29 % · → 34 % · ↓ 37 % (nízká; vyřazená).
  - Funding je neutrální a OI malé (`derivatives`).
  - Order book je vyrovnaný: imbalance +0,10 v 0,5 %, −0,06 v 1 %. Jde o jednu burzu (`orderbook`).
  - Opce na DOGE nejsou. Bez asymetrie zůstávám u základu.
- 💬 **Sentiment a o čem se mluví:** ↑ 29 % · → 34 % · ↓ 37 % (nízká; vyřazená).
  - Fear & Greed je 19 a 🌡️ nálada 17, silně medvědí pásmo (mood_log 1. 1. 2027).
  - Zmínky DOGE jsou na 0,64× obvyklého průměru, ne „hot“ (scout.json, 1. 1. 12:58 UTC).
  - V titulcích je uzavírání 21Shares DOGE ETF ([24/7 Wall St., 31. 12.; AMBCrypto, 30. 12.], `events`). Je to signál slabé poptávky, ale je známý, a extrémní strach je kontrariánský kontext. Proto jen základ.
  - 📡 Radar vyprávění se týká BTC. Poslední záznam je bear: odliv z BTC ETF $32,3 mil. 31. 12. (WuBlockchain/SoSoValue).
- 🏦 **Makro a ekonomická politika:** ↑ 27 % · → 34 % · ↓ 39 % (střední; vyřazená).
  - FedWatch ukazuje 85 % na zvýšení sazeb 27. 1. (Cointribune).
  - US10Y je 5,2 % (+3,4 % za 5 dní) a DXY 107,44, obojí nad MA50. QQQ je −2,2 % za 5 dní a pod MA50 (`macro`, yfinance).
  - Titulky mluví o výprodeji dluhopisů 31. 12. a o „Fed Minutes Signal More Rate Hikes“ (`events`).
  - Korelace DOGE s QQQ je 0,5 (30 dní).
- 🌍 **Geopolitika a události:** ↑ 27 % · → 34 % · ↓ 39 % (nízká; vyřazená).
  - Cla 15 % na rafinovanou měď podle Bloomberg a CoinDesk, 31. 12. CoinDesk k tomu uvádí, že Trump zvažuje údery na Írán (`events`).
  - 🧊 Křehkost je +0,57, trh je křehký: špatné zprávy se dotahují (+1,07), dobré se smažou (−0,79) (`fragility`).
  - Kalendář vysokého dopadu v datovém listu chybí.
- ⛓️ **On-chain:** ↑ 28 % · → 34 % · ↓ 38 % (nízká; vyřazená).
  - Stablecoiny jsou na $278,1 mld., za 7 dní −0,23 %, za 30 dní −0,86 %. Kapitál odtéká (DefiLlama).
  - Přímá on-chain data pro DOGE v datovém listu nejsou. Titulek o 8,8× skoku transakcí z drobných převodů (Cryptonews.net) vypadá na spam, ne na poptávku.
- 📜 **Historie (základ):** 7 d ↑ 25,9 / → 41,9 / ↓ 32,2. 30 d ↑ 29,2 / → 33,7 / ↓ 37,1 (n = 3303 / 3280).

## Scénáře 30 dní
1. **Býčí průraz (28 %): $0,0517 – $0,0650**
   - Spouštěč: zavření CME gapu $0,04831, pak denní close nad POC $0,0503 a nad $0,0517, a BTC zpět nad $51 tis.
   - Zneplatní: denní close pod $0,0460.
2. **Pokračování v pásmu (34 %): $0,0412 – $0,0517**
   - Spouštěč: žádný nový šok, trh čeká na FOMC 26.–27. 1. 2027.
   - Zneplatní: close mimo pásmo.
3. **Medvědí (30 %): $0,0359 – $0,0412**
   - Spouštěč: ztráta 52týdenního minima $0,04182, jestřábí FOMC, odprodej kolem uzavření 21Shares ETF.
   - Zneplatní: návrat nad $0,0467.
4. **Šok (8 %): $0,0299 – $0,0359**
   - Spouštěč: kaskáda likvidací, eskalace kolem Íránu nebo další výprodej dluhopisů.
   - Zneplatní: rychlý návrat nad $0,040.

Pásma vycházejí z 10. a 90. percentilu `scenarios` (4 týdny $0,0359–0,0650, 13 týdnů od $0,0299) a z prahů podkladu.

## Klíčová data a události v horizontu
- **CME gap $0,04831** (pátek $0,05015 → neděle $0,04831) je otevřený (`sessions`).
- 1. 1. je svátek, likvidita je nízká: objem 24 h je 0,47× průměru.
- **FOMC 26.–27. 1. 2027**, FedWatch 85 % na zvýšení.
- **Uzavření 21Shares DOGE ETF.** Datum posledního obchodního dne jsem v tomto běhu znovu neověřil. Předchozí predikce uvádí 28. 1. 2027.
- Coinbase převádí úschovu DOGE na nové klíče do 28. 2. 2027 (scout.json, Crowdfund Insider). Velké přesuny z adres Coinbase mohou on-chain alerty mylně číst jako prodeje.
- Data CPI a NFP v lednu jsem neověřil, kalendář chyběl.

## Spolehlivost
Všechny vrstvy včetně historie mají po 40 vyhodnoceních verdikt ❌ „zatím nepřidává“:
- skill proti základu od −0,061 (technika) do +0,014 (geopolitika),
- Brier je 0,60–0,65.

Celek se proto rovná `base_rates` a žádný výsledek nepřekračuje 0,65.

FAKTA mají u sebe zdroj: sekci datového listu, log nebo URL. Odchylky vrstev od základu (±1–2 p. b.) a pravděpodobnosti scénářů jsou ODHAD.

Nejde o finanční poradenství.
