# 🔮 SOL – predikce ceny (29. 12. 2026, $60,01)
Celkově 7 dní: ↑ 33,2 % · → 35,2 % · ↓ 31,6 %   (růst = nad $63,15, pokles = pod $57,03)
Celkově 30 dní: ↑ 36,9 % · → 30,2 % · ↓ 32,9 %   (růst = nad $66,69, pokles = pod $54,01)

Kam se přiklání většina: nikam výrazně.
- Funding SOL na Hyperliquid je +1,7 % p.a., průměr za 24 h +7,4 % a za 7 dní +4,3 % p.a. Pozice tedy nejsou přeplněné. Premium je −0,06 % (datový list).
- Fear & Greed je 12 (Extreme Fear), stejně jako před týdnem, a průměr za 30 dní je 10 (alternative.me, datový list).
- Trh dává asi 85 % na zvýšení sazeb Fedu v lednu 2027 ([Newsquawk](https://www.newsquawk.com/headlines/primer-fomc-minutes-due-wednesday-december-30th-at-1900gmt1400est), 24. 12. 2026).
- Polymarket „What price will Solana hit before 2027“ končí 31. 12., takže o 30 dnech nic neříká. Long/short ratio napříč burzami (CoinGlass) jsem neověřil.

> Data: **datový list je z ranního běhu GitHub Actions 29. 12. 2026** (`as_of` 13:59 UTC). Podklad počítá se svíčkami ze zálohy `predict_input`, poslední close je 28. 12. a cena $60,01 v podkladu je tento close. Podle datového listu byla cena 29. 12. ve 13:59 UTC $59,62.

## Podle vrstev (30 dní)
- 📈 **Indikátory: ↑ 36 · → 30 · ↓ 34 %** (7 d: 32/36/32, jistota nízká).
  - Denní trend je dolů: close $60,05 je pod EMA50 $67,74 i pod EMA200 $84,90, RSI je 45,6.
  - 4H je pod EMA200 $63,25.
  - Týden je pod EMA21 (sklon −10,9 % za 4 týdny), RSI 33,6 a cena je na 7,4 % 52týdenního pásma (dno $53,00). Měsíc je pod SMA10.
  - Delta za 24 h je −25,4 % objemu (prodejní tlak).
  - Proti tomu: 1H má swingy HH+HL a cena je u POC 7d $60,39 (VAL $59,01, VAH $61,48).
  - Vrstva má zatím zápornou úspěšnost (−0,108, n = 16), proto zůstávám u základu a jen lehce přidávám pokles.
  - Zdroj: `structure`, `levels`, `orderflow`, `scenarios.state`.
- 👥 **Tradeři a deriváty: ↑ 38 · → 30 · ↓ 32 %** (7 d: 34/35/31, nízká).
  - Funding je nízký (+1,7 % p.a.) a OI na Hyperliquid je $292,9 mil. (jen snímek).
  - CME gap $60,07 → $61,31 (−2,0 %) není zaplněný. Historicky se gap zaplní do 5 dní v 71,6 % případů, náhodná úroveň v 67,3 %, takže výhoda je malá (`sessions`).
  - V order booku je na $57,75 bidová zeď $751 tis. (jen jedna burza).
  - Opce na SOL v datech nejsou (`options`).
- 💬 **Sentiment a o čem se mluví: ↑ 39 · → 30 · ↓ 31 %** (7 d: 34/35/31, nízká).
  - F&G je 12 a jeho průměr za 30 dní 10. Beru to jako kontrariánský kontext.
  - 🌡️ nálada je 26 (medvědí, 29. 12., `mood_log`).
  - 📡 radar má 29. 12. medvědí titulky k BTC, např. „Bitcoin capital outflows hit ‘record’ pace as realized cap falls 6.6%“ (Cointelegraph, úspěšnost za 7 dní 40/80 = 50 %). Výhledy „Analytici“ jsou smíšené a jejich úspěšnost je 297/594 = 50 %, proto mají nízkou váhu.
  - K SOL jsou titulky spíš pozitivní: „Solana captures over 90% of stablecoin borrowing…“ (Cryptonews.net), „stablecoin transfers top $6 trillion in 2026“ (Crypto News). Obojí 29. 12., `events.news`.
  - O SOL se mluví málo: 3 zmínky za 24 h proti průměru 4,43 (`scout.json`).
- 🏦 **Makro a ekonomická politika: ↑ 35 · → 30 · ↓ 35 %** (7 d: 32/35/33, střední).
  - Fed v prosinci zvýšil sazby o 25 bp na 4,00–4,25 %. Medián dot plotu ukazuje na další dvě zvýšení v roce 2027 a trh dává asi 85 % na zvýšení v lednu ([Newsquawk](https://www.newsquawk.com/headlines/primer-fomc-minutes-due-wednesday-december-30th-at-1900gmt1400est), 24. 12.).
  - US10Y je 5,06 % (+1,1 % za 5 dní) a DXY 106,4, obojí nad MA50 (`macro`).
  - Bloomberg 29. 12.: „Treasuries Fall as Attack on Cuba Fuels Fiscal, Inflation Fears“ (datový list).
  - Proti tomu stojí VIX 15,8 a QQQ nad MA50. Režim je neutrální a korelace s QQQ 0,51.
- 🌍 **Geopolitika a události: ↑ 35 · → 30 · ↓ 35 %** (7 d: 32/35/33, střední).
  - USA 28. 12. kolem 2:00 ET zaútočily na loděnici v přístavu Havana. Podle amerických představitelů další údery nejsou plánované ([FinanceFeeds](https://financefeeds.com/us-warship-cuba-oil-stocks-bitcoin/), 28. 12.). Druhý zdroj je titulek Bloombergu výše.
  - Válka s Íránem pokračuje: „World Faces Largest-Ever Oil Supply Disruption on Middle East War, IEA Says“ (EnergyNow, 28. 12.).
  - Titulky zmiňují i eskalaci obchodní války USA–Čína (Livemint, 29. 12.).
  - 🧊 křehkost K je +0,57 (křehký, před týdnem +0,61). Špatné zprávy se dotahují (+1,07), dobré se smažou (−0,79) (`fragility`).
  - Kalendář na příští týden se nepodařilo stáhnout (`calendar_errors`).
- ⛓️ **On-chain: ↑ 37 · → 30 · ↓ 33 %** (7 d: 34/35/31, nízká).
  - TVL Solany je $4,06 mld., za 7 dní +2,8 % a za 30 dní −11,5 %.
  - Stablecoiny: $278,8 mld., za 7 dní −0,04 % a za 30 dní −0,7 % (DefiLlama, `onchain`).
  - Titulek „Bitcoin ETFs extend Christmas recovery with $449M in 3-day inflows“ (29. 12., `events.news`). Toky do ETF na SOL jsem neověřil.
- 📜 **Historie (základ):** 30 dní ↑ 37,6 · → 30,5 · ↓ 32,0 % (n = 2394). 7 dní ↑ 33,7 · → 35,3 · ↓ 31,0 % (n = 2417).

Výpočet: `final = 0,5 × historie + 0,5 × vážený průměr vrstev` (váhy podle jistoty: střední 2, nízká 1).
- Žádná vrstva není vyřazená, protože žádná nemá ❌ (všechny jsou 🧪, n = 16/30).
- Žádný výsledek nepřekračuje 0,65.

## Scénáře 30 dní
1. **Býčí průraz (36,9 %): $66,69 – $83,72** (horní hranice je 90. percentil 4týdenního pásma).
   - Spouštěč: close nad $61,31 (CME gap) a VAH $61,48, pak nad $62,65 a $66,69. K tomu měkčí NFP 8. 1. nebo CPI 13. 1.
   - Zneplatní ho: close pod $57,03.
2. **Pokračování v pásmu (30,2 %): $54,01 – $66,69.**
   - Spouštěč: tenká sváteční likvidita a obchodování mezi dnem $53,00 a odporem $62,65–66,7.
   - Zneplatní ho: close nad $66,69 nebo pod $54,01.
3. **Medvědí pokračování (26,9 %): $47,00 – $54,01** (dolní hranice je 10. percentil).
   - Spouštěč: ztráta 52týdenního dna $53,00, jestřábí zápis z FOMC 30. 12., silná data a zvýšení sazeb 27. 1.
   - Zneplatní ho: close nad $62,65.
4. **Šok (6 %): $38 – $47.**
   - Spouštěč: eskalace USA–Kuba nebo Írán (Hormuz), hack v ekosystému Solany nebo pád BTC pod $40 tis.
   - Zneplatní ho: rychlý návrat nad $53,00.

## Klíčová data a události v horizontu
- 30. 12., 20:00 SEČ: zápis z FOMC ([Newsquawk](https://www.newsquawk.com/headlines/primer-fomc-minutes-due-wednesday-december-30th-at-1900gmt1400est))
- 31. 12.: konec roku a konec trhu Polymarket „před 2027“
- 8. 1. 2027: NFP a 13. 1.: CPI. Data převzatá ze včerejšího rozboru, dnes jsem je znovu neověřoval.
- 26.–27. 1.: FOMC. Rozhodnutí přijde těsně před koncem 30denního horizontu.

## Spolehlivost
Zatím málo dat: všechny vrstvy mají n = 16 z 30.
- Kladnou úspěšnost proti základu mají geopolitika (+0,034), on-chain (+0,028), makro (+0,014) a sentiment (+0,006).
- Zápornou mají technika (−0,108) a tradeři (−0,046), proto mají nízkou jistotu a drží se u základu.

**FAKTA** jsou čísla s uvedeným zdrojem: ranní datový list 29. 12., logy desku a odkazy výše. **ODHAD** jsou všechny pravděpodobnosti a scénáře. Celek se od základu liší nejvýš o 0,9 p. b., protože fakta jsou slabá a protichůdná.

Nejde o finanční poradenství.
