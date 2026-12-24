# 🔮 XRP – predikce ceny (24. 12. 2026, cena $0.7794)

Celkově 7 dní: ↑ 25,5 % · → 42,2 % · ↓ 32,3 %   (růst = nad $0.8143, pokles = pod $0.7460; práh ±4,47 %)
Celkově 30 dní: ↑ 25 % · → 38 % · ↓ 37 %   (růst = nad $0.8534, pokles = pod $0.7119; práh ±9,49 %)
Kam se přiklání většina: spíš dolů. Polymarket dával 54 % na dotek $0.70 před 2027 a 17 % na návrat k $1 před lednem ([cryptodaily, 13. 12. 2026](https://cryptodaily.co.uk/2026/12/xrps-odds-of-reaching-2-in-2027-fall-to-13-on-polymarket-from-as-high-as-80)). Kalshi dával 9 % na XRP nad $1 koncem prosince ([gncrypto, 19. 12. 2026](https://www.gncrypto.news/news/xrp-nears-0-80-as-etfs-post-zero-flows-on-nine-december-days/)). Funding na Hyperliquid je +11 % p.a., 7denní průměr +6,8 % p.a., takže longy nejsou přeplněné (datový list).

> Upozornění k datům: cena a svíčky v podkladu pocházejí ze zálohy (poslední close 22. 12. 2026). Živý datový list v sandboxu selhal, protože síť blokuje burzy a zprávy. Použil jsem datový list z 23. 12. 2026 ~12:41 UTC, tedy z doby před zveřejněním Core PCE a HDP (23. 12. 14:30 SEČ). Jejich výsledek v datech není. Kurzy Polymarketu a Kalshi jsou staré 5–11 dní.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 23 · → 37 · ↓ 40 (nízká jistota). Trend je dolů na 1D i 4H. Cena je 34 % pod EMA200 1D a pod EMA21 na týdnu (sklon −11 % za 4 týdny), v 52týdenním pásmu sedí na 5,5 % a RSI 1D je 41,7 (datový list `structure`, `scenarios.state`). Proti tomu: týdenní RSI 31 je blízko přeprodanosti a cena je uprostřed 20denního pásma. Datový list sám upozorňuje, že směr podle režimu se v testu nepotvrdil.
- 👥 Tradeři a deriváty: ↑ 24 · → 37 · ↓ 39 (nízká). Predikční trhy se kloní k poklesu (Polymarket 54 % na dotek $0.70, viz výše). Funding je mírně kladný a premium −0,04 % (Hyperliquid, OI $62 mil., jen snímek). V order booku převažují bidy v pásmu ±2 % (imbalance +0,25), ale jde o jednu burzu. Opční data pro XRP v datovém listu nejsou.
- 💬 Sentiment a o čem se mluví: ↑ 27 · → 38 · ↓ 35 (nízká). Fear & Greed je 10 (Extreme Fear, 30denní průměr 9,5). Index 🌡️ nálady je 23, pásmo medvědí (mood_log 23. 12.). Extrémní strach beru jako kontrariánský kontext, proto lehce nad základem. Mince se v médiích zmiňuje 0,66× proti obvyklému průměru, takže žádný hype (scout.json). Radar vyprávění pro XRP nic konkrétního nemá.
- 🏦 Makro a ekonomická politika: ↑ 23 · → 38 · ↓ 39 (nízká). Fed 9. 12. 2026 zvýšil sazby o 25 b. b. na 4,00–4,25 % a Kalshi dával 82 % na další zvýšení 26.–27. 1. 2027 ([coinpaper, 18. 12. 2026](https://coinpaper.com/40723/will-the-fed-raise-interest-rates-again-in-january-2027)). US10Y je 5,01 % a DXY 106,35, oba nad MA50 (datový list `macro`). Proti tomu: QQQ za 5 dní +7,3 % a VIX 17,2 (−32 % za 5 dní). Korelace XRP s QQQ je 0,44.
- 🌍 Geopolitika a události: ↑ 24 · → 37 · ↓ 39 (nízká). 🧊 Křehkost K = +0,61, stav „křehký“ (před týdnem +0,35): špatné zprávy se dotahují (+0,94), dobré se smažou (−1,13). Dál tenká sváteční likvidita a čtvrtletní expirace opcí na Deribitu 25. 12. Konkrétní geopolitickou událost s přímým dopadem na XRP, ověřenou ze dvou zdrojů, jsem nenašel.
- ⛓️ On-chain a toky: ↑ 24 · → 37 · ↓ 39 (nízká). Spotové XRP ETF měly v prosinci (1.–18. 12.) čistý odliv asi $36,1 mil. a 9 ze 13 dnů nulové toky. Aktiva klesla z $1,07 mld. na $844,9 mil. ([gncrypto](https://www.gncrypto.news/news/xrp-nears-0-80-as-etfs-post-zero-flows-on-nine-december-days/)). Stablecoiny jsou za 30 dní −1,19 % a TVL XRPL −16 % (DefiLlama v datovém listu).
- 📜 Historie (základ): 30 d ↑ 25,9 · → 38,5 · ↓ 35,6; 7 d ↑ 26 · → 42,2 · ↓ 31,8 (n = 3271 / 3294, podklad `base_rates`).

Všechny vrstvy mají nízkou jistotu, proto váhu 1. Žádná vrstva nebyla vyřazena, protože `layer_track_record` je zatím prázdný. Celek počítám jako 0,5 × historie + 0,5 × průměr vrstev. Žádný výsledek nepřekračuje 0,65.

## Scénáře 30 dní
1. Pokračování v pásmu (38 %): $0.712 – $0.853. Spouštěč: sváteční tenká likvidita a ploché toky do ETF, cena drží 7denní hodnotovou oblast $0.744–0.788. Zneplatní ho denní close nad $0.853 nebo pod $0.712.
2. Medvědí pokračování (30 %): $0.61 – $0.712. Spouštěč: ztráta týdenního low $0.716, další odliv z ETF a jestřábí data před FOMC 26.–27. 1. 2027. Zneplatní ho návrat nad $0.80.
3. Býčí průraz (24 %): $0.853 – $1.10. Spouštěč: denní close nad likviditou $0.80 (týdenní high $0.8027), pak nad $0.853. Podpořit by ho mohl upgrade XRPL 31. 12. (30 z 35 hlasů validátorů, gncrypto) a úleva po extrémním strachu. Zneplatní ho close pod $0.745.
4. Šok / kapitulace (8 %): $0.50 – $0.61. Spouštěč: prolomení prosincového dna $0.64 (4. 12.) a 10. percentilu 4týdenního pásma $0.607 při výprodeji BTC. Zneplatní ho rychlý návrat nad $0.64.

## Klíčová data a události v horizontu
- pá 25. 12. 09:00 SEČ: čtvrtletní expirace opcí BTC/ETH na Deribitu (datový list `events`). Titulek CryptoSlate uvádí u XRP „$52 milionů v opcích na Vánoce“ (scout.json, viděl jsem jen titulek).
- pá 25. 12. 00:30 SEČ: Tokyo Core CPI (odhad 3,2 %, minule 2,9 %).
- 31. 12. 2026: upgrade XRP Ledger ([gncrypto](https://www.gncrypto.news/news/xrp-nears-0-80-as-etfs-post-zero-flows-on-nine-december-days/)).
- 8. 1. 2027: NFP (research/lessons.md).
- 18. 1. 2027: termín OCC k žádostem podle GENIUS Act (titulek Elliptic v datovém listu).
- 26.–27. 1. 2027: FOMC, Kalshi 82 % na zvýšení o 25 b. b. (stav k 18. 12.).
- Kalendář na příští týden v datovém listu chybí (chyba ForexFactory nextweek).

## Spolehlivost
`layer_track_record` je prázdný, takže zatím málo dat. Úspěšnost vrstev pro tuto minci ani celkově ještě není ověřená.

FAKTA (se zdrojem): ceny, úrovně, funding, makro, F&G, křehkost (datový list z 23. 12.), toky do ETF, sazby Fedu a kurzy Polymarketu a Kalshi (URL výše, data 11.–19. 12. 2026).

ODHAD: pravděpodobnosti po vrstvách, pravděpodobnosti scénářů a jejich spouštěče. Odchylky od základu jsou malé (±2–5 p. b.), protože fakta směřující dolů vyvažuje extrémní strach a přeprodanost na týdnu.

Nejde o finanční poradenství.
