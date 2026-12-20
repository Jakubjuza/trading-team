# 🔮 ADA – predikce ceny (20. 12. 2026, referenční cena $0.1310)

Celkově 7 dní: ↑ 29,7 % · → 36,9 % · ↓ 33,4 %   (růst = nad $0.1369, pokles = pod $0.1253; práh ±4,54 %)
Celkově 30 dní: ↑ 28,1 % · → 32,4 % · ↓ 39,5 %   (růst = nad $0.1436, pokles = pod $0.1195; práh ±9,63 %)

Kam se přiklání většina:
- **Deriváty:** shorty jsou přeplněné. Funding ADA na Hyperliquid je −15,1 % p.a., 7denní průměr −8,6 % p.a. a OI $18,6 mil. (datový list).
- **Fed:** Kalshi dává zvýšení o 25 bp na FOMC 27. 1. 2027 85 % a podržení sazeb 17 % ([Kalshi](https://kalshi.com/markets/kxfeddecision/fed-decision-in-jan-2027/kxfeddecision-27jan), zobrazeno 20. 12. 2026). 10. 12. bylo podržení na 26 % ([Unusual Whales](https://unusualwhales.com/news/fed-january-hold-odds-fall-kalshi-2026-12-10)).
- **Cena ADA:** predikční trh ani cílovou cenu banky přímo na ADA jsem neověřil.

> **Původ dat:**
> - Referenční cena $0.130982 je denní close z 18. 12. (záloha svíček, živá burzovní data v sandboxu nejdou).
> - Datový list je z **19. 12. ráno** (GitHub Actions 11:01 UTC). Tehdy byl 1H close $0.1353 po odrazu.
> - research/scout.json (CoinGecko, 20. 12. 05:21 UTC) ukazuje ADA za $0.1310, −2,8 % za 24 h a +6,1 % za 7 dní. Cena je tedy zpět u reference a ranní růst 19. 12. se smazal.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 29 · → 33 · ↓ 38 (nízká). Na 1D je trend dolů: cena je −35 % pod EMA200, pod EMA50 $0.1511 a u EMA20 $0.1309, RSI 45. Týden je pod EMA21 (sklon −11,5 %/4 t), RSI 33,5. Měsíc je pod SMA10. Proti tomu 4H HH+HL s RSI 70,5, tedy překoupené. Datový list sám uvádí, že směr podle režimu týden/měsíc se v testu nepotvrdil, proto jen malá odchylka od základu.
- 👥 Tradeři a deriváty: ↑ 31 · → 32 · ↓ 37 (nízká). Záporný funding (−15,1 % p.a.) dává prostor pro short squeeze. Order book na jedné burze převažuje na straně bidů (imbalance 0,31 do 1 %). OI je malé a bez historie. Opce pro ADA nejsou (Deribit jen BTC/ETH).
- 💬 Sentiment a o čem se mluví: ↑ 30 · → 32 · ↓ 38 (nízká).
  - Fear & Greed 12 (Extreme Fear, průměr 30 dní 9,4) a 🌡️ nálada 17 (silně medvědí, 19. 12.).
  - Zmínky ADA v médiích jsou 3,5× nad obvyklým průměrem, ale jde jen o n = 2 za 24 h (scout.json).
  - Titulky 17. 12.: Investing.com píše o růstu +10 %, Kriptofoni o odporu komunity proti žádosti Cardano Foundation o 25 mil. ADA.
  - Extrémní strach beru jako kontrariánský kontext, ne jako signál.
- 🏦 Makro a ekonomická politika: ↑ 27 · → 32 · ↓ 41 (střední).
  - Proti: trh čeká zvýšení sazeb v lednu s pravděpodobností 85 % (Kalshi). DXY je 106,3 nad MA50 a US10Y 4,98 % (datový list).
  - Pro: QQQ +5,8 % za 5 dní a VIX 17,4 (−25 % za 5 dní). Korelace ADA s QQQ je za 30 dní 0,70.
- 🌍 Geopolitika a události: ↑ 27 · → 32 · ↓ 41 (nízká).
  - 🧊 Křehkost K +0,39 (křehký): špatné zprávy se dotahují (+0,58), dobré se smažou (−0,69).
  - 25. 12. je čtvrtletní expirace opcí BTC/ETH a čekají nás svátky s nízkou likviditou.
  - Kalendář na příští týden a geopolitické titulky se nenačetly (HTTPError). Konkrétní událost potvrzenou dvěma zdroji nemám.
- ⛓️ On-chain: ↑ 26 · → 32 · ↓ 42 (střední). TVL Cardana je $0,04 mld., za 30 dní −16,6 %. Stablecoiny jsou za 7 dní −$2,1 mld. a za 30 dní −1,98 % (DefiLlama v datovém listu). Cointelegraph 17. 12. píše o miliardových odlivech z krypto ETF v USA (titulek v datovém listu).
- 📜 Historie (základ): 7d ↑ 29,1 · → 37,2 · ↓ 33,7; 30d ↑ 28,4 · → 32,5 · ↓ 39,0 (n ≈ 3 270 dní při stejné volatilitě).

7 dní je prakticky na základu: krátkodobý squeeze a růst akcií vyvažuje sváteční likvidita a křehkost trhu.

Jak se počítá celek: 0,5 × historie + 0,5 × vážený průměr AI vrstev (váhy podle jistoty: makro a on-chain 2, ostatní 1). Žádná vrstva zatím nemá verdikt ❌, takže se nic nevyřazuje. Strop 0,65 se neuplatnil.

## Scénáře 30 dní
1. **Býčí průraz (28 %): $0.1436 – $0.191**
   - Spouštěč: denní close nad $0.1353 (high 19. 12.) a pak nad $0.1436, k tomu short squeeze a pokračující růst akcií.
   - Zneplatní: denní close pod $0.1250.
2. **Pokračování v pásmu (32 %): $0.1195 – $0.1436**
   - Spouštěč: sváteční nízká likvidita a expirace 25. 12., cena osciluje kolem POC 7d $0.1300.
   - Zneplatní: denní close mimo pásmo.
3. **Medvědí pokračování (30 %): $0.0993 – $0.1195**
   - Spouštěč: ztráta likvidity pod $0.1250 a $0.1237, pak test 52týdenního minima $0.1137. Pomohla by data PCE 23. 12. nebo NFP 8. 1., která potvrdí lednové zvýšení sazeb.
   - Zneplatní: týdenní close nad $0.1436.
4. **Šok (10 %): $0.080 – $0.0993**
   - Spouštěč: pád pod 10. percentil 4týdenního pásma ($0.0993), například kapitulace BTC, hack nebo regulační šok.
   - Zneplatní: rychlý návrat nad $0.1137.

## Klíčová data a události v horizontu
- 23. 12.: zpráva o inflaci PCE ([Kalshi](https://kalshi.com/markets/kxfeddecision/fed-decision-in-jan-2027/kxfeddecision-27jan)).
- 25. 12. 08:00 UTC: čtvrtletní expirace opcí BTC/ETH na Deribitu (datový list).
- 8. 1. 2027: prosincová zpráva o trhu práce (NFP) ([Kalshi](https://kalshi.com/markets/kxfeddecision/fed-decision-in-jan-2027/kxfeddecision-27jan)).
- 27. 1. 2027: FOMC, už mimo 30denní horizont, ale očekávání se nacení dřív.
- Konec roku a svátky: nízká likvidita. Víkendový CME gap je uzavřený (datový list).

## Spolehlivost
Úspěšnost dosavadních predikcí: zatím málo dat (`layer_track_record` je prázdný).

FAKTA (se zdrojem): ceny, úrovně, funding, OI, F&G, nálada, TVL, stablecoiny, kurzy Kalshi a titulky výše.

ODHAD: všechny pravděpodobnosti a scénáře.

Kde je největší nejistota:
- Data jsou den až dva stará: svíčky končí 18. 12. a datový list je z 19. 12. ráno.
- Pro ADA nejsou opce ani ověřený predikční trh na cenu.
- Kalendář makro dat a geopolitické titulky se do datového listu nenačetly.

Nejde o finanční poradenství.
