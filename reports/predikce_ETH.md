# 🔮 ETH – predikce ceny (24. 12. 2026, $1 545)

Celkově 7 dní: ↑ 31 % · → 39 % · ↓ 30 %   (růst = nad $1 617, pokles = pod $1 476; práh ±4,66 %)
Celkově 30 dní: ↑ 34 % · → 32 % · ↓ 34 %   (růst = nad $1 698, pokles = pod $1 406; práh ±9,9 %)
Kam se přiklání většina: trh čeká spíš pásmo, rizika jsou zhruba symetrická.
- Polymarket „What price will Ethereum hit in 2026?“ (uložená kopie z 18. 12., ETH tehdy $1 415): dotek $1 750 do 31. 12. 13 %, dotek $1 250 35 %.
- Zrcadlo Polymarketu (polymarkets.co.il, kolem 23. 12., 8 dní do konce): dotek $1 700 v prosinci 27 %, $1 400 29 %.
- Kalshi (kopie z 15. 12.): kolem 80 % na další zvýšení sazeb Fedu 28. 1. 2027.

> Datový list není živý. Živý datový list v sandboxu selhal (síť blokuje burzy a zprávy), proto je použitý snímek `research/predict_input/fs_ETH.json` z 23. 12. 2026 kolem 12:41 UTC. Podklad (prahy a základ) počítá ze svíček ze zálohy, poslední close je z 22. 12. 2026. Data o derivátech, opcích a order booku jsou tedy asi 18 h stará.

## Podle vrstev (30 dní)
- 📈 Indikátory (↑ 32 % · → 33 % · ↓ 35 %, jistota střední). Denní trend je dolů a cena je 25 % pod 1D EMA200 ($2 065). Týdenní close je pod EMA21 ($1 990), týdenní RSI 33,8, pokles z maxima −68,8 %. Krátkodobě se ale cena odrazila: 1D close $1 546 je nad 1D EMA20 ($1 514) a 1H trend je nahoru. Práh růstu $1 698 sedí skoro přesně na 1D EMA50 ($1 701), tedy na odporu. Zdroj: datový list, sekce structure a scenarios.
- 👥 Tradeři a deriváty (↑ 33 % · → 32 % · ↓ 35 %, jistota nízká). Funding na Hyperliquidu je +11 % p.a. (7denní průměr 8,3 %), longy tedy nejsou přeplněné. 25Δ skew je +5,6, puty jsou dražší. Put/call OI je 0,57. Implikovaný 7denní pohyb ±9,3 % (IV 30 dní 67 %) je pod realizovanou volatilitou 76,7 %. Titulek „Ether holds above $1,500 as short sellers take $411M liquidation hit“ (PrimeXBT, 23. 12.) ukazuje, že vyčištění shortů už proběhlo. Polymarket je zhruba symetrický. Cílové ceny analytiků na rok 2027 jsem v ověřitelném zdroji nenašel (článek FXStreet z 22. 12. žádné neuvádí). Zdroj: datový list (derivatives, options, events), Polymarket.
- 💬 Sentiment a o čem se mluví (↑ 36 % · → 31 % · ↓ 33 %, jistota nízká). Fear & Greed je 10 (Extreme Fear) a 30denní průměr 9,5, což je kontrariánský kontext, ne signál. 🌡️ Nálada je 23 (pásmo medvědí, 23. 12.). 📡 Radar vyprávění od 21. 12. zaznamenal 30 bull a 22 bear titulků, takže zdroje se neshodují. O ETH se mluví méně než obvykle: 10 zmínek za 24 h proti průměru 12,7 (ratio 0,79, scout.json).
- 🏦 Makro a ekonomická politika (↑ 31 % · → 32 % · ↓ 37 %, jistota nízká). Fed 9. 12. zvýšil sazby na 4,00–4,25 % a pro rok 2027 signalizuje další zvyšování (CryptoBriefing, 12. 12.). Kalshi dává kolem 80 % na zvýšení 28. 1. Core PCE za listopad vyšel 3,4 % proti prognóze 3,4 % (forexfundamentals). CryptoSlate ale 23. 12. popsal reakci BTC na inflační data jako „twice as severe as usual“. US10Y je 5,01 % a nad MA50, DXY je 106,4 a nad MA50. Proti tomu QQQ za 5 dní +7,3 % a VIX 17,2 (−32 % za 5 dní). Korelace ETH s QQQ je 0,55. Zdroj: datový list (macro) a uvedené URL.
- 🌍 Geopolitika a události (↑ 33 % · → 32 % · ↓ 35 %, jistota nízká). 🧊 Křehkost je K +0,61 (křehký, před týdnem +0,35): špatné zprávy se dotahují (+0,94), dobré se smažou (−1,13). V pátek 25. 12. v 09:00 SEČ je čtvrtletní expirace opcí na Deribitu (max pain $1 500) a likvidita je sváteční, tenká. Konkrétní geopolitickou událost ≤ 72 h s přímou vazbou na krypto, potvrzenou dvěma zdroji, jsem nenašel. Zákon o zákazu sázek na válku na predikčních trzích je regulace predikčních trhů, ne ETH. Kalendář na příští týden v datovém listu chybí (HTTPError).
- ⛓️ On-chain (↑ 32 % · → 32 % · ↓ 36 %, jistota nízká).
  - Stablecoiny za 7 dní −0,7 % (−1,97 mld. USD), za 30 dní −1,19 % (DefiLlama).
  - TVL Etherea za 7 dní +6,6 %, za 30 dní −10,9 %.
  - Toky do spotových ETH ETF jsou od začátku roku do 8. 12. zhruba −1,82 mld. USD (FXStreet podle SoSoValue). 23. 12. byly titulky smíšené: „$47.8M Spot ETF Inflows“ (Altcoin Buzz) a „Crypto ETFs Record $105.2 Million in Outflows“ (FinanceFeeds, BTC a ETH dohromady).
  - Fronta na výstup ze stakingu byla 15. 12. kolem 1,45 mil. ETH proti 336 825 ETH na vstupu (FXStreet).
