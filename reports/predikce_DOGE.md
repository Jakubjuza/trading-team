# 🔮 DOGE – predikce ceny (29. 12. 2026, cena $0,047477)
Celkově 7 dní: ↑ 25,0 % · → 41,7 % · ↓ 33,3 %   (růst = nad $0,050175, pokles = pod $0,044925; práh ±5,68 %)
Celkově 30 dní: ↑ 28,0 % · → 33,9 % · ↓ 38,1 %   (růst = nad $0,053231, pokles = pod $0,042345; práh ±12,12 %)

Kam se přiklání většina: páka není přeplněná ani u longů, ani u shortů.
- Funding na Hyperliquid je +3,6 % p.a., 7denní průměr +5,8 % (datový list `derivatives`).
- Na OKX byl funding 0,01 % za 8 h, což je základní sazba. Otevřené pozice na perpu DOGE/USDT byly ~979 mil. DOGE ([CryptoTicker](https://cryptoticker.io/en/21shares-dogecoin-leveraged-etf-closure-dogecoin-price/), 25. 12. 2026).
- Fear & Greed je 12, extrémní strach (alternative.me).
- Predikční trh na cenu DOGE s použitelným horizontem jsem nenašel, ověřené cílové ceny analytiků také ne.

> Podklady: **datový list je z ranního běhu GitHub Actions (29. 12. 2026, 13:59 UTC)**. Svíčky v podkladu jsou ze zálohy predict_input, poslední denní close je z 28. 12. ($0,047477). V datovém listu už byla cena $0,04642, tedy o 2,2 % níž. Kalendář ForexFactory v datovém listu chybí (HTTPError) a CoinDesk RSS také.

## Podle vrstev (30 dní)
- 📈 **Indikátory:** ↑ 26 % · → 34 % · ↓ 40 % (nízká jistota).
  - Trend míří dolů na 1H, 4H i 1D. Na 4H jsou klesající swingy (LH+LL) a RSI 34,3.
  - Cena je 36,6 % pod EMA200 1D. Týden je pod EMA21 (sklon −11,9 % za 4 týdny, RSI 31,4), měsíc pod SMA10.
  - Cena je jen 5 % nad 52týdenním minimem $0,04182 (pozice v 52t rozpětí 5 %).
  - Proti tomu stojí rostoucí denní swingy (HH+HL) a 24h delta +45 % objemu, ovšem při objemu 0,36× průměru 7 dní (delta je odhad ze svíček). V knize do 2 % převažují nákupy (+0,175, jen jedna burza).
  - Zdroj: datový list, sekce `structure`, `scenarios.state`, `orderflow`, `orderbook`.
- 👥 **Tradeři a deriváty:** ↑ 28 % · → 34 % · ↓ 38 % (nízká).
  - Funding je neutrální (+3,6 % p.a.) a premium mírně záporné (−0,05 %). OI na Hyperliquid je 16,0 mil. USD, jen jako snímek bez historie.
  - Páka tedy nedává palivo ani pro squeeze, ani pro kaskádu.
  - Opce na DOGE nejsou (Deribit má jen BTC a ETH). Long/short ratio z ověřeného zdroje nemám.
- 💬 **Sentiment a o čem se mluví:** ↑ 28 % · → 34 % · ↓ 38 % (nízká).
  - Fear & Greed je 12 (před týdnem 12, průměr 30 dní 10). 🌡️ nálada je 26, medvědí pásmo (mood_log 29. 12.).
  - Titulky k DOGE jsou spíš negativní: „Second DOGE ETF Shuts Down“ (CoinGape, 29. 12.) a „Only 18% of DOGE Supply Is in Profit“ (Kriptofoni, 29. 12.).
  - 21Shares ukončuje 2× pákový fond TXXD (AUM ~1,37 mil. USD). Obchodování končí 4. 1. 2027, likvidace proběhne kolem 8. 1. ([CryptoTicker](https://cryptoticker.io/en/21shares-dogecoin-leveraged-etf-closure-dogecoin-price/)). Bitwise zavřel BWOW už v září ([The Block](https://www.theblock.co/news/business/2026-09-10-bitwise-shuts-down-dogecoin-etf-less-than-a-year-after-launch-414184)). Fond je malý, takže jde spíš o signál slabé poptávky než o přímý prodejní tlak.
  - 📡 Radar je smíšený a týká se BTC. Zdroj „Analytici (Google News)“ má úspěšnost 168/338 = 50 % (30 d), proto jsem mu nedal extra váhu.
  - DOGE dnes ve scout.json mezi neobvyklými zmínkami ani v trendingu není.
  - Extrémní strach beru jen jako kontrariánský kontext. Proto se odchyluji od základu jen mírně.
- 🏦 **Makro a ekonomická politika:** ↑ 26 % · → 34 % · ↓ 40 % (střední).
  - Fed 9. 12. zvedl sazby na 4,00–4,25 %. CME FedWatch dával 83,8 % na další zvýšení 27. 1. 2027 ([Coinpaper](https://coinpaper.com/40925/markets-price-in-an-83-chance-of-a-january-fed-rate-hike-what-s-driving-it), 21. 12. 2026).
  - US10Y je 5,06 % (+1,1 % za 5 dní) a DXY 106,41, obojí nad MA50. Titulky uvádějí dolar u 21měsíčních maxim a že „Treasuries Fall as Attack on Cuba Fuels Fiscal, Inflation Fears“ (Bloomberg, 29. 12.).
  - Proti tomu stojí VIX 15,8 a QQQ nad MA50. Korelace DOGE s QQQ za 30 dní je 0,51.
  - Tento týden vyjde zápis z FOMC (titulky tmgm.com, 29. 12.).
- 🌍 **Geopolitika a události:** ↑ 26 % · → 33 % · ↓ 41 % (nízká).
  - Útok USA na Kubu zmiňují tři titulky ≤ 72 h: Benzinga („XRP, Dogecoin Slide After Trump Strikes Cuba“, 29. 12. 03:26), Bloomberg (29. 12.) a AFR („Trump’s Havana attack“, 29. 12.). Všechny jsou v datovém listu `events`. Podrobnosti útoku jsem nad rámec titulků neověřil.
  - Válka s Íránem pokračuje: IEA hlásí největší výpadek dodávek ropy v historii (EnergyNow, 28. 12.).
  - 🧊 Křehkost K je +0,57, trh je křehký (před týdnem +0,61). Špatné zprávy se dotahují (+1,07), dobré se smažou (−0,79).
- ⛓️ **On-chain:** ↑ 28 % · → 34 % · ↓ 38 % (nízká).
  - Stablecoiny jsou na 278,8 mld. USD, za 7 dní −0,04 % a za 30 dní −0,7 % (DefiLlama). Kapitál pomalu odtéká, ale bez zrychlení.
  - Data o tocích DOGE na burzy ani o síti DOGE nemám. Údaj o 18 % zásoby v zisku je jen titulek, metodiku jsem neověřil.
- 📜 **Historie (základ):** ↑ 29,2 % · → 33,8 % · ↓ 37,0 % (n = 3277 oken). Na 7 dní: ↑ 25,9 % · → 41,9 % · ↓ 32,2 % (n = 3300).

Na 7 dní mají všechny AI vrstvy nízkou jistotu a od základu se liší o 1–4 p. b. Lehce převažuje pokles: cena v datovém listu už je o 2,2 % pod posledním close, 4H trend je klesající a trh je křehký.

Vyřazené vrstvy: žádné. Všechny mají v `layer_track_record` verdikt 🧪 málo dat (16/30). Celek = 0,5 × historie + 0,5 × vážený průměr vrstev (nízká jistota = 1, střední = 2). Žádný výsledek nepřekračuje 0,65.

## Scénáře 30 dní
1. **Býčí odraz (28,0 %): $0,0532 – $0,0687**
   - Spouštěč: denní close nad high minulého týdne $0,0524 a nad EMA50 1D $0,0548 při úlevě BTC. Pomohla by měkčí data NFP 8. 1. nebo CPI 13. 1. 2027.
   - Zneplatní: návrat pod $0,0467 (low minulého týdne).
2. **Pokračování v pásmu (33,9 %): $0,0423 – $0,0532**
   - Spouštěč: sváteční likvidita a žádný nový šok. Cena zůstane mezi 52t minimem $0,0418 a POC 7d $0,0502.
   - Zneplatní: denní close mimo pásmo.
3. **Medvědí pokračování (30,1 %): $0,0362 – $0,0423**
   - Spouštěč: průraz 52t minima $0,0418, jestřábí CPI 13. 1. před FOMC 27. 1. a konec TXXD 4. 1.
   - Zneplatní: návrat nad EMA20 1D $0,0492.
4. **Šok (8 %): $0,030 – $0,0362**
   - Spouštěč: eskalace USA–Kuba nebo Írán, případně výprodej BTC pod 10. percentil 4týdenního pásma (pro DOGE $0,0362).
   - Zneplatní: uklidnění geopolitiky a stabilizace BTC.

Pásma vycházejí z prahů podkladu a z percentilů v sekci `scenarios` (4 týdny: 10 % $0,03622, medián $0,047477, 90 % $0,068651).

## Klíčová data a události v horizontu
- 30.–31. 12. 2026: zápis z FOMC (titulky tmgm.com).
- 4. 1. 2027: konec obchodování 21Shares TXXD. 8. 1.: likvidace fondu (CryptoTicker).
- 8. 1. 2027: NFP. 13. 1. 2027: CPI. Data uvádí harmonogram BLS citovaný ve včerějším rozboru, dnes jsem je znovu neověřoval.
- 27. 1. 2027: FOMC, trh čeká zvýšení s pravděpodobností 83,8 % (Coinpaper / CME FedWatch, 21. 12.).
- Do 28. 2. 2027: Coinbase přesouvá úschovu DOGE na nové klíče. Velké on-chain přesuny nejsou prodeje (scout.json, ověřeno talent-scoutem).

## Spolehlivost
- Úspěšnost vrstev: všechny mají zatím málo dat (n = 16/30).
  - Lepší než základ: geopolitika (+0,034), on-chain (+0,028), makro (+0,014) a sentiment (+0,006).
  - Horší než základ: technika (−0,108) a tradeři (−0,046).
  - Výsledky jsou zatím slabý důkaz.
- **FAKTA** jsou čísla z datového listu, podkladu a odkázaných URL. Titulky jsou jen titulky: obsah článků jsem kromě CryptoTicker a Coinpaper neověřoval.
- **ODHAD** jsou všechny pravděpodobnosti vrstev a scénářů.

Nejde o finanční poradenství.
