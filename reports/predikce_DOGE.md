# 🔮 DOGE – predikce ceny (22. 12. 2026, referenční cena $0.048793)

Celkově 7 dní: ↑ 26,0 % · → 40,0 % · ↓ 34,0 %   (růst = nad $0.051466, pokles = pod $0.046259; práh ±5,48 %)
Celkově 30 dní: ↑ 28,5 % · → 33,5 % · ↓ 38,0 %   (růst = nad $0.054488, pokles = pod $0.043693; práh ±11,67 %)
Kam se přiklání většina: Na trhu převládá strach, ale polevuje. Fear & Greed je 14 (Extreme Fear), před týdnem 6 a průměr za 30 dní 9,5 (alternative.me, datový list). 🌡️ Nálada je 21, tedy medvědí, a postupně roste: 17 → 19 → 21 (mood_log 19.–21. 12.). Na derivátech se ale dav přiklání k longům. Binance Futures long/short je 1,91 (65,6 % long), u top traderů 2,40 a funding byl 0,0059 % ([blockchain.news, 13. 12.](https://blockchain.news/news/20261213-price-prediction-doge-etf-assets-slip-to-721m-as)). Predikční trhy na DOGE pro naše prahy nemám. Polymarket „What price will Dogecoin hit before 2027“ dává pád na $0.02 do 31. 12. jen ~2,4 % a růst na $0.16 ~0,5 % ([cryptorank.io](https://cryptorank.io/prediction-markets/what-price-will-dogecoin-hit-before-2027), datum načtení stránka neuvádí).

> **Stáří dat:** Prahy vycházejí z denního close 20. 12. ($0.048793). Svíčky jsou ze zálohy predict_input. **Datový list je ze včerejška** (GitHub Actions, 21. 12. 13:33 UTC), protože živý datový list v sandboxu selhal na blokované síti. V datovém listu je 1H close $0.04775, tedy −2,1 % pod referencí. Do prahu poklesu za 7 dní tak zbývá jen −3,1 %, do prahu růstu +7,8 %. Proto AI vrstvy pro 7 dní začínají mírně pod `base_rates` u růstu a nad nimi u poklesu, zhruba od ↑27/→39/↓34.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 27 · → 33 · ↓ 40 (střední; 7d ↑25/→38/↓37). Denní graf je v sestupném trendu: cena je −36,7 % pod EMA200 a pod EMA20 ($0.04945), RSI 1D je 44. Týdenní graf je pod EMA21 ($0.0703) se sklonem −11,6 % za 4 týdny, RSI 31,8, cena je na 6 % 52týdenního rozpětí a −93,4 % od maxima z 2021. Krátkodobě převažují prodávající: 1H LH+LL, RSI 38, delta za 24 h −62,6 % objemu při objemu 1,44× nad týdenním průměrem. 4H je HH+HL. Pod cenou leží zásoba likvidity $0.0444 a low minulého týdne $0.0427 (datový list, structure/levels/orderflow).
- 👥 Tradeři a deriváty: ↑ 28 · → 34 · ↓ 38 (nízká; 7d ↑26/→39/↓35). Funding na Hyperliquid je −2,1 % p.a. (24 h +8,2 %, 7 dní +5,4 %) a premium −0,06 %, takže longy nejsou přeplněné. OI je $18,0 mil., ale jen jako snímek. Za 24 h cena −6,5 %. Order book je do 1 % mírně na straně nákupů (imbalance +0,12, jen jedna burza). Na Binance byl 13. 12. poměr long/short 1,91 a u top traderů 2,40 (blockchain.news). Dav je tedy v longu, což bývá mírně medvědí. Opce pro DOGE nejsou.
- 💬 Sentiment a o čem se mluví: ↑ 30 · → 34 · ↓ 36 (nízká; 7d ↑28/→39/↓33). F&G 14 a nálada 21 se zvedají z extrému, což je kontrariánský kontext, ne signál. 📡 Radar je smíšený u zdrojů s úspěšností nad 55 %. @glassnode je 21. 12. dvakrát medvědí (BTC zaostává za akciemi, OI roste do výprodeje) a jednou býčí. @wublockchainenglish je 22. 12. býčí („Arthur Hayes Turns Bullish for the Next Three Months“). DOGE ve scoutu nemá zvýšený počet zmínek a na CoinGecko netrenduje (scout 22. 12.). Titulek „Dogecoin exploit stole 40 million DOGE“ (TradingView 21. 12.) je negativní, ale 40 mil. DOGE je při ceně ~$0.048 ≈ $1,9 mil. Detaily jsem neověřil, stránka HTX se nenačetla.
- 🏦 Makro a ekonomická politika: ↑ 27 · → 33 · ↓ 40 (střední; 7d ↑26/→38/↓36). Fed 9. 12. zvedl sazby o 25 b. b. na 4,00–4,25 %. Kalshi dává ~82 % na další zvýšení 27. 1. 2027 ([coinpaper, 18. 12.](https://coinpaper.com/40723/will-the-fed-raise-interest-rates-again-in-january-2027)). Na kalshi.com (kopie z 15. 12.) je „above 4.25 %“ za 80 % ([Kalshi](https://kalshi.com/events/KXFED-27JAN)). DXY 106,2 je nad MA50, US10Y je 4,98 % a reálný 10letý výnos 2,8 % (@glassnode 21. 12.). Proti tomu: VIX 17,4 (za 5 dní −29 %), QQQ za 5 dní +5,8 %, ale pod MA50. Korelace DOGE s QQQ je 0,65. 23. 12. vychází Core PCE (prognóza 0,2 % m/m) a GDP (datový list).
- 🌍 Geopolitika a události: ↑ 28 · → 33 · ↓ 39 (nízká; 7d ↑26/→38/↓36). 🧊 Křehkost K je +0,49 a roste (před týdnem +0,26): špatné zprávy se dotahují (+0,94), dobré se smažou (−0,84). Titulky z datového listu: „Oil Extends Advance as Iran Steps Up Tanker Attacks“ (Bloomberg 21. 12.) a cla 50 % na kanadská auta (Yahoo Finance 19. 12.). Druhý nezávislý zdroj k Íránu jsem neověřil, proto jistota nízká. Blíží se svátky s nízkou likviditou a 25. 12. je čtvrtletní expirace opcí BTC/ETH. Kalendář na příští týden se nenačetl (HTTPError).
- ⛓️ On-chain: ↑ 28 · → 33 · ↓ 39 (nízká; 7d ↑26/→38/↓36). Stablecoiny jsou na 279,1 mld. USD, za 7 dní −0,7 % a za 30 dní −0,9 % (DefiLlama). BTC ETF měly týdenní odtok $900 mil. a BTC kleslo pod $46k (Cointelegraph 21. 12., datový list). Spotová DOGE ETF drží jen ~$7,21 mil. a všechny dny s aktivitou byly odtoky (blockchain.news 13. 12.). Data přímo ze sítě DOGE nemám. Coinbase přesouvá úschovu DOGE na nové klíče do 28. 2. 2027 a velké přesuny mohou on-chain alerty mylně číst jako prodeje (scout, Crowdfund Insider).
- 📜 Historie (základ): 7d ↑ 25,9 · → 41,9 · ↓ 32,3; 30d ↑ 29,3 · → 33,8 · ↓ 36,9 (n ≈ 3 290 / 3 270 dní při stejné volatilitě).

Celek = 0,5 × historie + 0,5 × vážený průměr AI vrstev (střední 2, nízká 1). `layer_track_record` je prázdný, takže se žádná vrstva nevyřazuje. Strop 0,65 se neuplatnil.

## Scénáře 30 dní
1. Býčí průraz (28 %): $0.0545 – $0.0746. Spouštěč: denní close nad $0.0545, tedy nad high minulého týdne $0.05103 a VAH $0.0504, mírné PCE 23. 12. a odraz BTC. Pomohlo by i vytlačení shortů z extrémního strachu. Zneplatní ho denní close pod $0.0444.
2. Pokračování v pásmu (34 %): $0.0437 – $0.0545. Spouštěč: sváteční nízká likvidita, funding u nuly a cena kolem POC $0.0478. Zneplatní ho close nad $0.0545 nebo pod $0.0437.
3. Medvědí pokračování (30 %): $0.0357 – $0.0437. Spouštěč: ztráta $0.0427 a 52týdenního minima $0.04182, další odtoky z ETF a ocenění zvýšení sazeb Fedem 27. 1. Zneplatní ho týdenní close nad $0.0510.
4. Šok (8 %): $0.025 – $0.0357. Spouštěč: pád pod 10. percentil 4týdenního pásma, tedy kapitulace BTC, hack nebo regulační či geopolitický šok. Zneplatní ho rychlý návrat nad $0.040.

Pásma $0.0357 a $0.0746 jsou 10. a 90. percentil 4týdenního rozpětí (datový list, scenarios).

## Klíčová data a události v horizontu
- 22. 12. 16:00 SEČ: CB Consumer Confidence (prognóza 101,6).
- 23. 12. 14:30 SEČ: Core PCE m/m (prognóza 0,2 %, minule 0,3 %) a Final GDP q/q (4,3 %).
- 24. 12. 02:05 SEČ: projev guvernéra BOJ Uedy. 25. 12. 00:30: Tokyo Core CPI.
- 25. 12. 09:00 SEČ: čtvrtletní expirace opcí BTC/ETH na Deribitu.
- 29. 12.: vyhodnocení 7denního horizontu.
- 8. 1. 2027: report o zaměstnanosti za prosinec (Kalshi).
- 21. 1. 2027: vyhodnocení 30denního horizontu.
- 27. 1. 2027: FOMC, už mimo 30denní horizont, ale cenu ovlivňuje předem (Kalshi ~80–82 % na zvýšení).

## Spolehlivost
`layer_track_record` je zatím prázdný, takže dat je zatím málo. Předchozí predikce DOGE (19. a 20. 12.) ještě nejsou vyhodnocené.
FAKTA: čísla z datového listu z 21. 12. 13:33 UTC (ze včerejška), z mood_log, narrative_log a scout.json a z webových zdrojů s odkazy výše (blockchain.news 13. 12., coinpaper 18. 12., Kalshi 15. 12., cryptorank). Long/short z CoinGlass a FedWatch jsem neověřil.
ODHAD: všechny pravděpodobnosti vrstev a scénářů. Odchylky od `base_rates` jsou malé, ±2–4 p. b. Na straně poklesu stojí jestřábí Fed, odtok kapitálu, křehký trh, sestupný trend a dav v longu. Proti tomu stojí extrémní strach, který polevuje, a funding u nuly.
Nejde o finanční poradenství.