- 📜 Historie (základ): ↑ 35 % · → 32,1 % · ↓ 33 % (n = 3 271, beze změny z podkladu).

7 dní: všechny vrstvy jsou do ±2 p. b. od základu (↑ 31,5 / → 38,9 / ↓ 29,6) a žádná jasná asymetrie tam není.

## Scénáře 30 dní
1. Pokračování v pásmu (38 %): $1 406 – $1 698. Spouštěč: cena se drží kolem POC $1 479 a VAH $1 568, svátky a expirace 25. 12. ji přitahují k $1 500. Zneplatní denní close nad $1 698 nebo pod $1 406.
2. Býčí průraz (27 %): $1 698 – $2 250. Spouštěč: denní close nad $1 701 (1D EMA50) a nad likviditou $1 584–1 589, k tomu obrat ETF na přítoky a NFP 8. 1. 2027 bez jestřábího překvapení. Zneplatní close zpět pod $1 500.
3. Medvědí pokračování (27 %): $1 171 – $1 406. Spouštěč: ztráta poolů $1 457–1 462 a close pod $1 406, k tomu jestřábí data a další odliv z ETF a stablecoinů. Zneplatní návrat nad $1 589.
4. Šok pod cyklické dno (8 %): $900 – $1 171. Spouštěč: průraz dna $1 243 z 5. 12. na šokové zprávě (kvantová hrozba, Fed, likvidace longů). Hranice $1 171 je 10. percentil 4týdenního pásma. Zneplatní udržení nad $1 243.

Upozornění: pravděpodobnosti scénářů jsou samostatný odhad a s celkovou 30denní predikcí nejsou úplně sladěné. Pásmo $1 406–1 698 je přesně výsledek „do strany“, ten má v celku 32 %, ve scénáři 38 %. Do logu to už zapsané je, proto to opravuji jen tady v textu.

## Klíčová data a události v horizontu
- 25. 12. 09:00 SEČ: čtvrtletní expirace opcí BTC/ETH na Deribitu (datový list).
- 25. 12. 00:30: Tokyo Core CPI (prognóza 3,2 %, datový list).
- 8. 1. 2027: NFP (podle research/lessons.md; v kalendáři datového listu chybí).
- 28. 1. 2027: FOMC, je už mimo 30denní horizont (do 23. 1.). Trh ho ale bude naceňovat dopředu (Kalshi kolem 80 % na zvýšení).
- Q1 2027: upgrade Hegotá s postkvantovými podpisy, mainnet Glamsterdam v roce 2027 (FXStreet, 22. 12.). Přesné datum není.

## Spolehlivost
- Úspěšnost dosavadních predikcí: zatím málo dat (`layer_track_record` je prázdný). Všechny vrstvy jsou proto v celku a historie má váhu 0,5.
- FAKTA (se zdrojem): čísla z datového listu z 23. 12. a podkladu z 22. 12., Polymarket (kopie 18. 12. a zrcadlo kolem 23. 12.), Kalshi (kopie 15. 12.), Fed (CryptoBriefing 12. 12.), Core PCE (forexfundamentals), ETF a staking (FXStreet 22. 12.).
- ODHAD: všechny pravděpodobnosti vrstev a scénářů. Odchylky od základu jsou malé (≤ 4 p. b.), protože fakta jdou proti sobě: jestřábí Fed, odliv kapitálu a křehkost proti extrémnímu strachu, odrazu ode dna a risk-on akciím.

Nejde o finanční poradenství.
