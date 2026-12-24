# 🔮 BTC – predikce ceny (24. 12. 2026, referenční cena $47 984 = close 22. 12.)

Celkově 7 dní: ↑ 33 % · → 40 % · ↓ 27 %   (růst = nad $50 583, pokles = pod $45 518)
Celkově 30 dní: ↑ 37 % · → 34 % · ↓ 29 %   (růst = nad $53 521, pokles = pod $43 019)
Kam se přiklání většina: Kalshi, cena BTC k 1. 1. 2027 (staženo 24. 12. 2026, čas snímku stránka neuvádí): $40–45k 15,4 %, **$45–50k 47,9 %**, $50–55k 25,6 % ([kalshi.com](https://kalshi.com/markets/kxbtcy/btc-price-on-jan-1-2027/kxbtcy-27jan0100)). Většina tedy čeká pásmo. CME FedWatch: 83,8 % na zvýšení sazeb 27. 1. 2027 ([Coinpaper, 21. 12.](https://coinpaper.com/40925/markets-price-in-an-83-chance-of-a-january-fed-rate-hike-what-s-driving-it)). CoinShares čeká pro celý rok 2027 pásmo $60–90k ([The Block, 2. 12.](https://theblock.co/news/markets/2026-12-02-bitcoin-could-trade-between-60000-and-90000-in-2027-coinshares-says-as-analysts-flag-recovery-hurdles-449016)).

> **Zdroj dat:** živý datový list v sandboxu selhal, protože síť blokuje burzy a zprávy. Použil jsem datový list z **23. 12. 2026 12:41 UTC** (research/predict_input/fs_BTC.json). Svíčky jsou ze zálohy, poslední close je 22. 12. Data o derivátech, opcích a order booku jsou tedy asi 18 h stará. Datový list byl vytvořen před vydáním Core PCE (23. 12. 14:30 SEČ).

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 35 % · → 34 % · ↓ 31 % (nízká jistota). Na 1D je trend klesající: close $48 044 je pod EMA20 $48 613, EMA50 $56 632 a EMA200 $68 811, RSI 43. Týdenní RSI je 27,3 a cena leží na 12,5 % 52týdenního rozpětí, takže je přeprodaná. 1H je nahoru, 4H smíšený. Odpor tvoří zeď asků $48 500 (1,55 M$) a kulatých $50k, podporu POC 7d $45 425 a zeď bidů $46 237 (datový list). Podle reports/scenarios.md se směr podle režimu v testu nepotvrdil, proto se od základu odchyluji jen málo.
- 👥 Tradeři a deriváty: ↑ 33 % · → 40 % · ↓ 27 % (nízká; pro 7 dní střední: ↑ 31 · → 45 · ↓ 24). Funding na Hyperliquid je 11 % p.a. (průměr 7 dní 8,6 %), tedy bez přeplnění. Deribit: put/call OI 0,7, skew 25d +7,7 (puty dražší), ATM IV 30d 63,2 %. Implikovaný 1σ pohyb za 7 dní je 8,75 % proti prahu 5,42 %, z toho vychází asi 46 % pro „do strany“ (datový list). Kalshi k 1. 1. přiřazuje pásmu $45–50k 47,9 %. Spekulativní longy ve futures BTC jsou blízko rekordu, asi 12 % OI (Kobeissi Letter přes [Stocktwits, 10. 12.](https://stocktwits.com/news-articles/markets/cryptocurrency/bitcoin-fails-to-hold-50-000-speculative-long-positioning-in-btc-futures-near-record-high-despite-crypto-downturn/cN5ZHbRR9DM)). Odraz 22. 12. byl podle desku zavírání shortů bez růstu OI (research/scout.json). Long/short ratio z CoinGlass stránka nezobrazila, takže ho neuvádím.
- 💬 Sentiment a o čem se mluví: ↑ 40 % · → 33 % · ↓ 27 % (nízká). Fear & Greed je 10 (Extreme Fear, průměr 30 dní 9,5) a 🌡️ nálada 23 (medvědí pásmo, 23. 12.). Extrémní strach beru jako kontrariánský kontext. 📡 Radar za 7 dní převážil k býčím titulkům (Anthropic, poznámky ke kvantové obraně BTC; Reuters „Bitcoin rises 6 %“). Všechny ale pocházejí ze zdrojů s úspěšností ≤ 55 %. Zdroje s n ≥ 10 a úspěšností > 55 % (CoinDesk, Decrypt, WatcherGuru, Wu Blockchain, The Block, @cointelegraph) se v tom okně neprojevily, proto váha zůstává malá.
- 🏦 Makro a ekonomická politika: ↑ 36 % · → 34 % · ↓ 30 % (nízká). Fed 9. 12. zvedl sazby na 4,00–4,25 % a trh cení 83,8 % na další zvýšení 27. 1. 2027 ([Coinpaper](https://coinpaper.com/40925/markets-price-in-an-83-chance-of-a-january-fed-rate-hike-what-s-driving-it)). FOMC je těsně za 30denním horizontem. Core PCE za listopad vyšel 3,4 %, stejně jako konsenzus, předtím 3,3 % ([forexfundamentals](https://forexfundamentals.com/economic-calendar/us-core-pce/2026-12-23)). Proti BTC hrají US10Y 5,01 % a DXY 106,36, oba nad MA50. Pro BTC hrají QQQ +7,3 % za 5 dní a VIX 17,2 (−32 % za 5 dní); korelace s QQQ je 0,44 (datový list).
- 🌍 Geopolitika a události: ↑ 36 % · → 33 % · ↓ 31 % (nízká). 25. 12. je čtvrtletní expirace na Deribitu, max pain nejbližší expirace $46 000. Cointelegraph uvádí 9,5 mld. $ OI s expirací o Vánocích ([21. 12.](https://cointelegraph.com/news/bitcoin-slips-46k-900m-weekly-etf-outflows)). 🧊 Trh je křehký: K +0,61, před týdnem +0,35, špatné zprávy se dotahují (+0,94), dobré mažou (−1,13). Přes svátky je nízká likvidita. Geopolitickou událost ze dvou zdrojů ≤ 72 h jsem neověřil, Hormuz mám jen z research/scout.json, proto ji nezapočítávám.
- ⛓️ On-chain: ↑ 35 % · → 34 % · ↓ 31 % (nízká). Stablecoiny $278,5 mld. klesly o 0,7 % za 7 dní a o 1,19 % za 30 dní, kapitál tedy odtéká (DefiLlama, datový list). Spotová ETF měla za týden do 18. 12. odliv asi −902 M$ a 18. 12. příliv +12,6 M$ (SoSoValue přes [Cointelegraph](https://cointelegraph.com/news/bitcoin-slips-46k-900m-weekly-etf-outflows)). 22. 12. odteklo −77,4 M$ (research/scout.json). Data o síti BTC chybí (timeout).
- 📜 Historie (základ): ↑ 38,5 % · → 33,9 % · ↓ 27,7 % (n = 3 589); pro 7 dní ↑ 33,6 · → 39,2 · ↓ 27,2 (n = 3 612).

Vyřazené vrstvy: žádné (layer_track_record je zatím prázdný). Celek = 0,5 × historie + 0,5 × vážený průměr vrstev. Strop 0,65 nebyl potřeba.

## Scénáře 30 dní
1. **Pokračování v pásmu (36 %): $43 020 – $53 520.** Spouštěč: vánoční expirace projde bez průrazu, svátky mají nízkou likviditu a trh čeká na FOMC 27. 1. Zneplatní ho denní close mimo pásmo.
2. **Býčí průraz (35 %): $53 520 – $65 000.** Spouštěč: denní close nad odporem $50–52k (týdenní maximum ~$51,1k, [BBN Times 20. 12.](https://www.bbntimes.com/financial/bitcoin-price-today-btc-holds-near-46-500-as-etf-outflows-pause-and-extreme-fear-lingers-before-christmas)), návrat přítoků do ETF, měkčí data z trhu práce (NFP 8. 1. 2027) a dotažení short squeeze. Zneplatní ho close pod $45 000.
3. **Medvědí pokračování (21 %): $37 000 – $43 020.** Spouštěč: silná lednová data posílí sázky na zvýšení sazeb, odlivy z ETF pokračují a padnou podpory $44k a $42,5k. Zneplatní ho close nad $50 000.
4. **Šok / kapitulace (8 %): $32 000 – $37 000.** Spouštěč: ztráta 52týdenního minima $40 864, nucené prodeje firem s BTC v rozvaze (Metaplanet, margin call Trump Media; research/scout.json) nebo geopolitický šok. 10. percentil 4 týdnů je $35 767 (datový list). Zneplatní ho udržení $40,9k na denním close.

## Klíčová data a události v horizontu
- 25. 12. 09:00 SEČ: čtvrtletní expirace opcí BTC/ETH na Deribitu. Max pain nejbližší expirace je $46 000.
- 25. 12. 00:30: Tokyo Core CPI, odhad 3,2 % (ForexFactory, datový list).
- 8. 1. 2027: NFP (research/lessons.md, kalendář desku).
- Polovina ledna: CPI za prosinec. Přesné datum jsem neověřil.
- 27. 1. 2027: FOMC, 83,8 % na zvýšení. Je těsně za 30denním horizontem, ale očekávání se projeví dřív.
- Kalendář na další týden (ForexFactory) se nepodařilo stáhnout.

## Spolehlivost
Zatím málo dat, layer_track_record je prázdný. Žádná vrstva ani celek zatím nemají ověřenou přidanou hodnotu proti historickému základu, proto se celek drží blízko základu.
**FAKTA** jsou čísla s uvedeným zdrojem: datový list z 23. 12. 12:41 UTC, Kalshi, FedWatch přes Coinpaper, Cointelegraph, BBN Times, forexfundamentals, Stocktwits a The Block. Údaje z research/scout.json pocházejí od AI průzkumníka desku a jejich primární zdroje jsem sám neotevřel.
**ODHAD** jsou všechny pravděpodobnosti a pásma scénářů.
Nejde o finanční poradenství.
