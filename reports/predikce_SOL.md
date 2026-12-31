# 🔮 SOL – predikce ceny (31. 12. 2026, 60,37 $)
Celkově 7 dní: ↑ 34 % · → 35 % · ↓ 31 %   (růst = nad 63,52 $, pokles = pod 57,37 $, práh ±5,22 %)
Celkově 30 dní: ↑ 38 % · → 30 % · ↓ 32 %   (růst = nad 67,07 $, pokles = pod 54,33 $, práh ±11,11 %)
Kam se přiklání většina: trh čeká jestřábí Fed – zvýšení sazeb 27. 1. 2027 na ~89 % podle event kontraktů a ~82–83 % podle futures ([kalkine.ca, 29. 12.](https://kalkine.ca/news/economic-news/with-january-rate-hike-odds-as-high-as-89-what-might-wednesdays-fed-minutes-tell-markets)). Funding SOL na Hyperliquidu +11 % p.a. = mírná převaha longů, ne přeplnění (datový list).

> Referenční cena 60,37 $ = denní close 30. 12. (záložní CSV). Datový list je z **ranního běhu GitHub Actions 31. 12. (13:30 UTC)**. Živý factsheet v sandboxu nešel spustit, chybí ccxt. Podle datového listu byla SOL v 13:30 UTC na 62,45 $ (+3,5 % nad referencí), takže k prahu růstu za 7 dní zbývá jen ~1,7 %.
> **Celek = historický základ.** Všechny vrstvy včetně historie mají v `layer_track_record` verdikt ❌ (n = 32), takže je z celku vyřazuji. Vrstvy níž jsou jen záznam pro měření.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 38 · → 31 · ↓ 31 (nízká, vyřazená). Denní trend je dolů: cena je 28 % pod EMA200 1D, týdenní RSI 33,6 a cena leží 7,7 % nad 52týdenním dnem. Krátkodobě 1H HH+HL, RSI 69, delta 24 h +25,5 % objemu a cena 62,45 $ u high minulého týdne 62,65 $. Pro 7 dní dávám ↑ 40 / → 34 / ↓ 26, protože cena už je blízko prahu.
- 👥 Tradeři a deriváty: ↑ 37 · → 30 · ↓ 33 (nízká, vyřazená). Funding 11 % p.a. roste (7 dní Ø 4,9 %), OI 304 mil. $ máme jen jako snímek. Opce pro SOL nejsou. Polymarket má jen trh na rok 2026, který dnes končí (↑70 $ 2,4 ¢, ↓50 $ 2,8 ¢; [Polymarket](https://polymarket.com/event/what-price-will-solana-hit-before-2027), snímek 30. 12.), takže pro tento horizont nic neříká.
- 💬 Sentiment a o čem se mluví: ↑ 37 · → 30 · ↓ 33 (nízká, vyřazená). Fear & Greed je 19 (týden zpět 13, průměr 30 dní 10). Extrémní strach beru jen jako kontrariánský kontext. 🌡️ Nálada 19 = silně medvědí (mood_log 31. 12.). Zmínky SOL v médiích jsou na obvyklé úrovni (ratio 1,0, scout.json). Negativní titulky: Coinbase ztratila 87,5 mil. $ kvůli chybě v SOL vkladech, 21Shares zavírá SOL ETF (Decrypt 30. 12.).
- 🏦 Makro a ekonomická politika: ↑ 34 · → 29 · ↓ 37 (střední, vyřazená). Zápis z FOMC ukazuje další zvýšení sazeb v roce 2027 (titulky 31. 12., datový list). DXY 107,1 je nad MA50, US10Y 5,06 % nad MA50, QQQ pod MA50 a VIX za 5 dní +14,5 %. Korelace SOL s QQQ je 0,5.
- 🌍 Geopolitika a události: ↑ 35 · → 30 · ↓ 35 (nízká, vyřazená). Trump zavedl nová cla na měď (NBC News a London South East, 31. 12.) a sílí obavy kolem Íránu, ropa roste (Israel Hayom a LSE, 31. 12.). 🧊 Křehkost K +0,57 = křehký trh: špatné zprávy se dotahují (+1,07), dobré mažou (−0,79).
- ⛓️ On-chain: ↑ 35 · → 30 · ↓ 35 (nízká, vyřazená). TVL Solany je 3,92 mld. $ (7 dní −2,6 %, 30 dní −16,5 %). Stablecoiny 278,6 mld. $ (7 dní +0,15 %, 30 dní −0,27 %) ukazují, že nový kapitál nepřitéká (DefiLlama).
- 📜 Historie (základ): ↑ 37,6 · → 30,4 · ↓ 32,0 (n = 2396). Pro 7 dní ↑ 33,7 · → 35,3 · ↓ 31,0 (n = 2419).

## Scénáře 30 dní
1. Býčí průraz (35 %): 67,07–82,81 $ · spouštěč: denní close nad 62,65 $ a 65 $, strach dál odeznívá, FOMC 27. 1. bez dalšího jestřábího překvapení · zneplatní: denní close pod 59,38 $.
2. Pokračování v pásmu (30 %): 54,33–67,07 $ · spouštěč: lednové zvýšení sazeb už je naceněné, cena osciluje kolem POC 60,35 $ · zneplatní: close mimo pásmo.
3. Medvědí – nové 52t dno (25 %): 47,87–54,33 $ · spouštěč: cena prolomí 53,00 $, jestřábí FOMC 27. 1., výnos 10Y nad 5 %, TVL dál klesá · zneplatní: návrat nad 56,52 $ a týdenní close nad 60 $.
4. Šok (10 %): 40,52–47,87 $ · spouštěč: bezpečnostní incident v ekosystému Solany, eskalace kolem Íránu nebo cla v křehkém trhu · zneplatní: návrat nad 53 $ do 3 dní.

Pásma vycházejí z prahů v podkladu a ze sekce `scenarios` (4 týdny: 10. percentil 47,87 $, 90. percentil 82,81 $; 13 týdnů: 10. percentil 40,52 $).

## Klíčová data a události v horizontu
- 27. 1. 2027 – FOMC, trh čeká zvýšení sazeb s pravděpodobností ~82–89 % (kalkine.ca). Rozkmit SOL 4 h po FOMC byl historicky 1,53× vyšší než obvykle (datový list, events.stats).
- Kalendář na příští týden se do datového listu nenačetl (ForexFactory HTTPError). Data NFP a CPI jsem v tomto běhu neověřil.
- 1. 1. – svátek, americké burzy zavřené.

## Spolehlivost
`layer_track_record` (n = 32 u každé vrstvy): žádná vrstva zatím nepřidává hodnotu, všechny mají verdikt ❌. Skill vůči základu: technika −0,082, tradeři −0,038, sentiment −0,009, makro −0,002, geopolitika +0,015, on-chain +0,010. Celek je proto čistý historický základ.
FAKTA = čísla z datového listu, z logů desku a z uvedených URL. ODHAD = pravděpodobnosti vrstev a scénářů.
Nejde o finanční poradenství.
