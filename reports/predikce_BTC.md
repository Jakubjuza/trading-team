# 🔮 BTC – predikce ceny (29. 12. 2026, $48 965)

Celkově 7 dní: ↑ 32 % · → 40 % · ↓ 28 %   (růst = nad $51 676, pokles = pod $46 397; práh ±5,54 %)
Celkově 30 dní: ↑ 37 % · → 34 % · ↓ 29 %   (růst = nad $54 743, pokles = pod $43 797; práh ±11,8 %)
Kam se přiklání většina: trh sazeb čeká jestřábí Fed – ~85 % na zvýšení o 25 b. b. 27. 1. 2027 (CME FedWatch podle [Cointribune, 26. 12.](https://www.cointribune.com/en/fed-markets-price-in-an-85-chance-of-another-rate-hike-in-january/)), na [Robinhood predikčním trhu](https://robinhood.com/us/en/prediction-markets/economics/events/fed-rate-decision-in-january-2027-jan-27-2027/) 88¢ (29. 12.). Opční trh se jistí proti poklesu (25d skew +6,2, put/call OI 0,79 – Deribit), dav je v extrémním strachu (Fear & Greed 12).

Cena $48 965 = close 28. 12. (záloha predict_input). **Datový list je z ranního běhu GitHub Actions 29. 12. 13:58 UTC**; tehdy byl BTC na $48 372, tj. o ~1,2 % níž než referenční cena.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 35 · → 34 · ↓ 31 (7d: 30/40/30, střední) – 1D trend down, cena 27,6 % pod EMA200 a pod EMA50 ($55 004), týdenní RSI 31,3 a týden i měsíc pod EMA21/SMA10 (scenarios.state); proti tomu v horní části 20denního rozpětí (75,6 %), 1H swingy HH+HL. Pozor: vrstva má zatím zápornou úspěšnost (−0,108 vs. základ).
- 👥 Tradeři a deriváty: ↑ 36 · → 37 · ↓ 27 (7d: 31/42/27, nízká) – funding Hyperliquid +11 % p.a. (7d Ø 10 %, žádné přeplněné longy), puty dražší (skew +6,2), implied move 7d 8,04 % a ATM IV 55–58 % pod realizovanou volatilitou 88 % → opce čekají spíš klidnější pásmo; max pain nejbližší expirace $49 000. Long/short ratio ani cílové ceny analytiků jsem neověřil.
- 💬 Sentiment a o čem se mluví: ↑ 39 · → 34 · ↓ 27 (7d: 34/39/27, nízká) – Fear & Greed 12, 30denní průměr 10 (kontrariánský kontext, ale trvá už měsíc); 🌡️ nálada 26 „medvědí“ (29. 12.); 📡 radar od 26. 12. převážně medvědí titulky analytiků (18 bear / 12 bull, zdroj „Analytici“ má úspěšnost jen ~50 %), Cointelegraph 29. 12.: rekordní odliv kapitálu, realized cap −6,6 %.
- 🏦 Makro a ekonomická politika: ↑ 35 · → 34 · ↓ 31 (7d: 31/40/29, střední) – Fed zvýšil 9. 12. na 4,00–4,25 % a trh čeká další zvýšení 27. 1. (viz výše); US10Y 5,07 % a nad MA50, DXY 106,4 nad MA50 (~21měsíční maxima podle titulků), VIX 15,8 a QQQ nad MA50 (akcie drží); FOMC minutes tento týden (titulky TMGM). Korelace BTC–QQQ 0,34.
- 🌍 Geopolitika a události: ↑ 36 · → 33 · ↓ 31 (7d: 31/39/30, nízká) – USA 28. 12. udeřily na loděnici v přístavu Havana ([FinanceFeeds](https://financefeeds.com/us-warship-cuba-oil-stocks-bitcoin/); Bloomberg titulek 29. 12.: výnosy rostou na obavách z inflace kvůli útoku na Kubu); válka s Íránem dál tlačí ropu (titulky IEA/EnergyNow). 🧊 křehkost K +0,57 „křehký“ – špatné zprávy se dotahují (+1,07), dobré mažou (−0,79). Kalendář ForexFactory na příští týden nedostupný (HTTPError).
- ⛓️ On-chain: ↑ 36 · → 34 · ↓ 30 (7d: 32/39/29, nízká) – stablecoiny $278,8 mld., 30 dní −0,7 % (bez přítoku); spotová BTC ETF v prosinci do 25. 12. čistě −$1,7 mld. po rekordních −$6,2 mld. v listopadu, ale 24. 12. +$281,7 mln ([Cointelegraph 25. 12.](https://cointelegraph.com/news/bitcoin-etfs-281m-christmas-reverse-weekly-losses)); týden do 19. 12. −$902 mln ([Cointelegraph 21. 12.](https://cointelegraph.com/news/bitcoin-slips-46k-900m-weekly-etf-outflows)). Mt. Gox 28. 12. přesunul ≈ 34 358 BTC na nové adresy, ne na burzy (research/scout.json). Data sítě BTC chybí (timeout).
- 📜 Historie (základ): 7d ↑ 33,6 · → 39,3 · ↓ 27,2 (n = 3 612); 30d ↑ 38,3 · → 33,9 · ↓ 27,8 (n = 3 589).

Vyřazené vrstvy: žádné (žádná nemá verdikt ❌; všechny 🧪 málo dat 16/30).
Výpočet: final = 0,5 × historie + 0,5 × vážený průměr AI vrstev (střední 2, nízká 1); strop 0,65 nepřekročen.

## Scénáře 30 dní
1. Býčí průraz (37 %): $54 743 – $69 335 · spouštěč: denní uzavření nad $50 159–50 671 (likvidita a high minulého týdne), návrat přítoků do ETF, FOMC minutes bez dalšího jestřábího posunu · zneplatní: denní uzavření pod $46 154.
2. Pokračování v pásmu (34 %): $43 797 – $54 743 · spouštěč: dál žádné denní uzavření nad $50 000 (od 9. 12.), funding ~10 % p.a., stablecoiny beze změny · zneplatní: uzavření mimo pásmo.
3. Medvědí pokračování (21 %): $37 934 – $43 797 · spouštěč: ztráta $45 098–44 487 (likvidita, low minulého týdne), další odtoky z ETF, US10Y nad 5,07 % před FOMC 27. 1. · zneplatní: návrat nad $50 000 na denním uzavření.
4. Šok (8 %): $32 000 – $37 934 · spouštěč: eskalace USA–Kuba/Írán nebo prodej přesunutých zásob (Mt. Gox) na burzu, kapitulace pod 52t low $40 864 · zneplatní: týdenní uzavření nad $40 864.

(Pásmo 10.–90. percentilu na 4 týdny podle sekce scenarios: $37 934 – $69 335.)

## Klíčová data a události v horizontu
- 30. 12. 08:00 UTC: expirace opcí Deribit (max pain $49 000); tento týden zápis z FOMC (titulky TMGM 29. 12.).
- 6. 1. 2027: Coinbase přesouvá úschovu ETH/USDC/ERC-20 na nové klíče (velké on-chain přesuny, ne hack – scout.json).
- 8. 1. 2027: NFP (podle research/lessons.md); v Rusku od 8. 1. trestnost neregistrované těžby (scout.json).
- 27. 1. 2027: FOMC – ~85 % na zvýšení o 25 b. b.

## Spolehlivost
Úspěšnost vrstev (layer_track_record, n = 16, všechny „🧪 málo dat“): technika −0,108 a tradeři −0,046 proti základu (horší), sentiment +0,006, makro +0,014, geopolitika +0,034, on-chain +0,028 (mírně lepší). Proto se odchylky od základu drží v ±3–4 p. b.
FAKTA = čísla z datového listu (ranní běh 29. 12. 13:58 UTC), logů desku a odkazovaných URL. ODHAD = všechny pravděpodobnosti a rozdělení scénářů. Long/short ratio, Polymarket/Kalshi na cenu BTC v horizontu ani cílové ceny bank jsem neověřil.
Nejde o finanční poradenství.
