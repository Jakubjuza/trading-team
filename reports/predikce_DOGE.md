# 🔮 DOGE – predikce ceny (30. 12. 2026, cena $0,046232)
Celkově 7 dní: ↑ 25,1 % · → 41,4 % · ↓ 33,5 %   (růst = nad $0,048859, pokles = pod $0,043746; práh ±5,68 %)
Celkově 30 dní: ↑ 28,2 % · → 33,6 % · ↓ 38,2 %   (růst = nad $0,051837, pokles = pod $0,041233; práh ±12,12 %)

Kam se přiklání většina: drobní tradeři drží longy, funding je ale neutrální.
- Na OKX byl poměr long/short účtů 3,04 (28. 12. 08:00 UTC; 18. 12. to bylo 2,5). OI DOGE na OKX vzrostlo od 14. 12. z 50,4 na 61,5 mil. USD, přestože cena klesala. Asi 95 % víkendových likvidací byly longy (data CoinGlass přes NewsBTC). Zdroj: [CryptoTicker, 28. 12. 2026](https://cryptoticker.io/en/dogecoin-price-ten-day-low-long-overhang/).
- Funding na Hyperliquid je +6,0 % p.a., 7denní průměr +5,2 % (datový list `derivatives`). Na OKX je 0,01 % za 8 h, tedy základní sazba (CryptoTicker).
- Fear & Greed je 10, extrémní strach (alternative.me).
- Predikční trh na cenu DOGE ani ověřené cílové ceny analytiků jsem nenašel.

> Podklady: **datový list je z ranního běhu GitHub Actions (30. 12. 2026, 13:12 UTC)**, živý v sandboxu stáhnout nešel.
> - Cena v podkladu je poslední denní close z 29. 12. ($0,046232). Hodinový close v datovém listu byl $0,04686, tedy o 1,4 % výš.
> - V datovém listu chybí kalendář ForexFactory (HTTPError).

## Podle vrstev (30 dní)
- 📈 **Indikátory:** ↑ 27 % · → 34 % · ↓ 39 % (nízká jistota).
  - Na 4H a 1D je trend dolů (4H klesající swingy LH+LL, RSI 46,5).
  - Cena je 37,9 % pod EMA200 1D. Týden je pod EMA21 (RSI 31,4) a měsíc pod SMA10.
  - Pozice v 52týdenním rozpětí je jen 3,9 % (minimum $0,04182).
  - Proti tomu: 1H RSI 56 a cena v horních 81 % 20barového rozpětí. Denní swingy jsou formálně rostoucí (HH+HL).
  - 7denní delta je −11,4 % objemu, 24h delta −5,2 %. Delta je odhad ze svíček.
  - Zdroj: `structure`, `scenarios.state`, `orderflow`.
- 👥 **Tradeři a deriváty:** ↑ 27 % · → 33 % · ↓ 40 % (nízká).
  - Long overhang (OKX L/S 3,04 a rostoucí OI při klesající ceně, CryptoTicker) je palivo pro další dolování longů pod $0,0467 a $0,0456.
  - Funding je neutrální, takže přeplnění není extrémní. OI na Hyperliquid je 16,3 mil. USD, jen snímek bez historie.
  - Opce na DOGE nejsou.
- 💬 **Sentiment a o čem se mluví:** ↑ 29 % · → 33 % · ↓ 38 % (nízká).
  - Fear & Greed je 10 (průměr 30 dní 9,7). 🌡️ nálada je 25, medvědí pásmo (mood_log 30. 12.).
  - **Nové:** 21Shares 29. 12. oznámil, že zavře spotový **21shares Dogecoin ETF (TDOG)**, spolu s TSOL a TETH. Poslední obchodní den je 28. 1. 2027, likvidace 4. 2. 2027 ([SEC, Exhibit 99.1](https://www.sec.gov/Archives/edgar/data/0002064314/000121390026133586/ea031672801ex99-1.htm)).
  - Je to už třetí uzavřený DOGE fond: TXXD 4. 1. ([CryptoTicker](https://cryptoticker.io/en/21shares-dogecoin-leveraged-etf-closure-dogecoin-price/)) a Bitwise BWOW v září.
  - Velikost TDOG jsem neověřil. Jde hlavně o signál slabé poptávky, přímý prodejní tlak bude spíš malý.
  - Titulky v `events` jsou neutrální až negativní, např. „Second DOGE ETF Shuts Down – Crash Ahead?“ (Cryptonews.net, 29. 12.).
  - DOGE dnes ve scout.json mezi neobvyklými zmínkami ani v trendingu není.
  - 📡 Radar se týká BTC a je smíšený (od 27. 12. 31 bear / 27 bull záznamů). Žádný zdroj nemá výrazně nadprůměrnou úspěšnost (např. Analytici 171/349 = 49 %).
  - Extrémní strach beru jako kontrariánský kontext, proto je posun od základu jen malý.
- 🏦 **Makro a ekonomická politika:** ↑ 26 % · → 34 % · ↓ 40 % (střední).
  - Sazby jsou 4,00–4,25 % a CME FedWatch dává asi 85 % na zvýšení 27. 1. 2027 (březen ~61 %) ([Longbridge/Reuters, 28. 12.](https://longbridge.com/en/news/309835854)).
  - Zápis z FOMC vyjde dnes 30. 12. ve 20:00 SEČ.
  - US10Y je 5,06 % a DXY 106,94, obojí nad MA50 (`macro`).
  - Proti tomu VIX 15,5 a QQQ nad MA50. Korelace DOGE s QQQ za 30 dní je 0,51.
- 🌍 **Geopolitika a události:** ↑ 27 % · → 33 % · ↓ 40 % (nízká).
  - Titulky ≤ 72 h v `events`: „Treasuries Fall as Attack on Cuba Fuels Fiscal, Inflation Fears“ (Bloomberg, 29. 12.) a „Cuba tensions, higher oil prices and Fed rate bets“ (StreetInsider, 29. 12.).
  - Válka s Íránem dál zvedá ceny energií (EnergyNow, 29. 12.).
  - Soud v USA zastavil akciové perpy CFTC (Decrypt, The Block, 29. 12.). Na DOGE to přímo nedopadá.
  - 🧊 Křehkost K je +0,57, trh je křehký. Špatné zprávy se dotahují (+1,07), dobré se smažou (−0,80).
- ⛓️ **On-chain:** ↑ 28 % · → 34 % · ↓ 38 % (nízká).
  - Stablecoiny jsou na 278,7 mld. USD, za 7 dní +0,06 % a za 30 dní −0,61 % (DefiLlama). Stagnují.
  - Data o tocích DOGE na burzy nemám.
  - Coinbase do 28. 2. 2027 přesouvá úschovu DOGE na nové klíče. Velké přesuny tedy nejsou prodeje (scout.json).
- 📜 **Historie (základ):** ↑ 29,2 % · → 33,7 % · ↓ 37,1 % (n = 3278). Na 7 dní: ↑ 25,9 % · → 41,9 % · ↓ 32,2 % (n = 3301).

Na 7 dní mají vrstvy (makro se střední jistotou, ostatní s nízkou) jen posun 1–4 p. b. k poklesu: ↑ 24–25 % · → 40–42 % · ↓ 33–36 %.

Vyřazené vrstvy: žádné, všechny mají verdikt 🧪 málo dat (24/30). Celek = 0,5 × historie + 0,5 × vážený průměr vrstev (makro 2, ostatní 1). Žádný výsledek nepřekračuje 0,65.

## Scénáře 30 dní
1. **Býčí odraz (28 %): $0,0518 – $0,0663**
   - Spouštěč: denní close nad POC 7d $0,0502 a nad $0,0518 při úlevě BTC. Pomohl by mírný zápis FOMC (30. 12.) nebo měkčí NFP 8. 1. či CPI 13. 1.
   - Zneplatní: denní close pod $0,0458 (low 29. 12.).
2. **Pokračování v pásmu (34 %): $0,0412 – $0,0518**
   - Spouštěč: sváteční likvidita a žádný nový šok.
   - Zneplatní: denní close mimo pásmo.
3. **Medvědí pokračování (30 %): $0,0355 – $0,0412**
   - Spouštěč: průraz 52t minima $0,0418 a vyčištění longů. Dále jestřábí CPI 13. 1. před FOMC 27. 1. a odchod z TDOG před 28. 1.
   - Zneplatní: návrat nad EMA20 1D $0,0489.
4. **Šok (8 %): $0,028 – $0,0355**
   - Spouštěč: eskalace USA–Kuba nebo Írán, případně výprodej BTC. DOGE by šel pod 10. percentil 4týdenního pásma ($0,0355).
   - Zneplatní: uklidnění a stabilizace BTC.

Pásma vycházejí z prahů podkladu a z percentilů `scenarios` (4 týdny: 10 % $0,03548, medián $0,04623, 90 % $0,06630).

## Klíčová data a události v horizontu
- 30. 12. 2026, 20:00 SEČ: zápis z FOMC.
- 4. 1. 2027: konec 21Shares TXXD (pákový).
- 5. 1. JOLTS, 8. 1. NFP, 13. 1. CPI (Longbridge).
- 26.–27. 1.: FOMC, zvýšení na 85 % podle FedWatch. 28. 1.: HDP Q4 a PCE.
- 28. 1. 2027: poslední obchodní den spotového TDOG. Likvidace 4. 2. (SEC).
- Do 28. 2. 2027: Coinbase přesouvá úschovu DOGE.

## Spolehlivost
- Úspěšnost vrstev: všechny mají zatím málo dat (n = 24/30).
  - Mírně lepší než základ: geopolitika (+0,017) a on-chain (+0,014).
  - Zhruba na úrovni základu: sentiment a makro.
  - Horší než základ: technika (−0,079) a tradeři (−0,047). Proto se jejich odchylky drží malé.
- **FAKTA** jsou čísla z datového listu, podkladu a odkázaných URL (SEC, CryptoTicker, Longbridge). Ostatní titulky jsou jen titulky, obsah jsem neověřoval.
- **ODHAD** jsou všechny pravděpodobnosti vrstev a scénářů.

Nejde o finanční poradenství.
