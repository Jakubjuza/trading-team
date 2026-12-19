# 🔮 ADA – predikce ceny (19. 12. 2026, referenční cena $0.1204)

Celkově 7 dní: ↑ 39,8 % · → 33,3 % · ↓ 26,9 %   (růst = nad $0.1256, pokles = pod $0.1154; práh ±4,32 %)
Celkově 30 dní: ↑ 32,5 % · → 32,4 % · ↓ 35,1 %   (růst = nad $0.1314, pokles = pod $0.1103; práh ±9,14 %)
Kam se přiklání většina: spolehlivý kurz na ADA chybí. Kalshi trh „How low will Cardano get by the end of December 2026“ má celkový objem jen $447.76 a jeho ceny si odporují ([public.com](https://public.com/prediction-markets/how-low-will-cardano-get-by-the-end-of-december-2026-ubjgrpd)), proto ho nepoužívám. Deriváty: funding na Hyperliquid má 7denní průměr −10,9 % p.a., tedy přeplněné shorty; za 24 h je +10,5 % p.a. (datový list). Kalshi 10. 12. dával jen 26 % na to, že Fed v lednu sazby podrží ([Unusual Whales](https://unusualwhales.com/news/fed-january-hold-odds-fall-kalshi-2026-12-10)).

> **Pozor na referenční cenu:** $0.120418 je denní close z 16. 12. (záloha svíček, živá burzovní data v sandboxu nejdou) a prahy se počítají od ní. Datový list je z **18. 12. ráno** (GitHub Actions 06:46 UTC, 1H close $0.1270). ADA tedy už 18. 12. stála asi 5,5 % nad referencí, nad 7denním prahem růstu. research/scout.json (CoinGecko, 19. 12. 05:29 UTC) cenu ADA neobsahuje. BTC tam stojí na $46 922 (+5,4 % za 24 h), čerstvější cenu ADA ale nemám. AI vrstvy proto začínají od výchozího bodu, který tenhle posun zohledňuje: 7d ~↑52/→29/↓19, 30d ~↑40/→32/↓28 (normální model, σ 3,72 %/den, mírný medvědí drift podle base_rates). Teprve k němu přidávají vlastní fakta. Vrstva Historie podle pravidel zůstává na `base_rates`, což celek stahuje k neutrálu.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 36 · → 33 · ↓ 31 (střední). Na 1D je trend dolů: cena pod EMA20/50/200 (−37,3 % od EMA200), RSI 1D 40,8. Týden je pod EMA21 (sklon −11,5 %/4 t), RSI 33,5 a cena je 2,1 % nad 52týdenním minimem $0.1137. Krátkodobě 4H RSI 61,3 (82,7 % rozpětí), ale 1H má LH+LL a delta za 24 h −12,3 % objemu. Likvidita nad cenou je na $0.1306 a $0.1312, pod cenou na $0.1235 a $0.1192 (datový list).
- 👥 Tradeři a deriváty: ↑ 41 · → 32 · ↓ 27 (nízká). Funding 7d průměr −10,9 % p.a. dává prostor pro short squeeze. OI je $18,0 mil. (jen snímek, bez historie). Order book je na straně bidů (imbalance 0,37 do 0,5 %), jde ale o jednu burzu. Opce pro ADA nejsou a predikční trh je nepoužitelný (viz výše).
- 💬 Sentiment a o čem se mluví: ↑ 39 · → 32 · ↓ 29 (nízká). Fear & Greed je 10 (Extreme Fear, průměr 30 dní 9,3) a 🌡️ nálada 15 (silně medvědí, 18. 12.). Titulky z 17. 12. (datový list): podle Pluang je Ouroboros Leios hotový z 93 % s aktivací v Q1 2027, Investing.com píše o růstu +10 %. Kriptofoni zároveň píše o silném odporu komunity proti žádosti Cardano Foundation o 25 mil. ADA. Extrémní strach je kontrariánský kontext, ne signál.
- 🏦 Makro a ekonomická politika: ↑ 35 · → 32 · ↓ 33 (střední). Fed v prosinci zvedl sazby na 4,00–4,25 % a Kalshi 10. 12. dával jen 26 % na lednové podržení ([Unusual Whales](https://unusualwhales.com/news/fed-january-hold-odds-fall-kalshi-2026-12-10)). US10Y je na 4,97 % a DXY 105,85 nad MA50. Proti tomu stojí QQQ +4,45 % za den a VIX, který klesl na 20,4. Korelace ADA s QQQ je za 30 dní 0,69 (datový list).
- 🌍 Geopolitika a události: ↑ 36 · → 31 · ↓ 33 (nízká). 🧊 Křehkost K +0,39 (křehký): špatné zprávy se dotahují (+0,58), dobré se smažou (−0,68). Kalendář na příští týden se nenačetl (HTTPError) a čekají nás svátky s nízkou likviditou. Konkrétní geopolitickou událost z posledních 72 h, kterou by potvrdily dva zdroje, jsem sám neověřil.
- ⛓️ On-chain: ↑ 35 · → 32 · ↓ 33 (střední). TVL Cardana je $0,04 mld., za 30 dní −20,7 %. Stablecoiny jsou za 30 dní −1,89 % (DefiLlama v datovém listu). Spotové ADA ETF v USA není: Grayscale svou žádost stáhl 7. 8. 2026 a jiná aktivní žádost podle článku není ([CryptoSlate, 11. 8.](https://cryptoslate.com/cardano-finally-cleared-the-sec-shortcut-for-a-spot-etf-but-its-last-remaining-sponsor-quit-two-days-too-early/)).
- 📜 Historie (základ): 7d ↑ 29,1 · → 37,2 · ↓ 33,7; 30d ↑ 28,5 · → 32,6 · ↓ 39,0 (n ≈ 3 270 dní při stejné volatilitě).

Celek se počítá jako 0,5 × historie + 0,5 × vážený průměr AI vrstev (váhy podle jistoty 2/1/1/2/1/2). Žádná vrstva zatím nemá verdikt ❌, takže se nic nevyřazuje. Strop 0,65 se neuplatnil.

## Scénáře 30 dní
1. Býčí průraz (32 %): $0.1314 – $0.175. Spouštěč: denní close nad EMA20 1D $0.1309 a likviditou $0.1312, pak high minulého týdne $0.1333. Pomoct může short squeeze při záporném 7d fundingu. Zneplatní: denní close pod $0.120.
2. Pokračování v pásmu (32 %): $0.1103 – $0.1314. Spouštěč: sváteční nízká likvidita, cena kolem POC 7d $0.1251. Zneplatní: close nad $0.1333 nebo pod $0.1137.
3. Medvědí pokračování (27 %): $0.0923 – $0.1103. Spouštěč: ztráta 52týdenního minima $0.1137 a trh, který dopředu nacení zvýšení sazeb na FOMC 26.–27. 1. 2027. Zneplatní: týdenní close nad $0.131.
4. Šok (9 %): $0.075 – $0.0923. Spouštěč: pád pod 10. percentil 4týdenního pásma ($0.0923), například kapitulace BTC, hack nebo regulační či geopolitický šok. Zneplatní: rychlý návrat nad $0.10.

## Klíčová data a události v horizontu
- Konec roku a svátky: nízká likvidita. CME gap z minulého víkendu je uzavřený (datový list).
- 26.–27. 1. 2027: FOMC, tedy už za 30denním horizontem. Očekávání se ale může nacenit dřív ([Unusual Whales](https://unusualwhales.com/news/fed-january-hold-odds-fall-kalshi-2026-12-10)).
- Q1 2027: hard fork Dijkstra (odložen, Intersect bulletin #44, podle research/scout.json) a aktivace Leios (Pluang 17. 12.). Obojí je mimo 30denní horizont.
- Kalendář ForexFactory na příští týden se do datového listu nenačetl.

## Spolehlivost
Úspěšnost dosavadních predikcí: zatím málo dat (`layer_track_record` je prázdný, pro ADA je to první záznam).
FAKTA (se zdrojem): ceny, úrovně, funding, OI, F&G, TVL, sazby, kurzy Kalshi a stav ETF výše.
ODHAD: všechny pravděpodobnosti a scénáře. Největší nejistotou je aktuální cena: svíčky končí 16. 12., datový list je z 18. 12. ráno a čerstvou cenu ADA nemám. Pokud ADA 19. 12. rostla s BTC, je 7denní ↑ spíš podhodnocený. Opce a spolehlivý predikční trh pro ADA nejsou.

Nejde o finanční poradenství.
