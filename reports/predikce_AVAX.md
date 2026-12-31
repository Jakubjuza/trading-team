# 🔮 AVAX – predikce ceny (31. 12. 2026, cena $5,62)

Celkově 7 dní: ↑ 29 % · → 38 % · ↓ 34 %   (růst = nad $5,86, pokles = pod $5,40; práh ±4,13 %)
Celkově 30 dní: ↑ 29 % · → 34 % · ↓ 37 %   (růst = nad $6,12, pokles = pod $5,17; práh ±8,73 %)
Kam se přiklání většina: k riziku poklesu kvůli makru. Kalshi dává zhruba 87 % na zvýšení sazeb o 25 bp na FOMC 27. 1. 2027 ([kalshi.com](https://kalshi.com/economics/fed-rate-odds), stav kolem 30. 12.). Fear & Greed je 19, Extreme Fear (alternative.me). Funding AVAX na Hyperliquid je za 7 dní −1,7 % p.a., tedy prakticky neutrální. Predikční trh na cenu AVAX ani cílové ceny analytiků jsem neověřil.

> Celek = historický základ. Všechny vrstvy mají v `layer_track_record` verdikt ❌ (n = 32), takže jsou z celku **vyřazené**. Odhady vrstev se zapisují a dál měří.
> Datový list je z ranního běhu GitHub Actions (31. 12., 13:30 UTC). Živý factsheet v sandboxu nejde spustit, protože chybí ccxt. Svíčky v podkladu jsou ze záložního CSV, poslední close je z 30. 12.

## Podle vrstev (30 dní)
- 📈 Indikátory (vyřazené): ↑ 27 · → 33 · ↓ 40. Denní trend je dolů: cena je pod EMA20 1D (5,81), EMA50 (6,40) i EMA200 (7,92, −28,9 %), RSI 1D je 41,7. Týden je pod EMA21 a měsíc pod SMA10, cena je 5,9 % nad 52týdenním dnem (5,04). Proti tomu stojí krátkodobý odraz: RSI 4H je 52 a odhad delty za 24 h +45 % objemu.
- 👥 Tradeři a deriváty (vyřazené): ↑ 29 · → 34 · ↓ 37. Funding je neutrální (24 h −4 %, 7 dní −1,7 % p.a.) a OI na Hyperliquid jen 10,6 mil. USD. Objem perpetuals spadl o 54,6 % (Kriptofoni, 31. 12.). Order book má převahu nabídek (+0,25), ale jen na jedné burze. Opce na AVAX nejsou.
- 💬 Sentiment a o čem se mluví (vyřazené): ↑ 31 · → 33 · ↓ 36. F&G je 19 (týden zpět 13, průměr za 30 dní 10) a 🌡️ nálada 19, silně medvědí. Extrémní strach je jen kontrariánský kontext. Ve scout.json o AVAX žádné zmínky nejsou.
- 🏦 Makro a ekonomická politika (vyřazené): ↑ 25 · → 33 · ↓ 42. Fed zvýšil 12. 12. sazby na 4,00–4,25 % a naznačil další zvýšení v roce 2027 ([cryptobriefing](https://cryptobriefing.com/fed-raises-rates-signals-more-hikes-in-2027-to-fight-inflation/)). US10Y je na 5,06 %, DXY na 107,1 nad MA50 a QQQ pod MA50 (yfinance). Korelace s QQQ za 30 dní je 0,6.
- 🌍 Geopolitika a události (vyřazené): ↑ 27 · → 33 · ↓ 40. FOMC 27. 1. 2027 padá do 30denního horizontu. 🧊 Křehkost K = +0,57 („křehký“): špatné zprávy se dotahují (+1,07), dobré se smažou (−0,79). Kalendář v datovém listu selhal (HTTPError). Konkrétní geopolitickou událost ověřenou ze dvou zdrojů jsem nenašel.
- ⛓️ On-chain (vyřazené): ↑ 28 · → 34 · ↓ 38. TVL Avalanche je 0,42 mld. USD (za 30 dní −2,1 %, DefiLlama) a stablecoiny celkem stojí na místě (za 30 dní −0,27 %). Spotová AVAX ETF měla od 13. do 30. 11. 11 seancí nulové toky, aktiva asi 35,8 mil. USD ([pluang](https://pluang.com/en/news-feed/etf-avalanche-tanpa-arus-selama-11-sesi), 1. 12.). Proti tomu: USDe na Avalanche se zdvojnásobilo na 332 mil. USD (Cryptonews.net, 31. 12.).
- 📜 Historie (základ): ↑ 29,2 · → 33,6 · ↓ 37,3 (n = 2233). Za 7 dní ↑ 28,7 · → 37,5 · ↓ 33,8 (n = 2256).

## Scénáře 30 dní
1. Býčí průraz (28 %): $6,12 – $7,46. Spouštěč: denní close nad 6,115 (high minulého týdne a horní práh) a návrat nad EMA20 1D 5,81. Zneplatní ho denní close pod 5,55 (VAL).
2. Pokračování v pásmu (34 %): $5,17 – $6,12. Spouštěč: žádná nová zpráva a čekání na FOMC 27. 1., cena se drží kolem POC 5,75. Zneplatní ho close mimo pásmo.
3. Medvědí pokračování (27 %): $4,57 – $5,17. Spouštěč: ztráta 5,476 (likvidita) a 52týdenního dna 5,04, případně jestřábí FOMC. Zneplatní ho close nad 5,86 (VAH).
4. Šok (11 %): $3,94 – $4,57. Spouštěč: prudký výprodej BTC nebo makro šok na křehkém trhu. Zneplatní ho rychlý návrat nad 5,04.

Pásma vycházejí z percentilů 4 a 13 týdnů v sekci `scenarios` (10. percentil za 4 týdny je 4,57, 90. percentil 7,46, 10. percentil za 13 týdnů 3,94).

## Klíčová data a události v horizontu
- 27. 1. 2027: FOMC, Kalshi kolem 87 % na zvýšení o 25 bp. Po FOMC je u AVAX historický rozkmit za 4 h 1,26× běžného.
- CME gap −2,88 % (pátek 5,912 → neděle 5,742) zatím není zavřený. Historicky se do 5 dní zavře 83 % gapů (n = 95), náhodná úroveň ale 64 %.
- REX-Osprey AVAX + Staking ETF: registrace účinná od 18. 12. 2026, začátek obchodování nebyl oznámen ([coinranking](https://coinranking.com/news/coin/avalanche)).
- Žádné datované unlocky ani upgrady v prosinci a lednu ([Snowreport Dec 2026](https://info.avax.network/snowreport-december-2026)). Poslední unlock 1,67 mil. AVAX byl 8. 11.

## Spolehlivost
Za 32 vyhodnocení žádná vrstva nepřekonala základ. Skill proti základu: technika −0,082, tradeři −0,038, sentiment −0,009, makro −0,002, geopolitika +0,015, on-chain +0,010. Všechny vrstvy mají verdikt ❌, proto celková predikce = historický základ.
FAKTA: čísla z datového listu (ranní běh) a z uvedených URL. ODHAD: rozložení pravděpodobností vrstev a scénářů.
Nejde o finanční poradenství.
