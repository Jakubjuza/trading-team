# 🔮 DOGE – predikce ceny (31. 12. 2026, cena $0,047008)
Celkově 7 dní: ↑ 25,9 % · → 41,9 % · ↓ 32,2 %   (růst = nad $0,04966, pokles = pod $0,044497; práh ±5,64 %)
Celkově 30 dní: ↑ 29,2 % · → 33,7 % · ↓ 37,1 %   (růst = nad $0,052665, pokles = pod $0,041959; práh ±12,03 %)

Celek se rovná historickému základu. Všech šest AI vrstev má v `layer_track_record` verdikt ❌ (n = 32), proto jsou z celku **vyřazené**. Jejich odhady níž slouží jen k dalšímu měření.

Kam se přiklání většina: drobní tradeři drží longy, funding je ale neutrální.
- Na Binance má long 64,3 % účtů a 68,8 % top traderů. Funding je 0,01 % za 8 h a OI asi 100 mil. USD. Zdroj: [blockchain.news, 29. 12. 2026](https://blockchain.news/news/20261229-price-prediction-doge-005-stalls-as-binance-buying-weakens).
- Na Hyperliquid je funding +11 % p.a., 7denní průměr +4,7 % (`derivatives`).
- Modelové cíle (tamtéž):
  - crypto.news: na konec roku $0,0475–0,0670, základ $0,0558,
  - CoinDCX: na 30. 12. $0,0428–0,0552.
- Fear & Greed je 19, extrémní strach (před týdnem 13, průměr 30 dní 10; alternative.me).
- Predikční trh na cenu DOGE jsem neověřil. Robinhood má trh na denní cenu, kurz jsem ale neviděl.

> Podklady: **datový list je z ranního běhu GitHub Actions (31. 12. 2026, 13:30 UTC)**. Živý v sandboxu stáhnout nešel, chybí ccxt.
> - Cena v podkladu je denní close z 30. 12. ($0,047008). Hodinový close v datovém listu byl $0,04808, tedy o 2,3 % výš.
> - V datovém listu chybí kalendář ForexFactory a CoinDesk RSS (HTTPError).

## Podle vrstev (30 dní)
- 📈 **Indikátory:** ↑ 28 % · → 34 % · ↓ 38 % (nízká jistota).
  - Denní trend je dolů: cena je 36,6 % pod EMA200 1D, týden pod EMA21 (RSI 31,4), měsíc pod SMA10 a pozice v 52týdenním rozpětí jen 4,5 %.
  - Krátkodobě je odraz: 1H RSI 62, cena v horních 89 % 20barového rozpětí, 24h delta +19,5 % objemu a objem 1,54× nad průměrem 7 dní. Delta je odhad ze svíček.
  - Na 7 dní proto ↑ 27 / → 42 / ↓ 31.
  - Zdroj: `structure`, `scenarios.state`, `orderflow`.
- 👥 **Tradeři a deriváty:** ↑ 28 % · → 34 % · ↓ 38 % (nízká).
  - Převaha longů na Binance (64 %) je palivo pro dolování likvidity pod $0,0467 a $0,0458 (`levels`).
  - Funding je neutrální, takže přeplnění není extrémní.
  - Order book má převahu bidů (imbalance +0,15 v 1 %, jedna burza). Opce na DOGE nejsou.
- 💬 **Sentiment a o čem se mluví:** ↑ 29 % · → 34 % · ↓ 37 % (nízká).
  - Fear & Greed je 19 a 🌡️ nálada 19, silně medvědí pásmo (mood_log 31. 12.).
  - 21Shares zavírá DOGE ETF ([Decrypt, 30. 12.](https://decrypt.co/385812/21shares-closing-dogecoin-ethereum-solana-etfs), scout.json). Je to signál slabé poptávky.
  - Zmínky DOGE jsou 1,56× nad průměrem, ale ne „hot“ (scout.json).
  - V `events` je titulek o ztrátě $4,9 mil. na mostu doge.gay (shattered.io). Je to vedlejší projekt.
  - 📡 Radar se týká BTC a poslední záznamy jsou bull: ETF +$53 mil. (Cointelegraph).
  - Extrémní strach beru jako kontrariánský kontext, proto zůstávám u základu.
- 🏦 **Makro a ekonomická politika:** ↑ 27 % · → 34 % · ↓ 39 % (střední).
  - Podle CME FedWatch je 82,7 % na zvýšení sazeb 27. 1. 2027 ([FinanceFeeds, 29. 12.](https://financefeeds.com/fed-rate-hike-odds-hold-at-87-despite-white-house/)).
  - Zápis z FOMC ukázal, že členové počítají s dalším zvyšováním v roce 2027 (Economic Times, `events`).
  - US10Y je 5,06 % a DXY 107,13, obojí nad MA50. QQQ je pod MA50, korelace DOGE s QQQ 0,5 (`macro`).
- 🌍 **Geopolitika a události:** ↑ 28 % · → 33 % · ↓ 39 % (nízká).
  - Napětí kolem Íránu a nová cla na měď (NBC, Investing.com, 31. 12., `events`).
  - 🧊 Křehkost je +0,57, trh je křehký: špatné zprávy se dotahují (+1,07), dobré se smažou (−0,79).
  - Kalendář vysokého dopadu v datovém listu chybí.
- ⛓️ **On-chain:** ↑ 29 % · → 34 % · ↓ 37 % (nízká).
  - Stablecoiny jsou na $278,6 mld., za 7 dní +0,15 %, za 30 dní −0,27 %, tedy bez přítoku (DefiLlama).
  - On-chain data přímo pro DOGE v datovém listu nejsou.
- 📜 **Historie (základ):** 7 d ↑ 25,9 / → 41,9 / ↓ 32,2. 30 d ↑ 29,2 / → 33,7 / ↓ 37,1 (n = 3279–3302).

## Scénáře 30 dní
1. **Býčí průraz (29 %): $0,0527 – $0,0669**
   - Spouštěč: zavření CME gapu $0,04831, pak denní close nad POC $0,0503 a nad $0,0527, a BTC nad $50 tis.
   - Zneplatní: close pod $0,0467.
2. **Pokračování v pásmu (34 %): $0,0420 – $0,0527**
   - Spouštěč: žádný nový šok, trh čeká na FOMC 27. 1. 2027.
   - Zneplatní: close mimo pásmo.
3. **Medvědí (30 %): $0,0363 – $0,0420**
   - Spouštěč: ztráta 52týdenního minima $0,04182, jestřábí data před FOMC, uzavírání ETF.
   - Zneplatní: návrat nad $0,0467.
4. **Šok (7 %): $0,0301 – $0,0363**
   - Spouštěč: kaskáda likvidací longů, eskalace kolem Íránu nebo velký hack.
   - Zneplatní: rychlý návrat nad $0,040.

Pásma vycházejí z 10. a 90. percentilu `scenarios` (4 týdny $0,0363–0,0669, 13 týdnů od $0,0301) a z prahů podkladu.

## Klíčová data a události v horizontu
- **CME gap $0,04831** (pátek $0,05015 → neděle $0,04831) je otevřený. Historicky se do 5 dní zavře v 75,5 % případů (n = 94, `sessions`).
- Svátky 1. 1. přinášejí nízkou likviditu.
- **FOMC 27. 1. 2027**, FedWatch 82,7 % na zvýšení.
- **21Shares Dogecoin ETF (TDOG):** poslední obchodní den 28. 1. 2027 (SEC dokument citovaný v predikci z 30. 12.).
- Data CPI a NFP v lednu jsem v tomto běhu neověřil, kalendář chyběl.

## Spolehlivost
Všechny vrstvy mají po 32 vyhodnoceních verdikt ❌ „zatím nepřidává“:
- skill proti základu od −0,082 (technika) do +0,015 (geopolitika),
- vrstvy se tedy zatím nevyrovnají prostému historickému základu.

Proto se celek rovná `base_rates` a žádný výsledek nepřekračuje 0,65.

FAKTA mají u sebe zdroj: sekci datového listu, log nebo URL. Odchylky vrstev od základu (±1–2 p. b.) a pravděpodobnosti scénářů jsou ODHAD.

Nejde o finanční poradenství.
