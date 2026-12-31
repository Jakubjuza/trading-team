# 🔮 BTC – predikce ceny (31. 12. 2026, $49 938)

Celkově 7 dní: ↑ 34 % · → 39 % · ↓ 27 %   (růst = nad $52 744, pokles = pod $47 282)
Celkově 30 dní: ↑ 38 % · → 34 % · ↓ 28 %   (růst = nad $55 922, pokles = pod $44 595)
Kam se přiklání většina: deriváty mírně do longu – funding Hyperliquid +11 % p.a. (7d Ø 10,2 %), ale puty jsou dražší (25d skew +4,3, put/call OI 0,8, Deribit); Fear & Greed 19 = extrémní strach (alternative.me, před týdnem 13); trh se sazbami čeká zvýšení Fedu 27. 1. 2027 s pravděpodobností 83,8 % (CME FedWatch podle [coinpaper.com, 21. 12. 2026](https://coinpaper.com/40925/markets-price-in-an-83-chance-of-a-january-fed-rate-hike-what-s-driving-it)). Ověřitelný kurz Polymarketu nebo Kalshi na cenu BTC v lednu 2027 jsem nenašel.

> Cena $49 938 = close 30. 12. (podklad z prepare, záložní CSV). Datový list je **z ranního běhu GitHub Actions 31. 12. 13:29 UTC** (živý factsheet v sandboxu nejde, chybí ccxt); tehdy BTC stál ~$51 005 (1H close), tj. o ~2 % nad cenou z podkladu.
> **Celek = historický základ**, protože všechny vrstvy (i historie) mají v `layer_track_record` verdikt ❌ (n = 32) – žádná AI vrstva se do celku nezapočítává.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 39 % · → 34 % · ↓ 27 % – krátké TF rostou (1H HH+HL, RSI 65; 4H cena u EMA200 $51 098), ale 1D trend dolů (EMA50 $54 547, EMA200 $67 285, −25,7 %), týden pod EMA21 (RSI 31), měsíc pod SMA10; cena v 92 % 20denního rozpětí (datový list structure/scenarios). 7 d: ↑ 39 / → 38 / ↓ 23 – ranní cena ~2 % nad podkladem zkracuje cestu k růstovému prahu.
- 👥 Tradeři a deriváty: ↑ 37 % · → 34 % · ↓ 29 % – funding 11 % p.a. neutrální (ne přeplněný), OI $2,77 mld (jen snímek), skew +4,3 a max pain nejbližší expirace $48 000; implikovaný 7d pohyb 7,8 % odpovídá prahu (Deribit, Hyperliquid). Order book: ask zeď $52 138 ($1,67 M), bid zeď $49 501 ($1,58 M), hloubka do 2 % převažuje na straně ask (imbalance −0,14).
- 💬 Sentiment a o čem se mluví: ↑ 40 % · → 33 % · ↓ 27 % – F&G 19 (30d Ø 10) = kontrariánský kontext; 🌡️ nálada 19 „silně medvědí“ (mood_log 31. 12.); 📡 radar: poslední záznamy býčí (přítoky do ETF, „Bitcoin reclaims $50 000“ – WSJ/Bloomberg/MarketWatch 31. 12. o „quantum consensus“); zmínky BTC v médiích 0,61× normálu (scout.json), tedy bez hype.
- 🏦 Makro a ekonomická politika: ↑ 35 % · → 33 % · ↓ 32 % – Fed zvýšil 9. 12. na 4,00–4,25 %, FedWatch 83,8 % na další zvýšení 27. 1. (coinpaper.com, 21. 12.); zápis z jednání naznačuje další zvýšení v 2027 (titulky Economic Times/Livemint 31. 12.); DXY 107,1 nad MA50, US10Y 5,06 %, QQQ pod MA50, VIX 18 (+15 % za 5 dní) (yfinance). Korelace BTC–QQQ jen 0,31.
- 🌍 Geopolitika a události: ↑ 36 % · → 33 % · ↓ 31 % – nová cla na měď (NBC, LSE 31. 12.) a napětí kolem Íránu (Investing.com, Forbes ME 31. 12.); 🧊 křehkost K +0,57 „křehký“ (špatné zprávy se dotahují +1,07, dobré se smažou −0,79). Kalendář ForexFactory v datovém listu selhal (HTTPError) – data CPI/NFP neověřena.
- ⛓️ On-chain: ↑ 38 % · → 34 % · ↓ 28 % – stablecoiny $278,6 mld (7 d +0,15 %, 30 d −0,27 %, DefiLlama) = bez přítoku; ETF: +$449,4 M za 3 seance do 29. 12., ale za rok 2026 ~−$7,4 mld a v listopadu rekord −$6,2 mld ([Cointelegraph/SoSoValue, 29. 12.](https://cointelegraph.com/news/bitcoin-etf-inflow-streak-449-million-three-day)). Síť BTC: chyba (timeout).
- 📜 Historie (základ): ↑ 38,2 % · → 33,9 % · ↓ 27,9 % (n = 3589; 7 d: 33,6 / 39,3 / 27,2, n = 3612).

Vyřazené z celku (verdikt ❌): technika, tradeři, sentiment, makro, geopolitika, on-chain.

## Scénáře 30 dní
1. Býčí průraz (37 %): $55 922 – $70 310 · spouštěč: denní close nad $52 138 a 1D EMA50 $54 547, další přítoky do ETF · zneplatní: denní close pod $47 700.
2. Pokračování v pásmu (34 %): $44 595 – $55 922 · spouštěč: FOMC 27. 1. zvýší podle očekávání (naceněno), cena mezi minimem týdne $44 487 a EMA50 · zneplatní: close mimo pásmo.
3. Medvědí návrat (21 %): $38 850 – $44 595 · spouštěč: ztráta $47 282 a $44 487, jestřábí signál FOMC 27. 1., odlivy z ETF · zneplatní: close nad $52 744.
4. Šok (8 %): $32 438 – $38 850 · spouštěč: prolomení 52týdenního minima $40 864 – geopolitický šok, hack burzy při křehkém trhu · zneplatní: návrat nad $44 595.

Pásma: 10./90. percentil 4 týdnů $38 850 / $70 310, 13 týdnů $32 438 (sekce `scenarios`).

## Klíčová data a události v horizontu
- 1. 1. 2027 08:00 UTC – expirace opcí Deribit (max pain $48 000, OI 17 989 BTC).
- 18. 1. 2027 – newyorská pravidla pro stablecoiny sladěná s GENIUS Act (titulek FinanceFeeds 31. 12.).
- 27. 1. 2027 – rozhodnutí FOMC (FedWatch 83,8 % na zvýšení, coinpaper.com 21. 12.); historicky 1,62× větší rozkmit BTC 4 h po FOMC (reports/events.md).
- Data CPI a NFP: neověřena (kalendář v datovém listu selhal).

## Spolehlivost
Zatím žádná vrstva nepřidává hodnotu: n = 32 vyhodnocení na vrstvu, skill vs. základ od −0,082 (technika) po +0,015 (geopolitika), všechny ❌ – proto celek = historický základ a vrstvy jsou jen popis.
FAKTA: čísla z datového listu (ranní běh 31. 12. 13:29 UTC), mood/narrative/scout logy a dvě URL výše. ODHAD: pravděpodobnosti vrstev a scénářů.
Nejde o finanční poradenství.
