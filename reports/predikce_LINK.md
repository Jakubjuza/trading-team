# 🔮 LINK – predikce ceny (31. 12. 2026, cena 7,62 $)

Celkově 7 dní: ↑ 34,0 % · → 35,1 % · ↓ 30,8 %   (růst = nad 7,96 $, pokles = pod 7,30 $; práh ±4,37 %)
Celkově 30 dní: ↑ 34,3 % · → 35,0 % · ↓ 30,7 %   (růst = nad 8,33 $, pokles = pod 6,98 $; práh ±9,26 %)

Kam se přiklání většina: k ceně LINK jsem ověřitelný konsenzus nenašel. Polymarket ani Kalshi na cenu LINK jsem neověřil.
- Funding na Hyperliquidu je +11 % p.a. (průměr za 7 dní 10,7 %). Longy tedy mírně převažují, ale přeplněné nejsou (datový list 31. 12.).
- CME FedWatch dává 83,8 % na zvýšení sazeb 27. 1. 2027 a 16,2 % na beze změny ([Coinpaper, 21. 12. 2026](https://coinpaper.com/40925/markets-price-in-an-83-chance-of-a-january-fed-rate-hike-what-s-driving-it)).
- Fear & Greed je 19, tedy Extreme Fear (alternative.me).

> Cena 7,6227 $ je denní close z 30. 12. (podklad `predictions.py prepare`, svíčky ze záložního CSV z ranního běhu). **Datový list je z ranního běhu GitHub Actions 31. 12. 2026 (13:30 UTC).** Živý datový list v sandboxu nešel spustit, protože chybí ccxt. V 13:30 UTC stál LINK na 7,795 $ (1H close), o 2,3 % výš než cena podkladu. Do horního 7denního prahu mu tak zbývá jen asi +2,1 %, do dolního −6,3 %.

Celek se rovná historickému základu. Všech 7 vrstev má v `layer_track_record` verdikt ❌ (n = 32), takže se do průměru nezapočítávají.

## Podle vrstev (30 dní)
- 📈 **Indikátory:** ↑ 33 · → 34 · ↓ 33 (nízká; za 7 dní 38 / 34 / 28)
  - Za 7 dní pomáhá výchozí bod. Ráno byla cena o 2,3 % nad cenou podkladu a delta za 24 h dělala +27,2 % objemu.
  - Na 1H je RSI 61,1 a cena je nad EMA200 (+1,9 %). Trh se odrazil z 7,31 $ (minimum předchozího dne).
  - Proti tomu stojí 1D trend dolů: EMA50 8,43 $, EMA200 9,88 $, cena −22,8 % pod EMA200, RSI 1D 45,6.
  - Na 4H jsou swingy LH+LL. Režim je „týden ↓ · měsíc ↓“: týden pod EMA21 se sklonem za 4 týdny −9,0 %, RSI 39,3.
  - Cena je na 10 % 52týdenního rozpětí (6,71–15,74 $). Delta za 7 dní je −2,3 % (odhad ze svíček).
  - Zdroj: structure, levels, orderflow, scenarios.
- 👥 **Tradeři a deriváty:** ↑ 34 · → 35 · ↓ 31 (nízká)
  - Funding je +11 % p.a. a premium −0,002 %. OI je 26,6 mil. $ (jen snímek z Hyperliquidu, bez historie).
  - Opce na LINK nejsou, Deribit má jen BTC a ETH.
  - Order book je z jedné burzy. V pásmu 0,5 % převažují bidy (imbalance +0,26), bid zdi stojí u 7,70 $. Ask zeď 116 tis. $ je u 7,82 $.
  - Titulek „ETF inflows cool and futures positioning stays mixed“ (Blockchain News, 31. 12., viděn jen titulek).
  - Celkově bez jasné asymetrie.
- 💬 **Sentiment a o čem se mluví:** ↑ 37 · → 33 · ↓ 30 (nízká)
  - Fear & Greed je 19 (před týdnem 13, průměr za 30 dní 10). Beru to jako kontrariánský kontext, ne jako signál.
  - 🌡️ Nálada spadla na 19 (silně medvědí, 31. 12.). Titulky za 72 h: 20 pozitivních, 36 negativních (mood_log).
  - V 📡 radaru vyprávění chybí záznam ke LINK, poslední záznamy se týkají BTC.
  - Ve scout.json LINK není (žádný humbuk). Titulky k minci jsou neutrální: „Chainlink's reserve grew to 7.51 million LINK“ (Pluang, 31. 12.) a „Can Chainlink price reach $12 in 2027“ (Crypto News, 31. 12.).
- 🏦 **Makro a ekonomická politika:** ↑ 31 · → 34 · ↓ 35 (střední)
  - FedWatch dává 83,8 % na zvýšení 27. 1. 2027 (Coinpaper, 21. 12.).
  - Podle zápisu z FOMC úředníci počítají s dalším zvyšováním v roce 2027 (The Economic Times, Livemint, 31. 12., titulky).
  - US10Y je 5,06 % a DXY 107,14, obojí nad MA50. QQQ je pod MA50 a VIX za 5 dní +13,9 % (17,86).
  - Korelace LINK–QQQ za 30 dní je 0,54. Zdroj: macro, events.
- 🌍 **Geopolitika a události:** ↑ 32 · → 34 · ↓ 34 (nízká)
  - Nová cla na měď (NBC News, London South East, 31. 12.).
  - Obavy z války s Íránem zvedají ropu (Israel Hayom, Investing.com, 31. 12.).
  - 🧊 Křehkost je K +0,57 (křehký): špatné zprávy se dotahují (+1,07), dobré se smažou (−0,79).
  - CME gap −1,95 % je už vyplněný. Kalendář ForexFactory se nenačetl (HTTPError).
- ⛓️ **On-chain:** ↑ 34 · → 35 · ↓ 31 (nízká)
  - Stablecoiny jsou za 7 dní +0,15 % a za 30 dní −0,27 % (278,6 mld. $, DefiLlama). Kapitál tedy zhruba stojí.
  - Rezerva Chainlinku vzrostla na 7,51 mil. LINK (Pluang, 31. 12., viděn jen titulek).
  - Čísla o tocích do LINK ETF z prosince 2026 jsem neověřil. Článek AMBCrypto o tocích je z 1. 3. 2026, proto ho nepoužívám.
- 📜 **Historie (základ):** ↑ 34,3 · → 35,0 · ↓ 30,7 (n = 3 279; za 7 dní 34,0 / 35,1 / 30,8, n = 3 302).

Vyřazené vrstvy: technika, tradeři, sentiment, makro, geopolitika, on-chain i historie. Všechny mají verdikt ❌ „zatím nepřidává“ (n = 32), proto `final = historie`.

## Scénáře 30 dní
1. **Býčí průraz (32 %): 8,33 $ – 10,25 $.** Spustí ho denní close nad 8,10 $ (maximum minulého týdne) a nad EMA50 1D 8,43 $, k tomu FOMC 27. 1. bez jestřábího překvapení. Zneplatní ho close pod 7,52 $ (VAL 7d).
2. **Pokračování v pásmu (35 %): 6,98 $ – 8,33 $.** Cena drží pásmo 7,0–8,1 $ a funding zůstává kolem +11 % p.a. Zneplatní ho close mimo pásmo.
3. **Medvědí pokles (23 %): 6,13 $ – 6,98 $.** Spustí ho ztráta 7,31 $ a 7,0 $, jestřábí FOMC 27. 1. 2027, US10Y nad 5 % a silný dolar. Zneplatní ho návrat nad 7,81 $ (POC 7d).
4. **Šok (10 %): 5,25 $ – 6,13 $.** Spustí ho prolomení 52týdenního minima 6,71 $ s kaskádou likvidací, velký hack nebo eskalace kolem Íránu. Zneplatní ho rychlý návrat nad 6,98 $.

Pásma vycházejí ze sekce `scenarios` a z prahů podkladu. Pro 4 týdny je 10. percentil 6,13 $ a 90. percentil 10,25 $, pro 13 týdnů je 10. percentil 5,25 $.

## Klíčová data a události v horizontu
- 18. 1. 2027 začínají platit stablecoinová pravidla New Yorku sladěná s GENIUS Act (FinanceFeeds, 31. 12., titulek).
- 27. 1. 2027 je FOMC. FedWatch dává 83,8 % na zvýšení (Coinpaper, 21. 12.). Historicky je rozkmit LINK 4 h po rozhodnutí 1,57× vyšší než obvykle (n = 16, events.stats).
- Data CPI a NFP v lednu jsem neověřil, protože kalendář se nenačetl.

## Spolehlivost
Všech 7 vrstev má po 32 vyhodnoceních verdikt ❌. Brier je 0,594–0,653 a skill proti základu od −0,082 (technika) po +0,015 (geopolitika). Proto se celek rovná historickému základu. Celkový verdikt není ✅, takže platí strop 0,65 (je dodržen).

FAKTA: čísla z datového listu (ranní běh 31. 12.), z podkladu prepare, z logů desku a z Coinpaper (FedWatch).
ODHAD: posuny vrstev o ±2–6 p. b. od základu a pravděpodobnosti scénářů.

Nejde o finanční poradenství.
