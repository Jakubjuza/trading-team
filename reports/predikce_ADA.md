# 🔮 ADA – predikce ceny (1. 1. 2027, cena $0,1247)

> Podklad vychází z denního close 31. 12. 2026 ($0,124722). **Datový list je z ranního běhu GitHub Actions** (1. 1. 2027, ~13:58 UTC), protože živý datový list v sandboxu nejde spustit (chybí ccxt). V době datového listu byla cena $0,1285 (1H close 12:00 UTC) a střed order booku $0,1301, tedy **+3,0 až +4,3 % nad základem predikce** – 7denní horní práh $0,1305 byl v tu chvíli jen ~0,3 % nad středem knihy.

Celkově 7 dní: ↑ 29,1 % · → 37,2 % · ↓ 33,7 %   (růst = nad $0,1305, pokles = pod $0,1192; práh ±4,62 %)
Celkově 30 dní: ↑ 28,3 % · → 32,4 % · ↓ 39,2 %   (růst = nad $0,1369, pokles = pod $0,1136; práh ±9,80 %)

**Celek se rovná historickému základu.** Všech 6 AI vrstev má v `layer_track_record` verdikt ❌ (n = 40), proto jsou z celku vyřazené.

Kam se přiklání většina: medvědím směrem.
- Fear & Greed 19 (Extreme Fear), před týdnem 15, 30denní průměr 10,2 (alternative.me, `onchain`).
- 🌡️ Nálada 17, pásmo „silně medvědí“ (mood_log, 1. 1. 2027).
- Trh cení ~83 % na zvýšení sazeb Fedu v lednu ([Coinpaper](https://coinpaper.com/40925/markets-price-in-an-83-chance-of-a-january-fed-rate-hike-what-s-driving-it) – viděl jsem jen titulek ve výsledcích vyhledávání, datum neověřeno; přímý [CME FedWatch](https://www.cmegroup.com/en/markets/interest-rates/cme-fedwatch-tool.html) jsem neotevřel).
- Predikční trhy na ADA (Polymarket, Kalshi), long/short napříč burzami ani cílové ceny bank jsem neověřil.

## Podle vrstev (30 dní)
- 📈 **Indikátory: ↑ 31 · → 33 · ↓ 36 (nízká; 7 d ↑ 38 · → 35 · ↓ 27).**
  - Denní trend dolů: close $0,1249 pod EMA20 $0,1279, EMA50 $0,1415 a EMA200 $0,1933 (−35 %), RSI 43 (`structure`).
  - Týden i měsíc ↓: týdenní RSI 34,5, pozice v 52T rozpětí 3,4 %, 52T minimum $0,1137; měsíc pod SMA10 $0,1944 (`scenarios.state`).
  - Krátkodobě síla nahoru: 4H swingy HH+HL, 1H RSI 62,6 a cena v 87 % rozpětí 20 svíček; objem 24 h je 2,2× nad 7denním průměrem, ale delta 24 h −11,7 % objemu (`structure`, `orderflow`).
  - Na 7 dní je nejsilnější fakt blízkost horního prahu ($0,1305 vs. střed knihy $0,1301) → 7d ↑ 38 %.
- 👥 **Tradeři a deriváty: ↑ 29 · → 33 · ↓ 38 (nízká).**
  - Funding na Hyperliquidu +11 % p.a., průměr 24 h +3 %, 7 dní −14,6 % p.a. – přeplněné shorty se zavírají (`derivatives`).
  - OI jen $17,9 mil., jedna burza, bez historie.
  - Order book: v pásmu 0,5 % převaha bidů (imbalance +0,25), v 1–2 % vyrovnaný (+0,05 / −0,01); ask walls $0,1311–0,1314, bid walls $0,1288–0,1293 (`orderbook`).
  - Opce pro ADA nejsou (Deribit jen BTC/ETH).
- 💬 **Sentiment a o čem se mluví: ↑ 27 · → 32 · ↓ 41 (nízká).**
  - F&G 19 a nálada 17 jsou kontrariánský kontext, ne signál.
  - Titulky k ADA (`events.news`): Kriptofoni 31. 12. – stablecoinový trh na Cardanu se zmenšuje 12. týden v řadě; TradingView 31. 12. – Node 12.0.0 připravuje Dijkstru; CryptoRank 31. 12. – „Can ADA Start 2027 With a Breakout Above $0.135?“.
  - Scout: hard fork Dijkstra odložen na Q1 2027 bez data (Intersect bulletin #44, přes Cryptonews.net / Altcoin Buzz v `scout.json`), dopad „neutral“.
  - 📡 Radar: aktivní titulky jsou o BTC; Analytici (Google News) mají úspěšnost 30 d 48 % (179/373) → žádná přidaná váha.
- 🏦 **Makro a ekonomická politika: ↑ 24 · → 32 · ↓ 44 (střední).**
  - DXY 107,44 nad MA50 (+1,0 % za 5 dní), US10Y 5,20 % (+3,4 % za 5 dní), QQQ pod MA50 (−2,2 % za 5 dní), VIX 17,7 (+12,8 % za 5 dní); korelace ADA–QQQ 30 d 0,55 (`macro`).
  - Titulky 30.–31. 12.: „Fed officials float larger rate hikes as inflation progress stalls“ (Cointelegraph), „US Futures Slump as Surging Copper, Oil Reignite Inflation Fears“ (Bloomberg).
- 🌍 **Geopolitika a události: ↑ 26 · → 31 · ↓ 43 (nízká).**
  - 31. 12.: Trump schválil 15% clo na rafinovanou měď (Bloomberg; CoinDesk „Bond market melts down, hitting bitcoin, as Trump approves copper tariffs, mulls Iran strikes“).
  - 🧊 Křehkost K +0,57 „křehký“: špatné zprávy se dotahují (+1,07), dobré mažou (−0,79) (`fragility`).
  - Kalendář na příští týden se nenačetl (ForexFactory HTTPError) – NFP/CPI v horizontu jsem neověřil.
- ⛓️ **On-chain: ↑ 26 · → 32 · ↓ 42 (nízká).**
  - Stablecoiny celkem $278,1 mld., −0,86 % za 30 dní; TVL Cardana $0,03 mld., −23 % za 30 dní (DefiLlama, `onchain`).
- 📜 **Historie (základ): ↑ 28,3 · → 32,4 · ↓ 39,2** (n = 3280; 7 d ↑ 29,1 · → 37,2 · ↓ 33,7, n = 3303).

## Scénáře 30 dní
1. **Býčí průraz (27 %): $0,137 – $0,168** · spouštěč: denní close nad high minulého týdne $0,1345 a udržení nad EMA20 1D $0,1279, pokračující short squeeze · zneplatní: denní close pod $0,1219.
2. **Pokračování v pásmu (33 %): $0,1136 – $0,137** · spouštěč: bez impulsu do FOMC 27. 1. · zneplatní: close mimo pásmo.
3. **Medvědí pokračování (29 %): $0,100 – $0,1136** · spouštěč: ztráta 52T minima $0,1137, zvýšení sazeb 27. 1., další růst DXY a výnosů · zneplatní: close nad $0,1219.
4. **Šok (11 %): $0,085 – $0,100** · spouštěč: geopolitický/makro šok (Írán, cla) na křehkém trhu · zneplatní: udržení $0,100 (10. percentil 4T pásma).

Pásma se opírají o 4T percentily ze `scenarios` ($0,1001 / $0,1247 / $0,1683) a prahy podkladu.

## Klíčová data a události v horizontu
- FOMC 27. 1. 2027 (trh cení převážně zvýšení – viz výše).
- Hard fork Dijkstra: Q1 2027, přesné datum nezveřejněno (scout).
- Kalendář makrodat na příští týden nedostupný (chyba zdroje).

## Spolehlivost
- `layer_track_record` (n = 40): technika −0,061, tradeři −0,022, sentiment −0,010, makro 0,000, geopolitika +0,014, on-chain +0,010 skill proti základu – všechny ❌ „zatím nepřidává“. Celek proto = historický základ; vrstvy jsou jen popisné.
- FAKTA: čísla z datového listu (GitHub Actions 1. 1. 2027 13:59 UTC), mood_log, scout, narrative_sources a uvedené URL/titulky. ODHAD: pravděpodobnosti vrstev a scénářů.
- Živý datový list nešel spustit (chybí ccxt); cena se mezi close a datovým listem posunula o +3 až +4 %.

Nejde o finanční poradenství.
