# 🔮 LINK – predikce ceny (29. 12. 2026, cena 7,57 $)
Celkově 7 dní: ↑ 33,6 % · → 35,3 % · ↓ 31,1 %   (růst = nad 7,90 $, pokles = pod 7,26 $)
Celkově 30 dní: ↑ 33,7 % · → 34,7 % · ↓ 31,6 %   (růst = nad 8,27 $, pokles = pod 6,94 $)

Kam se přiklání většina: k ceně LINK neexistuje ověřitelný konsenzus. Polymarket ani Kalshi na cenu LINK jsem neověřil.
- Funding na Hyperliquidu je +11 % p.a. (7denní průměr 10,6 %, datový list 29. 12.). To znamená mírnou převahu longů, ne přeplnění.
- Titulky z datového listu se rozcházejí. Blockchain News 29. 12. píše „Binance traders lean long“, TokenPost 28. 12. „Bullish Binance Futures Accounts Decline“.
- CME FedWatch dává 83,8 % na zvýšení sazeb 27. 1. 2027 ([coinpaper.com, 21. 12. 2026](https://coinpaper.com/40925/markets-price-in-an-83-chance-of-a-january-fed-rate-hike-what-s-driving-it)). Tento údaj je převzatý z predikce z 28. 12. a dnes jsem ho znovu neověřoval.

> Datový list pochází z ranního běhu GitHub Actions 29. 12. 2026 (as_of 13:59 UTC). Podklad `predictions.py prepare` je ze zálohovaných svíček (predict_input), poslední denní close je z 28. 12. Cena 7,5738 $ a prahy pocházejí z podkladu.

## Podle vrstev (30 dní)
- 📈 **Indikátory:** ↑ 31 % · → 34 % · ↓ 35 %
  - Trend klesá na 1H, 4H i 1D. Cena je 23,4 % pod denní EMA200, týden je pod EMA21 (sklon za 4 týdny −9,0 %, RSI 39,3) a měsíc je pod SMA10.
  - Cena je na 9,5 % 52týdenního rozpětí a 85,7 % pod maximem z roku 2021.
  - Pozice ve 4H rozpětí je 26 %. Delta za 7 dní je −7,6 % objemu (odhad ze svíček).
  - Úroveň 8,0 $ odmítla cenu pětkrát (FinanceFeeds 28. 12., titulek v datovém listu).
  - Vrstva má zatím zápornou dovednost (−0,108, n = 16), proto se od základu odchyluji jen málo.
- 👥 **Tradeři a deriváty:** ↑ 34 % · → 35 % · ↓ 31 %
  - Funding je +11 % p.a. Open interest je 25,5 mil. $ (jen snímek z Hyperliquidu) a premium −0,03 %.
  - Opce na LINK nejsou (Deribit má jen BTC a ETH).
  - Order book je jen z jedné burzy: v pásmu 0,5 % převažují bidy (imbalance +0,54), bid zdi stojí u 7,47 $ a ask zdi u 7,59 $.
  - Celkově bez jasné asymetrie.
- 💬 **Sentiment a o čem se mluví:** ↑ 36 % · → 34 % · ↓ 30 %
  - Fear & Greed je 12 (Extreme Fear, 30denní průměr 10). Beru to jako kontrariánský kontext.
  - 🌡️ Nálada je 26 (medvědí, 29. 12.).
  - 📡 Radar vyprávění je 29. 12. smíšený. Analytici z Google News mají úspěšnost 30d 168/338 = 50 %, takže jim nedávám vyšší váhu.
  - Zmínky o LINK v médiích jsou 2× nad obvyklým průměrem, ale jde o 1 zmínku z 1 zdroje, LINK není „hot“ (scout.json).
- 🏦 **Makro a ekonomická politika:** ↑ 32 % · → 34 % · ↓ 34 %
  - Fed zvýšil sazby 9. 12. na 4,00–4,25 % ([regardsofwallstreet.com](https://www.regardsofwallstreet.com/news/fomc-minutes-december-30-2026-what-time-january-hike)) a trh čeká další zvýšení 27. 1. (83,8 %, coinpaper).
  - US10Y je 5,06 % (+1,1 % za 5 dní) a DXY 106,4, obojí nad MA50. Podle Bloombergu 29. 12. klesají Treasuries kvůli obavám z fiskálního a inflačního dopadu útoku na Kubu (titulek v datovém listu).
  - Proti tomu stojí VIX 15,8 a QQQ nad MA50. Korelace LINK–QQQ je 0,56.
- 🌍 **Geopolitika a události:** ↑ 32 % · → 34 % · ↓ 34 %
  - Útok USA na Kubu: Bloomberg 29. 12. („Attack on Cuba“) a AFR 29. 12. („Trump’s Havana attack“), oba titulky z datového listu. Předcházelo plánování úderů ([Foreign Policy, 23. 12.](https://foreignpolicy.com/2026/12/23/trump-cuba-drones-military-action-guantanamo-bay-congress/)).
  - Válka s Íránem dál narušuje dodávky ropy (IEA podle EnergyNow 28.–29. 12.).
  - 🧊 Křehkost je K +0,57 (křehký, před týdnem +0,61): špatné zprávy se dotahují (+1,07), dobré mizí (−0,79).
  - CME gap −1,95 % (7,91 $) je nevyplněný, historicky se vyplní v 77 % případů do 5 dnů (n = 94, náhodná úroveň 67 %). Je to jen slabý fakt.
- ⛓️ **On-chain:** ↑ 33 % · → 35 % · ↓ 32 %
  - Stablecoiny mají 278,8 mld. $, za 7 dní −0,04 % a za 30 dní −0,7 % (DefiLlama).
  - Proti sobě stojí dva titulky z datového listu: přítok 449 mil. $ do BTC ETF za 3 dny (Cointelegraph 29. 12.) a „rekordní“ odliv kapitálu z BTC, realized cap −6,6 % (Cointelegraph 29. 12.).
  - Chainlink Reserve přidal v prosinci 580 463 LINK (TokenPost 28. 12., titulek).
  - GLNK má aktiva přibližně 115–152 mil. $ a čekaný nákupní tlak nepřišel ([CoinStats, 5. 12.](https://coinstats.app/news/44aefc4a83761a61f1644a33f714bc1ee58c61c9cc4df0d891c5050b2c244de5_Chainlink-ETF-turns-one-LINK-trades-43-percent-below-GLNKs-launch-day/)). Údaj je starší, proto má nízkou váhu.
- 📜 **Historie (základ):** 7 dní ↑ 34,1 % · → 35,1 % · ↓ 30,8 % (n = 3300); 30 dní ↑ 34,3 % · → 35,1 % · ↓ 30,6 % (n = 3277).

Vrstvy za 7 dní: technika 32/35/33, tradeři 34/35/31, sentiment 35/35/30, makro 33/36/31, geopolitika 32/35/33, on-chain 33/36/31.

Žádnou vrstvu jsem nevyřadil, protože žádná nemá verdikt ❌. Všechny mají nízkou jistotu, takže mají stejnou váhu. Výpočet: final = 0,5 × historie + 0,5 × průměr vrstev.

## Scénáře 30 dní
1. **Býčí průraz (31 %): 8,27–10,24 $**
   - Spouštěč: denní close nad 8,0 $ a nad high minulého týdne 8,10 $, pak nad 8,27 $. Pomohl by měkčí zápis z FOMC 30. 12. nebo slabší NFP či CPI v lednu.
   - Zneplatní: denní close pod 7,66 $ (VAL).
2. **Pokračování v pásmu (37 %): 6,94–8,27 $**
   - Spouštěč: cena se drží mezi podporou 7,43–7,49 $ a odporem 7,89–8,01 $ (POC/VAH).
   - Zneplatní: denní close mimo pásmo.
3. **Medvědí pokračování (23 %): 6,07–6,94 $**
   - Spouštěč: ztráta 7,43 $ a 7,0 $, k tomu jestřábí zápis z FOMC nebo silná NFP či CPI potvrdí zvýšení sazeb 27. 1.
   - Zneplatní: denní close nad 8,10 $.
4. **Šok (9 %): 5,18–6,07 $**
   - Spouštěč: prolomení 52týdenního dna 6,71 $ při eskalaci kolem Kuby nebo Íránu, případně hack či událost na burze.
   - Zneplatní: návrat nad 6,71 $ do 3 dnů.

Pásma vycházejí z percentilů 10–90 % v sekci `scenarios` (4 týdny 6,07–10,24 $, 13 týdnů 10. percentil 5,18 $) a z prahů podkladu.

## Klíčová data a události v horizontu
- **30. 12. 2026, 20:00 SEČ: zápis z FOMC** (zasedání 8.–9. 12.) ([regardsofwallstreet.com](https://www.regardsofwallstreet.com/news/fomc-minutes-december-30-2026-what-time-january-hike)).
- **8. 1. 2027: NFP** a **13. 1. 2027: CPI**, obojí za prosinec. Data jsou převzatá z predikce z 28. 12. (zdroj BLS), dnes jsem je znovu neověřoval.
- **27. 1. 2027: rozhodnutí FOMC.** Trh dává 83,8 % na zvýšení (coinpaper 21. 12.).
- Kalendář ForexFactory v datovém listu chybí (HTTPError), stejně jako feed CoinDesk.

## Spolehlivost
- Úspěšnost dosavadních predikcí: zatím málo dat. Všechny vrstvy mají n = 16 z 30 potřebných.
  - Skill proti základu: technika −0,108, tradeři −0,046, sentiment +0,006, makro +0,014, geopolitika +0,034, on-chain +0,028.
  - Celek proto zůstává těsně u historického základu.
- **FAKTA** (se zdrojem): čísla z datového listu a podkladu, titulky s uvedeným zdrojem a odkazy výše.
- **ODHAD**: pravděpodobnosti vrstev a scénářů.

Nejde o finanční poradenství.
