# 🔮 BTC – predikce ceny (30. 12. 2026, $48 033)

Celkově 7 dní: ↑ 33 % · → 40 % · ↓ 28 %   (růst = nad $50 689, pokles = pod $45 517; práh ±5,53 %)
Celkově 30 dní: ↑ 37 % · → 34 % · ↓ 29 %   (růst = nad $53 693, pokles = pod $42 969; práh ±11,78 %)
Kam se přiklání většina: trh sazeb čeká jestřábí Fed. CME FedWatch dává 85 % na zvýšení o 25 b. b. v lednu 2027 (o měsíc dřív 63,2 %; [briefs.co, 23. 12. 2026](https://www.briefs.co/news/bitcoin-near-47k-as-us-inflation-stokes-rate-hike-odds/)). Opční trh se jistí proti poklesu (25d skew +6,6, put/call OI 0,79 – Deribit). Dav je v extrémním strachu (Fear & Greed 10, 30denní průměr 9,7 – alternative.me).

Cena $48 033 je denní close 29. 12. z podkladu prepare. **Datový list je z ranního běhu GitHub Actions 30. 12. 13:11 UTC**, protože živý datový list v sandboxu nešel spustit. V tu chvíli byl BTC na 1H na $48 678, tedy asi o 1,3 % výš než referenční cena.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 36 · → 34 · ↓ 30 (7d: 32/40/28, nízká). 1D trend je dolů: cena je 28,7 % pod EMA200 a pod EMA50 ($54 732). Týden je pod EMA21 (sklon −11 % za 4 týdny) a týdenní RSI je 31,3. Měsíc je pod SMA10 (`scenarios.state`). Proti tomu stojí 68 % 20denního rozpětí, 1H trend nahoru nad EMA200 a delta 24 h +5,7 % objemu (odhad ze svíček). Vrstva má zatím zápornou úspěšnost (−0,079), proto má nízkou jistotu.
- 👥 Tradeři a deriváty: ↑ 36 · → 36 · ↓ 28 (7d: 32/41/27, nízká).
  - Funding na Hyperliquid je +11 % p.a. (7d Ø 10,2 %), tedy bez přeplněných longů i shortů. OI je $2,61 mld.
  - Puty jsou dražší (skew +6,6). ATM IV 30d je 56,5 % a DVOL 59,7 (−5,7 za týden), obojí pod realizovanou volatilitou 88 % (🌡️ nálada). Opce tedy čekají klidnější trh.
  - Implied move na 7 dní je 7,83 %. Max pain expirace 31. 12. je $48 500.
  - Long/short ratio, Polymarket/Kalshi na cenu BTC v horizontu ani cílové ceny analytiků jsem neověřil.
- 💬 Sentiment a o čem se mluví: ↑ 39 · → 33 · ↓ 28 (7d: 34/39/27, nízká).
  - Fear & Greed je 10 a extrémní strach trvá už měsíc. Je to kontrariánský kontext, ne signál.
  - 🌡️ nálada je 25 „medvědí“ (30. 12.).
  - 📡 radar je za 72 h vyrovnaný (25 bull / 24 bear titulků). Zmínky BTC v médiích jsou 0,9× obvyklého průměru (scout.json).
- 🏦 Makro a ekonomická politika: ↑ 35 · → 34 · ↓ 31 (7d: 31/40/29, střední).
  - Fed zvýšil v prosinci na 4,00–4,25 % a trh čeká další zvýšení 27. 1. 2027 (viz výše).
  - US10Y je 5,06 % (+1,1 % za 5 dní) a DXY 106,94, obojí nad MA50. Titulek Bloomberg 29. 12. zní „Treasuries Fall as Attack on Cuba Fuels Fiscal, Inflation Fears“.
  - Akcie drží: VIX 15,5 a QQQ nad MA50. Korelace BTC–QQQ je 0,34.
- 🌍 Geopolitika a události: ↑ 36 · → 33 · ↓ 31 (7d: 31/40/29, nízká).
  - Napětí USA–Kuba (titulky Bloomberg a StreetInsider 29. 12.) a válka s Íránem dál tlačí ceny energií (EnergyNow, OilPrice 29. 12.).
  - Možné zvýšení cel na kanadská auta (CBS News 29. 12.).
  - 🧊 křehkost je K +0,57 „křehký“ (před týdnem +0,61): špatné zprávy se dotahují (+1,07), dobré mažou (−0,80).
  - Kalendář ForexFactory nebyl dostupný (HTTPError).
- ⛓️ On-chain: ↑ 36 · → 34 · ↓ 30 (7d: 32/40/28, nízká).
  - Stablecoiny jsou na $278,7 mld.: 7 dní +0,06 %, 30 dní −0,61 %, takže bez přítoku kapitálu.
  - Spotová BTC ETF měla 29. 12. čistý odtok −$12,62 mln (SoSoValue přes @wublockchainenglish, narrative_log). Za rok 2026 je to zhruba −$7 mld., první roční čistý odtok od spuštění (Decrypt přes @wublockchainenglish, 30. 12.).
  - Strategy přikoupila 2 500 BTC (Cointelegraph 29. 12.).
  - Data sítě BTC chybí (timeout blockchain.info).
- 📜 Historie (základ): 7d ↑ 33,6 · → 39,3 · ↓ 27,2 (n = 3 612); 30d ↑ 38,3 · → 33,9 · ↓ 27,9 (n = 3 589).

Vyřazené vrstvy: žádné. Žádná nemá verdikt ❌, všechny jsou „🧪 málo dat 24/30“.
Výpočet: final = 0,5 × historie + 0,5 × vážený průměr AI vrstev (makro střední = 2, ostatní nízká = 1). Strop 0,65 nebyl překročen.

## Scénáře 30 dní
1. Býčí průraz (37 %): $53 693 – $67 400.
   - Spouštěč: denní uzavření nad $50 159–50 671 (likvidita a high minulého týdne), návrat přítoků do ETF, zápis FOMC bez dalšího jestřábího posunu.
   - Zneplatní: denní uzavření pod $46 153.
2. Pokračování v pásmu (34 %): $42 969 – $53 693.
   - Spouštěč: dál žádné denní uzavření nad $50 000, funding ~10 % p.a., stablecoiny beze změny, IV pod realizovanou volatilitou.
   - Zneplatní: uzavření mimo pásmo.
3. Medvědí pokračování (21 %): $37 450 – $42 969.
   - Spouštěč: ztráta $45 407–44 487 (likvidita, low minulého týdne), další odtoky z ETF, US10Y nad 5,06 % a silnější dolar před FOMC 27. 1.
   - Zneplatní: návrat nad $50 000 na denním uzavření.
4. Šok (8 %): $32 000 – $37 450.
   - Spouštěč: eskalace USA–Kuba/Írán, hack velké burzy nebo prodej velkých zásob na burzu, kapitulace pod 52t low $40 864.
   - Zneplatní: týdenní uzavření nad $40 864.

Pásmo 10.–90. percentilu na 4 týdny podle sekce `scenarios` je $37 455 – $67 415.

## Klíčová data a události v horizontu
- 31. 12. 08:00 UTC: expirace opcí Deribit (max pain $48 500). Tento týden vychází zápis z FOMC (titulky BigGo/StoneX 29. 12.).
- 18. 1. 2027: náběh pravidel GENIUS Act pro stablecoiny (Crypto News 29. 12.).
- 27. 1. 2027: FOMC, FedWatch dává 85 % na zvýšení o 25 b. b.
- Odvolání CFTC proti soudnímu zastavení akciových perpetuals (PYMNTS, The Block 29. 12.) je regulatorní šum pro burzy.

## Spolehlivost
Úspěšnost vrstev (layer_track_record, n = 24, všechny „🧪 málo dat“):
- Horší než základ: technika −0,079, tradeři −0,047.
- Zhruba na úrovni základu: sentiment −0,002, makro −0,001.
- Mírně lepší než základ: geopolitika +0,017, on-chain +0,014.

Proto se odchylky od základu drží do ±4 p. b.

FAKTA jsou čísla z datového listu (ranní běh 30. 12. 13:11 UTC), z logů desku a z odkazovaných zdrojů. ODHADEM jsou všechny pravděpodobnosti a rozdělení scénářů. Sandbox neměl přístup na zpravodajské weby kromě vyhledávání. Long/short ratio, kurzy Polymarket/Kalshi a cílové ceny bank proto nejsou ověřené.
Nejde o finanční poradenství.
