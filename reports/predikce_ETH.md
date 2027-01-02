# 🔮 ETH – predikce ceny (2. 1. 2027, cena $1 548,76)
Celkově 7 dní: ↑ 31,5 % · → 39,0 % · ↓ 29,5 %   (růst = nad $1 623,59, pokles = pod $1 477,38; práh ±4,83 %)
Celkově 30 dní: ↑ 34,9 % · → 32,2 % · ↓ 32,9 %   (růst = nad $1 707,69, pokles = pod $1 404,62; práh ±10,26 %)
Kam se přiklání většina: mírně medvědí. Fear & Greed je 12, tedy Extreme Fear (alternative.me, před týdnem 15), a 🌡️ nálada 17 „silně medvědí“ (mood_log 2. 1.). Na opcích Deribit jsou puty dražší (skew 25d +4,4, put/call OI 0,81). Funding na Hyperliquid je −7,0 % p.a. (Ø za 24 h −3,3 %), takže mírně převažují shorty. Kalshi dává 88 % na zvýšení sazeb o 25 bp v lednu 2027 ([FRED KXFEDDECISION27JANH25](https://fred.stlouisfed.org/series/KXFEDDECISION27JANH25), údaj z 30. 12. 2026).

> Celek se rovná historickému základu. Všech 6 AI vrstev má v `layer_track_record` verdikt ❌ (n = 48 každá), proto jsou **vyřazené** z celku. Jejich odhady níže slouží jen k měření.
> Cena = denní close 1. 1. 2027. Datový list je z ranního běhu GitHub Actions (2027-01-02 12:39 UTC), v té chvíli ETH stálo $1 532 (−5,5 % za 24 h). Živý datový list v sandboxu spustit nejde.

## Podle vrstev (30 dní)
- 📈 Indikátory (vyřazená): ↑ 33 · → 32 · ↓ 35 % – trend 1D i 4H je dolů. Cena je pod EMA50 1D ($1 658) i pod EMA200 ($2 017, −23 %). Týden je pod EMA21 (sklon −9,5 %, RSI 35), měsíc pod SMA10 ($2 046). Delta za 24 h je −9 % objemu. Na 1D jsou ale swingy HH+HL a RSI 48,8 (datový list). Režim týden/měsíc se jako směrový signál zatím nepotvrdil, proto jen malý posun.
- 👥 Tradeři a deriváty (vyřazená): ↑ 32 · → 36 · ↓ 32 % – ATM IV 30d je 62,8 %, pod realizovanou volatilitou (σ 4,15 %/den). Opce tedy počítají s užším pásmem, což mluví pro „do strany“. Implikovaný pohyb na 7 dní je ±8,7 %. Záporný funding (shorty platí) a skew +4,4 (puty dražší) se navzájem zhruba ruší. OI na Hyperliquid je $946 M, jen jako snímek bez historie (Deribit, Hyperliquid).
- 💬 Sentiment a o čem se mluví (vyřazená): ↑ 35 · → 32 · ↓ 33 % – F&G 12 (Ø 30 dní 10,2) je kontrariánský kontext, proti němu stojí nálada 17. Zmínky ETH v médiích jsou 0,23× obvyklého průměru (scout.json), tedy nezájem. V radaru vyprávění převažují obecné medvědí titulky o BTC („bear market 425 dní“), k ETH nic konkrétního.
- 🏦 Makro a ekonomická politika (vyřazená): ↑ 31 · → 31 · ↓ 38 % – Kalshi 88 % na zvýšení sazeb na FOMC 26.–27. 1. (FRED, 30. 12.). US10Y 5,20 % je nad MA50 (+3,4 % za 5 dní), DXY 107,4 nad MA50, QQQ pod MA50 (−2,2 % za 5 dní) a VIX za 5 dní +12,8 % (yfinance). Korelace ETH s QQQ je 0,47. FOMC spadá do 30denního horizontu.
- 🌍 Geopolitika a události (vyřazená): ↑ 33 · → 31 · ↓ 36 % – titulek „Bitcoin and Ether Slide Amid Renewed Strikes on Iran“ (The Defiant, 2. 1. 13:35, RSS v datovém listu). Druhý nezávislý zdroj z posledních 72 h jsem nenašel, proto jen malá váha. 🧊 Křehkost K +0,37 „křehký“ (před týdnem +0,58): špatné zprávy se dotahují (+0,64), dobré se mažou (−0,80). Na dnešek byl v kalendáři projev prezidenta Trumpa (ForexFactory, střední dopad). Kalendář na příští týden v datovém listu selhal.
- ⛓️ On-chain (vyřazená): ↑ 33 · → 32 · ↓ 35 % – TVL Etherea $32,3 mld., za 7 dní −4,1 %, za 30 dní −10,6 %. Stablecoiny $278,4 mld., za 30 dní −0,67 % (DefiLlama). ETH ETF za týden do 30. 12. čistý odtok −$7,8 M, 30. 12. přítok +$21,9 M ([Cryptonomist](https://en.cryptonomist.ch/2026/12/31/ethereum-etf-outflows/), 31. 12.).
- 📜 Historie (základ): ↑ 34,9 · → 32,2 · ↓ 32,9 % (n = 3 281; 7 d: ↑ 31,5 · → 39,0 · ↓ 29,5 %, n = 3 304).

7 dní (vyřazené vrstvy, jen k měření): technika ↑30/→39/↓31, tradeři ↑30/→41/↓29, sentiment ↑32/→39/↓29, makro ↑29/→39/↓32, geopolitika ↑30/→39/↓31, on-chain ↑30/→39/↓31 %.

## Scénáře 30 dní
1. Býčí průraz (33 %): $1 708 – $2 100 · spouštěč: denní close nad EMA50 1D $1 658, potom nad $1 708 (týdenní maximum $1 719). Pomohlo by zavírání shortů (funding je záporný) nebo měkčí CPI 13. 1. · zneplatní denní close zpět pod POC 7d $1 577
2. Pokračování v pásmu (33 %): $1 405 – $1 708 · spouštěč: trh vyčkává na NFP 8. 1., CPI 13. 1. a FOMC 26.–27. 1., cena se drží v rozpětí minulého týdne $1 447–1 719 · zneplatní denní close mimo pásmo
3. Medvědí (25 %): $1 240 – $1 405 · spouštěč: silné NFP nebo horké CPI potvrdí zvýšení sazeb, k tomu odtoky z ETF a ztráta týdenního minima $1 447 · zneplatní návrat nad $1 530 (VAL 7d)
4. Šok (9 %): $1 000 – $1 240 · spouštěč: eskalace kolem Íránu, výprodej dluhopisů, hack nebo likvidační kaskáda pod minimem 52 týdnů $1 246 · zneplatní držení nad $1 240 (10. percentil na 4 týdny)

Pásma navazují na prahy z podkladu a na percentily na 4 týdny z datového listu (10 % $1 239, 90 % $2 099).

## Klíčová data a události v horizontu
- 3. 1. 2027 08:00 UTC – opční expirace Deribit, max pain $1 600 (datový list)
- 8. 1. 2027 – NFP za prosinec ([Coinpaper](https://coinpaper.com/40723/will-the-fed-raise-interest-rates-again-in-january-2027), 18. 12. 2026)
- 13. 1. 2027 – CPI za prosinec (tamtéž)
- 26.–27. 1. 2027 – FOMC, rozhodnutí 27. 1. ve 14:00 ET, Kalshi 88 % na +25 bp ([FRED](https://fred.stlouisfed.org/series/KXFEDDECISION27JANH25))
- Víkend: CME je zavřená, gap z minulého týdne je uzavřený. Po velkém poklesu o víkendu se ETH za 24 h historicky obrátil v 76 % případů (n = 17, datový list, sessions).

## Spolehlivost
Žádná vrstva zatím nepřidává hodnotu. Skill proti základu po 48 vyhodnoceních: technika −0,061, tradeři −0,021, sentiment −0,020, makro −0,003, geopolitika +0,015, on-chain +0,006, historie 0,000. Všechny mají verdikt ❌, proto celek = historický základ a strop 0,65 se neuplatní.
FAKTA: čísla se zdrojem (datový list 2. 1. 12:39 UTC, logy desku, FRED/Kalshi, Coinpaper, Cryptonomist). ODHAD: pravděpodobnosti vrstev a scénářů. Vrstvy se od základu liší jen málo, protože signály jsou slabé nebo si odporují.
Nejde o finanční poradenství.
