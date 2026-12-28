# 🔮 SOL – predikce ceny (28. 12. 2026, $59,93)
Celkově 7 dní: ↑ 33,3 % · → 35,2 % · ↓ 31,5 %   (růst = nad $63,07, pokles = pod $56,95)
Celkově 30 dní: ↑ 36,7 % · → 30,3 % · ↓ 33,0 %   (růst = nad $66,61, pokles = pod $53,92)
Kam se přiklání většina: nikam výrazně.
- Polymarket „What price will Solana hit before 2027“: dotek $70 má 14 %, $50 12,2 % (sync 24. 12. 2026, [CryptoSlate](https://cryptoslate.com/predictions/market/what-price-will-solana-hit-before-2027/)). Trh končí 31. 12., takže o 30 dnech skoro nic neříká.
- Kalshi (minimum SOL v prosinci): pod $50 46 %, pod $45 22 %, pod $40 8 %. Jde ale o stav z 13. 12. ([Kalshi](https://kalshi.com/markets/kxsolminmon/sol-min-monthly/kxsolminmon-sol-26dec31)), proto je to zastaralé a do vrstvy to nevstupuje.
- Funding na Hyperliquid je +11 % p.a., 7denní průměr +5,3 % p.a., takže pozice nejsou přeplněné (datový list).
- Fear & Greed je 16 (Extreme Fear, alternative.me, 27. 12.).

> Data: **datový list je z ranního běhu GitHub Actions (záloha)**, `as_of` 27. 12. 2026 12:07 UTC. Poslední close svíček je 26. 12. a cena $59,93 v podkladu je tento close. Živá data v sandboxu nejdou. Podle datového listu byla cena 27. 12. $60,59 a `scout.json` ukazuje 28. 12. v 07:00 UTC $58,92.

## Podle vrstev (30 dní)
- 📈 **Indikátory: ↑ 36 · → 31 · ↓ 33 %** (7 d: 33/36/31, jistota nízká). Denní trend je dolů: cena je pod EMA50 $68,39 i EMA200 $85,42 a RSI je 45,2. Na 4H jsou swingy LH+LL a cena je pod EMA200 $63,71. Týden je pod EMA21 (sklon −10,5 % za 4 týdny), RSI 33,4 a cena je na 7,3 % 52týdenního pásma (dno $53,00). Proti tomu stojí 1H trend nahoru, cena u POC 7d $60,43 a vyrovnaná delta (24 h +0,6 %, 7 d −0,8 % objemu). Signály se ruší, proto zůstávám skoro u základu. Vrstva má zatím zápornou úspěšnost (−0,143, n = 8). Zdroj: `structure`, `levels`, `orderflow`, `scenarios.state`.
- 👥 **Tradeři a deriváty: ↑ 37 · → 31 · ↓ 32 %** (7 d: 34/35/31, nízká). Funding je +11 % p.a. a premium −0,03 %. OI na Hyperliquid je $294,5 mil., ale jen jako snímek bez historie. Order book je vyrovnaný (imbalance −0,01 až −0,03). Opce na SOL v datech nejsou a predikční trhy jsou zastaralé nebo končí 31. 12. Jasná asymetrie tu není, takže zůstávám u základu.
- 💬 **Sentiment a o čem se mluví: ↑ 38 · → 30 · ↓ 32 %** (7 d: 33/35/32, nízká).
  - F&G je 16 a jeho průměr za 30 dní 9,9. Beru to jako kontrariánský kontext pro 30 dní.
  - 🌡️ nálada je 25 (medvědí, 27. 12., `mood_log`).
  - 📡 radar má 27.–28. 12. převahu medvědích titulků: „nejdelší medvědí trh BTC, 425 dní“, „realizované ztráty rekordních $292 mld.“, výhled „BTC až na $10 000“. Největší zdroj „Analytici“ má ale úspěšnost za 7 dní jen 294/589 = 50 %, proto jeho váha je nízká.
  - Ze zdrojů nad 55 % píše @wublockchainenglish (41/69 = 59 %): USDC na Solaně za rok kleslo o téměř 40 % a podíl spadl pod 50 % (27. 12.).
  - O SOL se mluví málo: 1 zmínka za 24 h proti průměru 4,0 (`scout.json`).
- 🏦 **Makro a ekonomická politika: ↑ 35 · → 30 · ↓ 35 %** (7 d: 33/35/32, střední).
  - US10Y je 5,03 % a DXY 106,06, obojí nad MA50.
  - FedWatch dával 83,8 % na zvýšení sazeb 27. 1. 2027 ([Coinpaper](https://coinpaper.com/40925/markets-price-in-an-83-chance-of-a-january-fed-rate-hike-what-s-driving-it), 21. 12.). Po PCE zůstaly šance „heavy“ ([Kalkine](https://kalkine.com/news/general-news/why-traders-are-bracing-for-another-fed-hike-in-january), 24. 12.).
  - Proti tomu QQQ +2 % za 5 dní nad MA50 a VIX 14,8 (−27 % za 5 dní). Režim je neutrální a korelace s QQQ 0,52 (`macro`).
- 🌍 **Geopolitika a události: ↑ 35 · → 30 · ↓ 35 %** (7 d: 32/35/33, střední).
  - 🧊 křehkost K je +0,58 (křehký, před týdnem +0,39): špatné zprávy se dotahují (+0,95), dobré se smažou (−0,80) (`fragility`).
  - Válka USA–Írán pokračuje. Titulky ≤ 72 h: „Sensex, Nifty fall nearly 2 percent amid US–Iran war“ (DD News, 26. 12.) a „2 killed, 24 injured in Saudi as intercepted missile debris hits homes“ (Business Standard, 26. 12.) – obojí z datového listu.
  - 23. 12. najely tankery v Hormuzu na miny, ropa ale klesla o více než 3 % poté, co Trump vyloučil okamžitý útok ([Al Jazeera](https://www.aljazeera.com/amp/news/liveblog/2026/12/23/iran-war-live-irgc-says-four-iranians-killed-in-iraq-attack-vows-response), 23. 12.).
  - Kalendář na příští týden se nepodařilo stáhnout (`calendar_errors`).
- ⛓️ **On-chain: ↑ 35 · → 30 · ↓ 35 %** (7 d: 33/35/32, nízká).
  - Stablecoiny: $279,1 mld., za 7 dní +0,02 %, za 30 dní −0,71 %.
  - TVL Solany: $4,07 mld., za 7 dní +0,2 %, za 30 dní −12,9 % (DefiLlama, `onchain`).
  - Počet akcií BSOL klesl od 30. 9. do 21. 12. o 14,2 %, tedy odliv z ETF ([SimianX](https://www.simianx.ai/stories/solana-price-prediction-can-sol-reclaim-60-after-etf-outflows), 22. 12.).
  - Proti tomu Circle vydal na Solaně 250 mil. USDC (Crypto Briefing, 26. 12., datový list).
- 📜 **Historie (základ):** 30 dní ↑ 37,6 · → 30,5 · ↓ 31,9 % (n = 2392). 7 dní ↑ 33,7 · → 35,2 · ↓ 31,0 % (n = 2415).

Výpočet: `final = 0,5 × historie + 0,5 × vážený průměr vrstev` (váhy podle jistoty: střední 2, nízká 1). Žádná vrstva není vyřazená, protože žádná nemá verdikt ❌ (všechny jsou 🧪, n = 8/30). Žádný výsledek nepřekračuje 0,65.

## Scénáře 30 dní
1. **Býčí průraz (37 %): $66,61 – $85,51** (horní hranice je 90. percentil 4týdenního pásma).
   - Spouštěč: denní close nad $61,56–61,73 (high minulého týdne / VAH), pak nad $66,61. BTC drží nad $51 tis. a NFP 8. 1. / CPI 13. 1. vyjdou měkčí.
   - Zneplatní ho: close pod $56,95.
2. **Pokračování v pásmu (30 %): $53,92 – $66,61.**
   - Spouštěč: tenká sváteční likvidita a obchodování mezi dnem $53,00 a odporem $61,5–65.
   - Zneplatní ho: close nad $66,61 nebo pod $53,92.
3. **Medvědí pokračování (27 %): $46,17 – $53,92** (dolní hranice je 10. percentil).
   - Spouštěč: ztráta 52týdenního dna $53,00, jestřábí zápis z FOMC 30. 12., silný NFP nebo CPI, sázky na zvýšení sazeb 27. 1. a další odliv z ETF.
   - Zneplatní ho: close nad $61,56.
4. **Šok (6 %): $38,28 – $46,17.**
   - Spouštěč: eskalace USA–Írán (Hormuz), hack v ekosystému nebo pád BTC pod $40 tis.
   - Zneplatní ho: rychlý návrat nad $53,00.

## Klíčová data a události v horizontu
Zdroj: [Kalkine](https://kalkine.com/news/general-news/why-traders-are-bracing-for-another-fed-hike-in-january), 24. 12.
- 30. 12., 20:00 SEČ: zápis z FOMC 8.–9. 12.
- 31. 12.: konec trhů Polymarket a Kalshi „před 2027“ a konec roku (rebalancing)
- 8. 1. 2027: NFP za prosinec
- 13. 1.: CPI za prosinec
- 26.–27. 1.: FOMC, rozhodnutí 27. 1. To je přesně na konci 30denního horizontu.
- 31. 3. 2027: post-kvantová ochrana mainnetu Solany ([Decrypt](https://decrypt.co/385516/year-in-solana-2026-faster-than-ever-brutal-market), 24. 12.). Je to mimo horizont.

## Spolehlivost
Zatím málo dat: všechny vrstvy mají n = 8 z 30.
- Kladnou úspěšnost proti základu mají geopolitika (+0,085), on-chain (+0,084), makro (+0,070) a sentiment (+0,065).
- Zápornou mají technika (−0,143) a tradeři (−0,048). Proto mají nízkou jistotu a drží se u základu.

**FAKTA** jsou čísla s uvedeným zdrojem: datový list ze zálohy z 27. 12., logy desku a odkazy výše. **ODHAD** jsou všechny pravděpodobnosti a scénáře. Celek se od historického základu liší nejvýš o 1,1 p. b., protože fakta jsou slabá a protichůdná.

Nejde o finanční poradenství.
