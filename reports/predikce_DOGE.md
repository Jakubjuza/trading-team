# 🔮 DOGE – predikce ceny (2. 1. 2027, cena $0,043948)
Celkově 7 dní: ↑ 25,8 % · → 41,9 % · ↓ 32,3 %   (růst = nad $0,046458, pokles = pod $0,041574; práh ±5,71 %)
Celkově 30 dní: ↑ 29,2 % · → 33,7 % · ↓ 37,1 %   (růst = nad $0,049303, pokles = pod $0,039174; práh ±12,19 %)

Celek se rovná historickému základu. Všech šest AI vrstev má v `layer_track_record` verdikt ❌ (n = 48), proto jsou z celku **vyřazené**. Jejich odhady níž slouží jen k dalšímu měření.

Kam se přiklání většina: přeplnění není vidět, spíš mírně na short straně, a trh čeká jestřábí Fed.
- Funding na Hyperliquid je −2,7 % p.a., 24h průměr −9,0 %, 7denní +0,2 %. OI je $16,8 mil., prémie perpu −0,07 % (`derivatives`). Shorty jsou mírně v přesile, ale nejde o extrém.
- Predikční trhy dávaly 89 % na zvýšení sazeb o 25 b. b. na FOMC 26.–27. 1. 2027 (stav k 28. 12., [Kalkine, 29. 12. 2026](https://kalkine.com/news/economic-news/why-do-traders-now-see-an-89-chance-of-a-january-fed-hike)).
- Fear & Greed je 12, Extreme Fear (před týdnem 15, průměr 30 dní 10,2; alternative.me, `onchain`).
- Veřejné cíle: CoinCodex model (přes [Coinpaper, 30. 12. 2026](https://coinpaper.com/41543/dogecoin-price-prediction-can-doge-recover-from-below-0-05)) $0,04338 za měsíc a $0,04059 za 3 měsíce. Je to kvantitativní model, ne analytik.
- Long/short ratio napříč burzami a kurz Polymarketu/Kalshi na cenu DOGE jsem aktuálně neověřil. Nalezená data o fundingu a L/S na OKX jsou z 15. 11. 2026, tedy zastaralá, a nepoužívám je.

> Podklady: **datový list je z ranního běhu GitHub Actions (2. 1. 2027, ~12:40 UTC)**. Živý v sandboxu stáhnout nejde.
> - Cena v podkladu je denní close z 1. 1. 2027 ($0,043948). Hodinový close v datovém listu byl $0,0439.
> - Kalendář ForexFactory na příští týden v datovém listu chybí (HTTPError).

## Podle vrstev (30 dní)
- 📈 **Indikátory:** ↑ 28 % · → 34 % · ↓ 38 % (nízká jistota; vyřazená).
  - Trend je dolů na 1H, 4H i 1D. Cena je 40,4 % pod EMA200 1D, RSI 1D je 34,9 a RSI 4H 33,4 (`structure`).
  - Týden je pod EMA21 (sklon −11,9 % za 4 týdny, RSI 31,4), měsíc pod SMA10. Pozice v 52týdenním rozpětí je 1,9 %, minimum je $0,04182 (`scenarios.state`).
  - Pod cenou datový list nevidí žádné likviditní klastry. Nad cenou jsou klastry $0,04645–0,0478 (`levels`).
  - Otevřený CME gap je na $0,04831 (−3,67 %). Historicky se do 5 dní zavře v 75,5 % případů, náhodná úroveň v 63,4 % (n = 94, `sessions`). Na 7 dní to dává jen malou odchylku: ↑ 27 / → 42 / ↓ 31.
  - Za 24 h byla delta −26 % objemu při objemu 1,58× průměru 7 dní. Je to odhad ze svíček (`orderflow`).
- 👥 **Tradeři a deriváty:** ↑ 29 % · → 34 % · ↓ 37 % (nízká; vyřazená).
  - Funding je mírně záporný, OI malé (`derivatives`).
  - Order book převažuje na straně nákupů: imbalance +0,30 v 0,5 % a +0,21 v 1 %. Jde o jednu burzu, spoofing není vidět (`orderbook`).
  - Opce na DOGE nejsou. Krátkodobý mírný argument pro short squeeze vyvažuje trend.
- 💬 **Sentiment a o čem se mluví:** ↑ 30 % · → 34 % · ↓ 36 % (nízká; vyřazená).
  - Fear & Greed je 12 a 🌡️ nálada 17, pásmo silně medvědí (mood_log 2. 1. 2027). Extrémní strach beru jako kontrariánský kontext, ne jako signál.
  - Negativní zprávy k minci:
    - CleanCore prodal téměř všech 463 mil. DOGE za ~$33,4 mil. (WEEX, 31. 12., `events`).
    - Končí 2. americký spotový DOGE ETF (BigGo Finance, 2. 1., `events`).
    - 21Shares ukončí obchodování 2× DOGE ETF 4. 1., hotovost se vyplatí 8. 1. Fondy jsou pod $10,5 mil. ([Cryptonomist, 28. 12.](https://en.cryptonomist.ch/2026/12/28/crypto-etf-closures/) přes scout.json).
  - Tyto zprávy jsou většinou známé a částečně už v ceně.
  - 📡 Radar vyprávění se týká BTC. Zdroje s n ≥ 10 a úspěšností nad 55 % (WatcherGuru, glassnode, WuBlockchain, CoinDesk) jsou v posledních záznamech bear: odliv z BTC ETF 31. 12. a pád BTC pod $47 000 2. 1.
  - Ve scout.json měření zmínek DOGE není.
- 🏦 **Makro a ekonomická politika:** ↑ 26 % · → 34 % · ↓ 40 % (střední; vyřazená).
  - Predikční trhy dávají 89 % na zvýšení sazeb 27. 1. (Kalkine). ABC News 31. 12. píše o dalším zvýšení sazeb a o 2 zvýšeních očekávaných v roce 2027 (`events`).
  - US10Y je 5,2 % (+3,4 % za 5 dní) a DXY 107,44, obojí nad MA50. Titulek Bloombergu 31. 12. uvádí dolar na maximu od března 2025. QQQ je −2,2 % za 5 dní a pod MA50 (`macro`, yfinance).
  - Korelace DOGE s QQQ je 0,5 (30 dní). Čtyři fakta ukazují stejným směrem, proto odchylka −4 p. b. na růstu.
- 🌍 **Geopolitika a události:** ↑ 27 % · → 34 % · ↓ 39 % (nízká; vyřazená).
  - Cla na měď a růst ropy táhly akcie 31. 12. dolů (Bloomberg, The Motley Fool, `events`). Válka s Íránem je v titulcích EnergyNow z 31. 12.
  - Obnovení úderů 2. 1. mám jen z jednoho zdroje (WatcherGuru přes 📡 radar). Podle pravidla dvou zdrojů ho neberu jako fakt.
  - 🧊 Křehkost je +0,37, trh je křehký: špatné zprávy se dotahují (+0,64), dobré se smažou (−0,80). Před týdnem byla +0,58 (`fragility`).
- ⛓️ **On-chain:** ↑ 28 % · → 34 % · ↓ 38 % (nízká; vyřazená).
  - Stablecoiny mají $278,4 mld., −0,19 % za 7 dní a −0,67 % za 30 dní. Přítok kapitálu tedy není (DefiLlama, `onchain`).
  - Top 1 000 adres drží 83 % DOGE (Kriptofoni, 2. 1., `events`). Počet transakcí vyskočil 8,8× díky 956 000 drobných převodů (Cryptonews.net, 31. 12.). Je to spíš šum než poptávka.
- 📜 **Historie (základ):** 7 d ↑ 25,8 · → 41,9 · ↓ 32,3 %, 30 d ↑ 29,2 · → 33,7 · ↓ 37,1 % (n = 3 304 / 3 281 dní se stejnou volatilitou, σ denní 4,88 %).

## Scénáře 30 dní
Pásma navazují na prahy z podkladu a na 10. a 90. percentil ze sekce `scenarios` (4 týdny $0,0341–0,0622, 13 týdnů 10. percentil $0,0284).
1. **Pokračování v pásmu (34 %): $0,03917 – $0,04930.**
   - Spouštěč: 52týdenní minimum $0,04182 drží, CME gap $0,04831 se zavírá a NFP 8. 1. a CPI 13. 1. proběhnou bez překvapení.
   - Zneplatní: denní close mimo pásmo.
2. **Medvědí pokračování (29 %): $0,0340 – $0,03917.**
   - Spouštěč: denní close pod $0,04182 (pod ním nejsou klastry likvidity), konec 21Shares ETF 4. 1. a horká data před FOMC 26.–27. 1.
   - Zneplatní: návrat nad $0,04645 a EMA20 1D $0,0481.
3. **Býčí odraz (29 %): $0,04930 – $0,0622.**
   - Spouštěč: kontrariánský odraz z Extreme Fear (F&G 12), zavření CME gapu, short squeeze při záporném fundingu a průraz VAH 7 d $0,04866 i EMA20 1D.
   - Zneplatní: odmítnutí pod $0,0487 a denní close zpět pod $0,0434.
4. **Šok / kapitulace (8 %): $0,0280 – $0,0340.**
   - Spouštěč: risk-off šok v křehkém trhu, tedy výprodej akcií a dluhopisů (US10Y nad 5,2 %) nebo eskalace s Íránem.
   - Zneplatní: cena drží nad $0,039 celý leden.

## Klíčová data a události v horizontu
- 2. 1. 15:00 (Praha): projev prezidenta Trumpa, střední dopad (ForexFactory, `events`).
- 4. 1.: konec obchodování šesti ETF od 21Shares, včetně 2× DOGE. Hotovost se vyplatí 8. 1. ProShares BETE/BETH končí 6. 1. (scout.json / Cryptonomist).
- 5. 1. 00:00 (Praha): otevření CME, gap $0,04831 zůstává otevřený (`sessions`).
- 8. 1. NFP a 13. 1. CPI (data z kalendáře ostatních agentů; sám jsem je dnes neověřil).
- 26.–27. 1.: FOMC, trh čeká zvýšení sazeb s pravděpodobností 89 % (Kalkine).

## Spolehlivost
Všechny vrstvy mají po 48 vyhodnoceních verdikt ❌:
- Brierovo skóre technika 0,657, tradeři 0,632, sentiment 0,631, makro 0,621, geopolitika 0,610, on-chain 0,615, historie 0,619.
- Geopolitika (+0,015) a on-chain (+0,006) jsou nad základem jen nevýznamně.

Celek je proto čistý historický základ. Sedm dní tedy nejspíš „do strany“ (41,9 %), třicet dní s mírnou medvědí asymetrií, která pochází z historie, ne z mého úsudku.

- **FAKTA (se zdrojem):** čísla z datového listu (sekce v závorce), mood_log, scout.json, Kalkine, Coinpaper a Cryptonomist.
- **ODHAD:** pravděpodobnosti vrstev a scénářů. Vrstvy se od základu odchylují nejvýš o 4 p. b.

Popis, ne signál. Nejde o finanční poradenství.
