# 🔮 ADA – predikce ceny (31. 12. 2026, cena $0,1266)

> Podklad vychází z close 30. 12. 2026 (záložní CSV z ranního běhu). **Datový list je z ranního běhu GitHub Actions** (31. 12. 2026, 13:30 UTC), protože živý datový list v sandboxu nejde spustit (chybí ccxt). V době datového listu byla cena $0,1304 (1H close), tedy **+3,0 % nad základem predikce**.

Celkově 7 dní: ↑ 29,1 % · → 37,2 % · ↓ 33,7 %   (růst = nad $0,1324, pokles = pod $0,1210; práh ±4,62 %)
Celkově 30 dní: ↑ 28,3 % · → 32,4 % · ↓ 39,2 %   (růst = nad $0,1390, pokles = pod $0,1153; práh ±9,81 %)

**Celek se rovná historickému základu.** Všech 6 AI vrstev má v `layer_track_record` verdikt ❌ (n = 32), proto jsou z celku vyřazené.

Kam se přiklání většina: medvědím směrem.
- Fear & Greed je 19 (Extreme Fear). Před týdnem byl 13, 30denní průměr je 10 (alternative.me, `onchain`).
- 🌡️ Nálada je 19, pásmo „silně medvědí“ (mood_log, 31. 12.).
- Funding na Hyperliquidu je +11 % p.a. Průměr za 7 dní je −14,5 % p.a., takže shorty byly přeplněné a teď se zavírají (`derivatives`).
- CME FedWatch dává ~85 % na zvýšení sazeb 27. 1. 2027 ([Longbridge](https://longbridge.com/en/news/309835854), 28. 12.).
- Predikční trhy na ADA (Polymarket, Kalshi), long/short napříč burzami ani cílové ceny bank jsem neověřil.

## Podle vrstev (30 dní)
- 📈 **Indikátory: ↑ 31 · → 33 · ↓ 36 (nízká).**
  - Denní trend je dolů. Close $0,1270 je pod EMA50 $0,1422 a EMA200 $0,1940, RSI je 45.
  - Týden i měsíc jsou ↓: týdenní RSI 34,5, pozice v 52T rozpětí 4 %, 52T minimum $0,1137 (`scenarios.state`).
  - Krátkodobě je síla nahoru. Na 1H je RSI 67 a cena v 89 % rozpětí. Delta za 24 h je +22,6 % objemu a objem je 2,1× vyšší než 7denní průměr (`structure`, `orderflow`).
  - CME gap −4 % je zavřený (`sessions`).
  - Na 7 dní je to nejsilnější fakt: k horní hranici $0,1324 chybí od $0,1304 jen 1,5 %. Proto mám 7d ↑ 36 %.
- 👥 **Tradeři a deriváty: ↑ 29 · → 33 · ↓ 38 (nízká).**
  - Funding se otočil z −14,5 % (průměr 7 dní) na +11 % p.a. Short squeeze tak z velké části proběhl.
  - OI je jen $18,3 mil. a jde o jedinou burzu, bez historie.
  - Order book je vyrovnaný: imbalance −0,01 v pásmu 1 % a +0,08 v pásmu 2 %. Ask wall je na $0,1314, bid wall na $0,1288 (`orderbook`).
  - Opce pro ADA nejsou.
- 💬 **Sentiment a o čem se mluví: ↑ 28 · → 32 · ↓ 40 (nízká).**
  - F&G 19 a nálada 19 jsou kontrariánský kontext, ne signál.
  - Titulky k ADA v datovém listu:
    - Kriptofoni (31. 12.): stablecoinový trh na Cardanu se zmenšuje 12. týden v řadě.
    - Pluang (31. 12.): DEX Minswap pozastavil obchodování. Titulek je useknutý a příčinu jsem neověřil.
    - TradingView (31. 12.): Node 12.0.0 připravuje Dijkstru.
  - Scout: 1 zmínka za 24 h (1,75× průměr), mince není „hot“.
  - 📡 Radar: aktivní titulky jsou o BTC. Analytici (Google News) mají úspěšnost na 30 d 48 % (n = 363), takže nemají přidanou váhu.
- 🏦 **Makro a ekonomická politika: ↑ 26 · → 32 · ↓ 42 (střední).**
  - QQQ je pod MA50, VIX 17,9 (+14 % za 5 dní), US10Y 5,06 % a DXY 107,1 nad MA50.
  - Korelace ADA s QQQ za 30 dní je 0,54 (`macro`).
  - FedWatch dává ~85 % na zvýšení sazeb 27. 1. (Longbridge, 28. 12.).
  - Titulek z 30. 12.: „Fed officials float larger rate hikes as inflation progress stalls“ (RSS v `events`).
- 🌍 **Geopolitika a události: ↑ 26 · → 32 · ↓ 42 (nízká).**
  - 31. 12. Trump zavedl nová cla na měď (NBC News, London South East).
  - Obavy z války s Íránem zvedají ropu (Israel Hayom, Investing.com, 31. 12.).
  - 🧊 Křehkost je K +0,57, stav „křehký“. Špatné zprávy se dotahují (+1,07), dobré se smažou (−0,79) (`fragility`).
  - Kalendář ForexFactory v datovém listu selhal.
- ⛓️ **On-chain: ↑ 27 · → 32 · ↓ 41 (nízká).**
  - TVL Cardana je $0,03 mld.: −1,8 % za 7 dní a −22,4 % za 30 dní.
  - Stablecoiny celkem jsou na $278,6 mld., za 30 dní −0,3 % (DefiLlama).
  - Toky do ADA ETF ani na burzy nemám.
- 📜 **Historie (základ): ↑ 28,3 · → 32,4 · ↓ 39,2** (n = 3279, podklad).

7 dní (↑/→/↓ v %, stejné zdroje):

| vrstva | ↑ | → | ↓ | jistota |
|---|---|---|---|---|
| technika | 36 | 36 | 28 | nízká |
| tradeři | 33 | 37 | 30 | nízká |
| sentiment | 29 | 37 | 34 | nízká |
| makro | 27 | 37 | 36 | střední |
| geopolitika | 27 | 36 | 37 | nízká |
| on-chain | 28 | 37 | 35 | nízká |
| historie | 29,1 | 37,2 | 33,7 | – |

**Vyřazené vrstvy (verdikt ❌):** technika, tradeři, sentiment, makro, geopolitika, on-chain. Pravidlo je pravidlo, proto `final` = základ. Celek tak nezohledňuje, že cena je v době datového listu už o 3 % výš.

## Scénáře 30 dní
1. **Býčí průraz (27 %): $0,1390 – $0,1723.**
   - Spouštěč: denní close nad týdenním high $0,1345 a pak nad $0,1390, k tomu mírnější NFP 8. 1. nebo CPI 13. 1.
   - Zneplatní: denní close pod VAL $0,1215.
2. **Pokračování v pásmu (34 %): $0,1153 – $0,1390.**
   - Spouštěč: BTC bez nového šoku a data bez překvapení do FOMC 27. 1.
   - Zneplatní: denní close mimo pásmo.
3. **Medvědí pokračování (29 %): $0,1009 – $0,1153.**
   - Spouštěč: ztráta 52T minima $0,1137, jestřábí CPI, potvrzení zvýšení sazeb 27. 1. nebo další odliv TVL.
   - Zneplatní: návrat nad $0,1298.
4. **Šok (10 %): $0,085 – $0,1009.**
   - Spouštěč: eskalace kolem Íránu nebo cel v křehkém trhu, likvidační kaskáda.
   - Zneplatní: návrat nad $0,1153 do týdne.

Pásma vycházejí ze 4týdenních percentilů v datovém listu (10. percentil $0,1009, 90. percentil $0,1723) a z prahů v podkladu.

## Klíčová data a události v horizontu
Termíny jsou převzaté z rozboru z 30. 12. Dnes jsem je znovu neověřoval.
- **1. 1. 2027:** americké trhy zavřené.
- **8. 1. 2027, 14:30 SEČ:** NFP za prosinec.
- **9. 1. 2027:** konec hlasování o limitu výdajů treasury Cardana ([Admiral Markets](https://admiralmarkets.com/analytics/traders-blog/cardano-price-today-22-december-2026), 22. 12.).
- **13. 1. 2027, 14:30 SEČ:** CPI za prosinec.
- **18. 1. 2027:** stablecoinová pravidla New Yorku podle GENIUS Act (FinanceFeeds, titulek 31. 12.).
- **27. 1. 2027, 20:00 SEČ:** FOMC (~85 % na +25 b. b.).
- **Q1 2027:** hard fork Dijkstra, bez přesného data.

## Spolehlivost
- Všech 7 vrstev má 32 vyhodnocení a verdikt ❌ zatím nepřidává.
  - Technika (skill −0,082) a tradeři (−0,038) jsou horší než základ.
  - Sentiment (−0,009) a makro (−0,002) jsou na úrovni základu.
  - Geopolitika (+0,015) a on-chain (+0,010) jsou jen nepatrně lepší.
- Celek proto přebírá historický základ beze změny a žádný výsledek nepřekračuje 0,65.
- Datový list je z rána 31. 12. Výsledek zápisu z FOMC z 30. 12. jsem nedohledal.

FAKTA (se zdrojem): ceny, EMA, RSI, delta, funding, OI, order book, TVL, F&G, nálada, křehkost, CME gap a titulky (datový list a logy desku), FedWatch (Longbridge), termíny (převzaté z rozboru z 30. 12.).
ODHAD: všechny pravděpodobnosti vrstev a scénářů.
Nejde o finanční poradenství.
