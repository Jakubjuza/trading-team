# 🔮 LINK – predikce ceny (2. 1. 2027, $7,20)
Celkově 7 dní: ↑ 34 % · → 35 % · ↓ 31 %   (růst = nad $7,52, pokles = pod $6,90; práh ±4,38 %)
Celkově 30 dní: ↑ 34 % · → 35 % · ↓ 31 %   (růst = nad $7,87, pokles = pod $6,59; práh ±9,28 %)
Kam se přiklání většina: k opatrnosti. Na Kalshi bylo 79 % na zvýšení sazeb o 25 bb na FOMC 27. 1. 2027 a 20 % na ponechání ([kalshi.com](https://kalshi.com/markets/kxfeddecision/fed-decision-in-jan-2027/kxfeddecision-27jan), uložená kopie z 15. 12. 2026, dnešní kurz jsem sám neviděl). Fear & Greed je 12, Extreme Fear (alternative.me, 2. 1.). Funding LINK na Hyperliquid je +11 % p.a., tedy mírně long, ale ne přeplněný (datový list). Titulek blockchain.news z 2. 1. zní „LINK tests $7.10 support as Binance futures positioning leans long“, ale číslo long/short jsem v textu nenašel. Ověřitelný kurz Polymarketu na LINK ani cílové ceny bank jsem nenašel.

> Datový list je z ranního běhu GitHub Actions (2027-01-02 ~12:40 UTC), živý datový list v sandboxu spustit nejde. Cena v podkladu je $7,20 (close 1. 1.). Poslední 1H close v datovém listu je $7,10, tedy −1,5 % pod referencí, ale stále nad hranicí poklesu pro 7 dní ($6,90).

Celek = historický základ. Všech 7 vrstev má v `layer_track_record` verdikt ❌ (n = 48; nejlépe geopolitika +0,015 a on-chain +0,006 proti základu, nejhůř technika −0,061), takže jsou **vyřazené** z průměru. Níže jsou jen pro informaci.

## Podle vrstev (30 dní)
- 📈 Indikátory (vyřazená): ↑ 31 % · → 34 % · ↓ 35 %
  - Trend je dolů na 1H, 4H i 1D. Cena je 26,8 % pod EMA200 1D a RSI je 35 / 35 / 38,5. Týden je pod EMA21 se sklonem −9 % za 4 týdny a pozice v 52t rozpětí je 5,4 %.
  - Delta objemu za 24 h je −39,7 % (odhad ze svíček).
  - Proti tomu: 52t minimum $6,71 (low prosince) je blízko a order book má 2× víc bidů než asků v pásmu 1 % (jen jedna burza).
  - Režim týden/měsíc se v testu jako směr nepotvrdil.
- 👥 Tradeři a deriváty (vyřazená): ↑ 33 % · → 35 % · ↓ 32 %
  - Na Hyperliquid je funding +11 % p.a. (Ø 7 d 10,3 %), OI $24,8 mil. (jen snímek, bez historie) a premium −0,01 %.
  - Opce pro LINK nejsou (Deribit má jen BTC a ETH).
  - Mírné longy v sestupném trendu jsou palivo pro likvidace, nad cenou ale leží likvidita $7,61–7,81. Asymetrie chybí.
- 💬 Sentiment a o čem se mluví (vyřazená): ↑ 36 % · → 34 % · ↓ 30 %
  - F&G je 12 (před týdnem 15, Ø 30 d 10,2) a 🌡️ nálada 17 „silně medvědí“ (mood_log 2. 1.). Extrémní strach beru jako kontrariánský kontext na 30 dní, proto +2 p. b. u růstu.
  - 📡 Radar za 72 h dal 24 býčích a 19 medvědích záznamů, tedy smíšený obraz.
  - LINK nemá v scout.json zvýšené zmínky. Titulky jsou neutrální až pozitivní, například 24/7 datové feedy pro RWA (Crypto Briefing, 31. 12.).
- 🏦 Makro a ekonomická politika (vyřazená, jistota střední): ↑ 30 % · → 35 % · ↓ 35 %
  - US10Y je 5,20 % (+3,4 % za 5 d), DXY 107,4 nad MA50, QQQ pod MA50 a −2,2 % za 5 d (yfinance). Korelace LINK s QQQ je 0,54.
  - Trh čeká zvýšení sazeb 27. 1. (Kalshi 79 %, kopie z 15. 12.).
  - Titulky z 31. 12.: S&P 500 skončil rok čtvrtým poklesovým měsícem v řadě (NBC), US futures padají kvůli obavám z inflace (Bloomberg).
  - Tři fakta ukazují stejným směrem, proto −4 p. b. u růstu.
- 🌍 Geopolitika a události (vyřazená): ↑ 32 % · → 33 % · ↓ 35 %
  - Cla USA na měď otřásla trhy 31. 12. (Bloomberg, Kitco, Motley Fool).
  - Konflikt s Íránem: titulek Bitcoin Magazine z 2. 1. uvádí pokles BTC na $47 000 po úderu USA a Izraele na Írán. Článek se mi nepodařilo otevřít, ale válku s Íránem zmiňují i titulky EnergyNow z 31. 12.
  - 🧊 Křehkost K +0,37 „křehký“ (před týdnem +0,58): špatné zprávy se dotahují (+0,64), dobré mizí (−0,80).
  - Kalendář ForexFactory na příští týden selhal (HTTPError).
- ⛓️ On-chain (vyřazená): ↑ 32 % · → 35 % · ↓ 33 %
  - Stablecoiny jsou $278,4 mld., −0,67 % za 30 d (DefiLlama).
  - Americké BTC ETF měly za rok 2026 první roční čistý odliv, $7,3 mld. (titulek Cointelegraph, 1. 1.).
  - GLNK ETF má AUM odhadem $115–152 mil. ([Crypto Briefing](https://cryptobriefing.com/grayscale-chainlink-etf-glnk-one-year), 2. 12. 2026). Aktuální toky do LINK ETF jsem neověřil.
- 📜 Historie (základ): ↑ 34,3 % · → 35,0 % · ↓ 30,7 % (n = 3281). Pro 7 dní: 34,0 / 35,1 / 30,9 (n = 3304).

## Scénáře 30 dní
Pásma navazují na prahy z podkladu a na 10.–90. percentil za 4 týdny ($5,83 – $9,62).
1. **Pokračování v pásmu (35 %): $6,59 – $7,87.**
   - Spouštěč: zvýšení sazeb 27. 1. je už naceněné a nepřijde nový šok. Cena se drží mezi 52t minimem $6,71 a pásmem POC/VAH týdne $7,39–7,75.
   - Zneplatní: denní close mimo pásmo.
2. **Býčí průraz (30 %): $7,87 – $9,62.**
   - Spouštěč: návrat nad likviditu $7,61–7,81, pak denní close nad max. minulého týdne $8,10. K tomu mírné NFP 8. 1. a CPI 13. 1.
   - Zneplatní: denní close pod $6,71.
3. **Medvědí pokračování (27 %): $5,83 – $6,59.**
   - Spouštěč: ztráta $6,71 a $6,50. K tomu horké NFP nebo CPI, případně jestřábí FOMC 27. 1.
   - Zneplatní: denní close nad $7,40 (close prosince).
4. **Šok (8 %): $4,90 – $5,83.**
   - Spouštěč: eskalace konfliktu s Íránem nebo výprodej BTC s kaskádou likvidací na křehkém trhu.
   - Zneplatní: deeskalace a LINK nad $6,50.

## Klíčová data a události v horizontu
- pá 8. 1. – NFP (prosinec)
- st 13. 1. – CPI (prosinec)
- 26.–27. 1. – FOMC, trh čeká +25 bb (Kalshi 79 %, kopie z 15. 12.)
- průběžně: konflikt s Íránem, cla na měď, víkendový CME gap (gap z minulého týdne −1,95 % je zaplněný)

## Spolehlivost
- Žádná vrstva zatím nepřidává hodnotu (n = 48 vyhodnocení na vrstvu, verdikt ❌). Celkové číslo je proto čistý historický základ a vrstvy slouží jen jako popis.
- FAKTA: všechna čísla z datového listu (ranní běh Actions), z logů desku a z uvedených URL.
- ODHAD: procenta vrstev a pravděpodobnosti scénářů.
- Neověřeno: dnešní kurz Kalshi (vidím jen kopii z 15. 12.), článek Bitcoin Magazine o Íránu (jen titulek), poměr long/short na Binance (jen titulek).

Popis, ne signál. Nejde o finanční poradenství.
