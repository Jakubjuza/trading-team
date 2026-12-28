# 🔮 DOGE – predikce ceny (28. 12. 2026, cena $0,048841)
Celkově 7 dní: ↑ 25,5 % · → 42 % · ↓ 32,5 %   (růst = nad $0,051631, pokles = pod $0,046202; práh ±5,71 %)
Celkově 30 dní: ↑ 28,3 % · → 33,8 % · ↓ 37,9 %   (růst = nad $0,054794, pokles = pod $0,043535; práh ±12,19 %)
Kam se přiklání většina: ani longy, ani shorty nejsou přeplněné. Funding na Hyperliquid je −7,3 % p.a., ale jeho 7denní průměr je +6,6 % (datový list). OI-vážený funding napříč burzami byl +0,01 %. Otevřené pozice činily 11,68 mld. DOGE proti 16,57 mld. v říjnovém maximu ([FXStreet podle CoinGlass](https://www.fxstreet.com/cryptocurrencies/news/dogecoin-price-forecast-doge-ticks-up-as-long-traders-add-positions-202612241528), 24. 12. 2026). Fear & Greed je 16, tedy extrémní strach. Predikční trhy nic použitelného nedávají: Polymarket má na DOGE jen trh, který se uzavírá 31. 12. 2026, a cílové ceny analytiků jsem z ověřeného zdroje nenašel.

> Podklady: datový list je **záloha z ranního běhu GitHub Actions (27. 12. 2026 12:07 UTC)**, poslední denní close je z **26. 12. 2026**. Živá data v sandboxu nejdou. Kalendář ForexFactory v datovém listu chybí (HTTPError), data událostí jsem proto ověřil na webu.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 27 % · → 34 % · ↓ 39 % (nízká jistota). Trend na 1D a 4H míří dolů. Close $0,0489 je pod EMA50 $0,0554 a 35 % pod EMA200 $0,0755. Týden je pod EMA21 (sklon −11,6 % za 4 týdny, RSI 31,8) a cena je jen 6 % nad 52týdenním minimem $0,0418. Proti tomu mluví rostoucí denní swingy (HH+HL), 24h delta +64 % objemu při nízkém objemu (0,23× průměru 7 dní, odhad ze svíček) a převaha nákupní strany v knize do 1 % (+0,38, jen jedna burza). Datový list: `structure`, `scenarios.state`, `orderflow`, `orderbook`.
- 👥 Tradeři a deriváty: ↑ 30 % · → 34 % · ↓ 36 % (nízká). Páka je vyčištěná, OI kleslo od října o ~30 % (FXStreet/CoinGlass, 24. 12.). Okamžitý funding na Hyperliquid je záporný (−7,3 % p.a.), takže při růstu hrozí mírný short squeeze. Proto jsem dal lehce nad základ na ↑. Opce pro DOGE nejsou (Deribit má jen BTC/ETH), long/short ratio z ověřeného zdroje nemám.
- 💬 Sentiment a o čem se mluví: ↑ 28 % · → 34 % · ↓ 38 % (nízká). Fear & Greed je 16 (před týdnem 13, průměr 30 dní 9,9). 🌡️ nálada je 25, medvědí pásmo (27. 12.). 📡 Radar je smíšený: Cowen varuje před dalším propadem BTC, Martinez čeká konsolidaci do začátku 2027 (narrative_log 28. 12., zdroj „Analytici (Google News)“ s n30 = 330 a úspěšností ~50 %, tedy bez extra váhy). O DOGE se mluví méně než obvykle (poměr zmínek 0,88, scout.json 28. 12.). Hlavní zprávou zůstává hack mostu doge.gay z 20. 12. (≈ 4,9 mil. USD, samotná síť Dogecoinu zasažena nebyla). Spotové DOGE ETF měly ve všech obchodních dnech čistý odliv ([blockchain.news](https://blockchain.news/news/20261213-price-prediction-doge-etf-assets-slip-to-721m-as), 13. 12. 2026).
- 🏦 Makro a ekonomická politika: ↑ 26 % · → 34 % · ↓ 40 % (střední). Fed zvedl sazby 9. 12. na 4,00–4,25 % a CME FedWatch dával 83,8 % na další zvýšení 27. 1. 2027 ([Coinpaper](https://coinpaper.com/40925/markets-price-in-an-83-chance-of-a-january-fed-rate-hike-what-s-driving-it), 21. 12. 2026). US10Y je 5,03 % a DXY 106,06, obojí nad MA50. Proti tomu stojí QQQ +2,0 % za 5 dní a VIX 14,8 (`macro`, korelace DOGE s QQQ 0,5). V horizontu vyjdou NFP 8. 1. a CPI 13. 1. 2027 ([BLS](https://www.bls.gov/schedule/2027/01_sched_list.htm)).
- 🌍 Geopolitika a události: ↑ 27 % · → 33 % · ↓ 40 % (nízká). 🧊 Křehkost K je +0,58, trh je křehký (před týdnem +0,39): špatné zprávy se dotahují (+0,95), dobré se smažou (−0,80). Válka USA–Írán pokračuje. 26. 12. hlásilo DD News pokles Sensexu a Nifty o ~2 % „kvůli válce USA–Írán“. Business Standard týž den psal o 2 mrtvých v Saúdské Arábii po dopadu trosek sestřelené rakety (titulky v `events`). Napětí v Zálivu trvá ([Gulf News](https://gulfnews.com/business/energy/oil-prices-slide-despite-gulf-tensions-what-uae-residents-need-to-know-today-dec-24-2026-1.500794794), 24. 12.).
- ⛓️ On-chain: ↑ 28 % · → 34 % · ↓ 38 % (nízká). Stablecoiny jsou na 279,1 mld. USD, za 7 dní +0,02 % a za 30 dní −0,71 % (DefiLlama). Kapitál tedy mírně odtéká, ale bez zrychlení. K odlivu přispívají toky z DOGE ETF. Data o tocích DOGE na burzy ani o síti DOGE nemám.
- 📜 Historie (základ): ↑ 29,2 % · → 33,8 % · ↓ 37,0 % (n = 3275 oken). Na 7 dní: ↑ 25,9 % · → 41,9 % · ↓ 32,2 % (n = 3298).

Na 7 dní mají všechny AI vrstvy nízkou jistotu a od základu se liší jen o 1–2 p. b. Jde o sváteční týden bez velkých dat a fakta se navzájem ruší.

Vyřazené vrstvy: žádné. Všechny mají v `layer_track_record` verdikt 🧪 málo dat (8/30). Celek = 0,5 × historie + 0,5 × vážený průměr vrstev (nízká jistota = 1, střední = 2). Žádný výsledek nepřekračuje 0,65.

## Scénáře 30 dní
1. Býčí průraz (28,3 %): $0,0548 – $0,0723.
   - Spouštěč: denní close nad EMA50 1D (~$0,0554) a nad high minulého týdne $0,0510 při úlevové rally BTC. Pomohla by měkčí data NFP 8. 1. nebo CPI 13. 1., která sníží šanci na zvýšení sazeb.
   - Zneplatní: návrat pod VAL $0,0484.
2. Pokračování v pásmu (33,8 %): $0,0435 – $0,0548.
   - Spouštěč: sváteční likvidita a žádný nový šok, cena kolem POC 7d $0,0502 a mezi $0,0427 a $0,0510.
   - Zneplatní: denní close mimo pásmo.
3. Medvědí pokračování (30,9 %): $0,0366 – $0,0435.
   - Spouštěč: průraz 52týdenního dna $0,0418 a jestřábí CPI 13. 1. před FOMC 27. 1. 2027.
   - Zneplatní: návrat nad $0,0496 (EMA20 1D).
4. Šok / kapitulace (7 %): $0,0298 – $0,0366.
   - Spouštěč: plošný výprodej s likvidacemi, eskalace USA–Írán v Zálivu, nový hack nebo regulační šok.
   - Zneplatní: udržení $0,0418.

Pásma navazují na prahy z podkladu. Rozpětí 4 týdny ze sekce `scenarios` je $0,0366 (10. percentil) až $0,0723 (90. percentil).

## Klíčová data a události v horizontu
- Do 31. 12.: konec roku, sváteční a tenká likvidita, zápis FOMC (titulky v `events`).
- pá 8. 1. 2027, 14:30 Praha: NFP za prosinec ([BLS](https://www.bls.gov/schedule/2027/01_sched_list.htm)).
- st 13. 1. 2027, 14:30 Praha: CPI za prosinec ([BLS](https://www.bls.gov/schedule/2027/01_sched_list.htm)).
- st 27. 1. 2027: FOMC, trh čeká zvýšení na ~84 % (FedWatch přes Coinpaper, 21. 12.). Rozhodnutí padne až za 30denním horizontem (ten končí 27. 1.).
- Průběžně: válka USA–Írán a útoky v Zálivu, dozvuky hacku mostu doge.gay.

## Spolehlivost
Vrstvy mají zatím jen 8 vyhodnocení, tedy málo dat (potřeba je 30). Skill proti základu:
- technika −0,14 a traderi −0,05, zatím horší než základ,
- sentiment +0,07, makro +0,07, geopolitika +0,09, on-chain +0,08.

Proto se celek drží těsně u historického základu.

FAKTA jsou čísla s uvedeným zdrojem (datový list, logy desku, odkazy výše). Pravděpodobnosti vrstev, celek a scénáře jsou ODHAD. Datový list je ze zálohy z 27. 12. a poslední svíčka je z 26. 12.

Nejde o finanční poradenství.
