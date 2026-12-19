# 🔮 DOGE – predikce ceny (19. 12. 2026, referenční cena $0.044051)

Celkově 7 dní: ↑ 35,1 % · → 37,7 % · ↓ 27,2 %   (růst = nad $0.046398, pokles = pod $0.041823; práh ±5,33 %)
Celkově 30 dní: ↑ 31,6 % · → 33,5 % · ↓ 34,9 %   (růst = nad $0.049048, pokles = pod $0.039563; práh ±11,34 %)
Kam se přiklání většina: Na predikčním trhu „How high will DOGE get in December“ ([Public.com](https://public.com/prediction-markets/how-high-will-doge-get-in-december-f04lqfq), stránka neuvádí čas kurzů) má cena nad $0.07 do konce prosince 3 % a nad $0.08 7 %. Trh tedy nečeká velký růst. Fear & Greed je 10 (Extreme Fear, alternative.me, datový list 18. 12.). Kalshi dával 9. 12. pravděpodobnost 70 % na zvýšení sazeb Fedu v lednu 2027 ([Kalshi News](https://news.kalshi.com/p/fed-interest-rate-odds-january-hike-chances-surge-to-70-after-december-increase)). Long/short ratio napříč burzami (CoinGlass) jsem neověřil.

> **Pozor na referenční cenu:** Prahy se počítají od $0.044051, což je denní close z 16. 12. Svíčky jsou ze zálohy, protože živá burzovní data v sandboxu nejdou. Datový list je z **18. 12. ráno** (GitHub Actions 06:45 UTC). Ukazuje 1H close $0.04576, tedy 3,9 % nad referencí a jen 1,4 % pod prahem 7denního růstu. Aktuální cenu DOGE nemám, protože v research/scout.json (19. 12. 05:29 UTC) DOGE chybí v buzz i v trending. Scout ukazuje jen BTC: $46 922, za 24 h +5,4 %. Kvůli tomuto posunu všechny AI vrstvy začínají od výchozího bodu z normálního modelu, který počítá od $0.04576 (σ 4,56 %/den, mírný medvědí drift podle base_rates). Pro 7 dní to dává zhruba ↑45/→34/↓21, pro 30 dní ↑36/→34/↓30. Vrstva Historie zůstává podle pravidel na `base_rates`, a to stahuje celek k neutrálu.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 34 · → 33 · ↓ 33 (střední). Denní graf je v sestupném trendu (LH+LL), cena je pod EMA20/50/200, 41,5 % pod EMA200, RSI 1D 33,7. Týdenní graf je pod EMA21 se sklonem −11,6 % za 4 týdny, RSI 31,0. Cena stojí jen 2 % nad 52týdenním minimem $0.04182 a 94 % pod maximem z roku 2021. Krátkodobě se odráží: 4H je v horních 60 % rozpětí 20 svíček, RSI 4H 49,7. Likvidita nad cenou leží na $0.04766, $0.04821 a $0.048985, pod cenou na $0.044395 (datový list). Přeprodanost proti trendu vychází zhruba neutrálně, proto je vrstva mírně pod výchozím bodem.
- 👥 Tradeři a deriváty: ↑ 36 · → 34 · ↓ 30 (nízká). Funding na Hyperliquid je za 24 h +10,9 % p.a. a za 7 dní +0,4 % p.a., takže longy ani shorty nejsou přeplněné. OI na Hyperliquid je $18,2 mil. (jen snímek). Titulky ze 17. 12. hlásí růst OI DOGE o 5,13 % a celkové OI $569 mil. (TOKENPOST, Kriptofoni, datový list). Order book je mírně na straně bidů (imbalance ±0,5 % = +0,14). Opce pro DOGE nejsou. Predikční trh viz výše. Výrazná asymetrie tu není, vrstva drží výchozí bod.
- 💬 Sentiment a o čem se mluví: ↑ 34 · → 33 · ↓ 33 (nízká). F&G je 10, průměr za 30 dní 9,3, a 🌡️ nálada 15 (silně medvědí, 18. 12.). 📡 Radar vyprávění za 16.–19. 12. má vážený součet −4,5, tedy mírně medvědí. Ze spolehlivých zdrojů (n ≥ 10, úspěšnost nad 55 %) jsou @wublockchainenglish −4 a @WatcherGuru −1 medvědí, @glassnode +1. K samotné minci: House of Doge stáhla odvolání proti Nasdaqu a věřitel požaduje $5,82 mil. (Crypto News, 17. 12.). Proti tomu Benzinga 17. 12. píše, že DOGE stoupl o 5 % a tradeři vyhlížejí dno. DOGE není mezi mincemi se zvýšeným počtem zmínek (scout).
- 🏦 Makro a ekonomická politika: ↑ 33 · → 33 · ↓ 34 (střední). Fed v prosinci zvedl sazby o 25 b. b. na 4–4,25 % a Kalshi dává 70 % na další zvýšení v lednu (Kalshi, 9. 12.). ECB zvedla sazby 17. 12. (Economic Times, Reuters, datový list). US10Y je na 4,97 % a DXY nad MA50. Proti tomu stojí QQQ, který za den přidal 4,45 %, a VIX, který klesl na 20,4. Korelace DOGE s QQQ je za 30 dní 0,65.
- 🌍 Geopolitika a události: ↑ 33 · → 33 · ↓ 34 (nízká). 🧊 Křehkost je K +0,39 (křehký trh): špatné zprávy se dotahují (+0,58), dobré se smažou (−0,68). EU přijala nový balík sankcí proti Rusku, který zasahuje i krypto (CoinDesk, The Block, 17. 12.). ECB uvádí, že inflaci zhoršila válka s Íránem (Economic Times, 17. 12.). Kalendář na příští týden se nenačetl (HTTPError) a blíží se svátky s nízkou likviditou.
- ⛓️ On-chain: ↑ 34 · → 33 · ↓ 33 (nízká). DOGE ETF mají za 30 obchodních dní 29 sezení s nulovými toky a odtoky asi $409 tis. Fondy drží asi 157 mil. DOGE, zhruba 0,1 % oběhu. Bitwise svůj DOGE ETF v říjnu uzavřel ([KuCoin, 29. 11.](https://kucoin.com/news/flash/dogecoin-etfs-record-no-positive-flows-as-institutional-demand-remains-low)). Stablecoiny jsou za 30 dní −1,89 % (DefiLlama). Coinbase převede DOGE do kvantově odolné úschovy do 28. 2. 2027. On-chain upozornění na velké přesuny tak můžou mylně vypadat jako prodeje (scout, Crowdfund Insider). Data přímo ze sítě DOGE nemám.
- 📜 Historie (základ): 7d ↑ 25,9 · → 41,8 · ↓ 32,3; 30d ↑ 29,3 · → 33,8 · ↓ 36,8 (n ≈ 3 270 dní při stejné volatilitě).

7denní vrstvy leží všechny kolem výchozího bodu ↑43–45 · →33–34 · ↓21–23, protože cena z 18. 12. stojí těsně pod prahem růstu. Celek se počítá jako 0,5 × historie + 0,5 × vážený průměr AI vrstev (váhy podle jistoty 2/1/1/2/1/1). Žádná vrstva nemá verdikt ❌, takže se nic nevyřazuje. Strop 0,65 se neuplatnil.

## Scénáře 30 dní
1. Býčí průraz (31 %): $0.0490 – $0.0672. Spouštěč: denní close nad likviditou $0.04821–0.04899 a nad high minulého týdne $0.05107, BTC drží rally nad ~$46k, short squeeze z extrémního strachu. Zneplatní ho denní close pod $0.0440.
2. Pokračování v pásmu (34 %): $0.0396 – $0.0490. Spouštěč: sváteční nízká likvidita, cena kolem POC 7d $0.0470, funding u nuly. Zneplatní ho close nad $0.05107 nebo pod $0.04182.
3. Medvědí pokračování (27 %): $0.0323 – $0.0396. Spouštěč: ztráta 52týdenního minima $0.04182, jestřábí Fed, další potíže House of Doge, pokles BTC. Zneplatní ho týdenní close nad $0.0479.
4. Šok (8 %): $0.025 – $0.0323. Spouštěč: pád pod 10. percentil 4týdenního pásma ($0.0323), tedy kapitulace BTC, hack nebo regulační či geopolitický šok. Zneplatní ho rychlý návrat nad $0.040.

## Klíčová data a události v horizontu
- 23. 12.: vyhodnocení 7denního horizontu (close).
- Konec roku a svátky: nízká likvidita. CME gap z minulého víkendu je uzavřený (datový list).
- Leden 2027: FOMC, Kalshi dává 70 % na zvýšení. Přesné datum jsem v ověřeném zdroji nenašel.
- Do 28. 2. 2027: Coinbase převede DOGE do nové úschovy (riziko falešných on-chain upozornění).
- Kalendář ForexFactory na příští týden se do datového listu nenačetl.

## Spolehlivost
Úspěšnost dosavadních predikcí: zatím málo dat (`layer_track_record` je prázdný, pro DOGE je to první záznam).
FAKTA (se zdrojem): ceny, úrovně, funding, OI, F&G, nálada, toky ETF, kurzy predikčního trhu a Kalshi a sazby výše.
ODHAD: všechny pravděpodobnosti a scénáře. Největší nejistota je aktuální cena DOGE. Poslední ověřený údaj je 1H close $0.04576 z 18. 12. 05:00 UTC. BTC od té doby podle scoutu přidal zhruba 5 % za 24 h, ale cenu DOGE za 19. 12. nemám. Kurzy na Public.com nemají časové razítko. Přehled Polymarketu „What price will Dogecoin hit before 2027“ na CryptoRank byl uložený z 22. 10., proto jsem ho nepoužil. Opce, long/short ratio a data přímo ze sítě DOGE chybí.

Nejde o finanční poradenství.
