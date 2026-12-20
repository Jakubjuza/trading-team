# 🔮 ETH – predikce ceny (20. 12. 2026, referenční cena $1 514,79)

Celkově 7 dní: ↑ 32 % · → 39 % · ↓ 29 %   (růst = nad $1 588,55, pokles = pod $1 444,46; práh ±4,87 %)
Celkově 30 dní: ↑ 34 % · → 32 % · ↓ 34 %   (růst = nad $1 671,46, pokles = pod $1 372,81; práh ±10,34 %)
Kam se přiklání většina: Polymarket „What price will Ethereum hit in 2026“ (rozhodnutí 31. 12., objem $24,4 mil.): dotek $1 750 = 13 %, $2 000 = 4 %, propad na $1 250 = 35 %, na $1 000 = 9 % ([polymarket.com](https://polymarket.com/event/what-price-will-ethereum-hit-before-2027), uložená kopie z 18. 12. 02:44 UTC, tedy ještě před částí odrazu). Kurzy dávají větší šanci chvostu dolů než nahoru.

> **Referenční cena a stáří dat.** Podklad bere poslední denní close ze zálohy svíček (18. 12. 2026, $1 514,79), protože živá burzovní data v sandboxu nejdou. Proti této ceně se predikce vyhodnotí. **Datový list je z 19. 12. ráno** (GitHub Actions, 11:00 UTC). Tehdy byl ETH na $1 571 po +9 % za 24 h (Hyperliquid). Podle `research/scout.json` (CoinGecko, 20. 12. 05:21 UTC) je ETH na $1 541,54, za 24 h −0,8 % a za 7 dní +5,0 %. To je o 1,8 % nad referencí: k růstovému prahu za 7 dní chybí asi 3 %, k poklesovému asi 6,3 %.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 34 % · → 32 % · ↓ 34 %. Nižší timeframy jsou býčí: 1H i 4H mají HH+HL, RSI 71 a 70,5 (překoupeno), 4H je ale pořád pod EMA200 $1 616. Vyšší timeframy jsou medvědí: 1D LH+LL, −27 % pod EMA200, týden pod EMA21 se sklonem −9,8 %/4 t, týdenní RSI 30,9 a měsíc pod SMA10 (`structure`, `scenarios.state`). Síly se vyruší. Za 7 dní dávám mírně víc růstu (37/38/25), protože cena stojí nad referencí. Jistota nízká, za 7 dní střední.
- 👥 Tradeři a deriváty: ↑ 32 % · → 32 % · ↓ 36 %. Polymarket přikládá chvostu dolů větší šanci (viz výše) a puty jsou dražší: skew 25d +5,8, ATM IV 30d 65,4 %, DVOL 71,2 (Deribit). Proti tomu funding +11 % p.a. a za 7 dní +7,4 % p.a. (Hyperliquid, OI $1,23 mld.), tedy ne přeplněné longy, a put/call OI 0,56. Max pain na expiraci 20. 12. byl $1 460 (`derivatives`, `options`). Jistota nízká.
- 💬 Sentiment a o čem se mluví: ↑ 37 % · → 31 % · ↓ 32 %. Fear & Greed 12 (Extreme Fear, průměr za 30 dní 9,4) je kontrariánský kontext (`onchain`). 🌡️ Nálada 19. 12. byla 17, silně medvědí (`mood_log.jsonl`). Spolehlivější zdroje 📡 radaru (n ≥ 10, úspěšnost > 55 %) mají od 18. 12. 4 medvědí a 3 býčí zprávy (`narrative_log.jsonl`). Titulky k ETH jsou spíš pozitivní: SEC a DeFi (Motley Fool 17. 12.), S&P hodnotí ETH jako nejméně rizikový pro DeFi půjčky (Cointelegraph 17. 12.), návrat přítoků do ETF (Stocktwits 19. 12.). ETH má v médiích 0,71× obvyklých zmínek, „hot“ není (`scout.json`). Jistota nízká.
- 🏦 Makro a ekonomická politika: ↑ 32 % · → 32 % · ↓ 36 %. Jestřábí tón: „FOMC recap: Hawkish statement“ (Forex.com 17. 12.), ECB zvýšila sazby (Cointelegraph 17. 12.) a Reuters píše, že tradeři čekají další zvyšování (titulky v `events`). DXY 106,3 je nad MA50, US10Y 4,98 %. Pomáhá risk-on v akciích: VIX 17,4 (−25 % za 5 dní), QQQ +5,8 % za 5 dní, ale pod MA50, korelace ETH s QQQ 0,61 (`macro`). Jistota nízká, protože jde jen o titulky bez čísel FedWatch.
- 🌍 Geopolitika a události: ↑ 33 % · → 32 % · ↓ 35 %. 🧊 Křehkost K +0,39 (křehký, před týdnem +0,35): špatné zprávy se dotahují (+0,58), dobré se mazou (−0,69) (`fragility`). V titulcích je válka s Íránem (Investing.com 19. 12.) a 22. balík sankcí EU proti Rusku, který odřízl kryptosektor Kyrgyzstánu a zakázal KuCoin (CoinDesk 17. 12., Cryptonews 19. 12.). Kalendář na příští týden se nestáhl (HTTPError), známá je jen čtvrtletní expirace opcí 25. 12. Jistota nízká.
- ⛓️ On-chain: ↑ 33 % · → 32 % · ↓ 35 %. Stablecoiny $278,8 mld., za 7 dní −0,75 % a za 30 dní −1,98 %, kapitál tedy mírně odtéká. TVL Etherea $33,05 mld., za 7 dní +3 %, za 30 dní −10,3 % (DefiLlama v `onchain`). Toky do ETF jsou smíšené: 16. 12. odtok asi $12 mil. ([Crypto Briefing, 17. 12. 2026](https://cryptobriefing.com/bitcoin-ether-etf-outflows-2026-recovery/)), titulek 19. 12. hlásí návrat přítoků (Stocktwits). Jistota nízká.
- 📜 Historie (základ): ↑ 35 % · → 32,1 % · ↓ 32,9 % (n = 3 267, beze změny z podkladu).

Vrstvy za 7 dní (↑/→/↓ v %): technika 37/38/25, tradeři 32/38/30, sentiment 33/39/28, makro 31/39/30, geopolitika 30/40/30, on-chain 30/39/31, historie 31,5/38,9/29,6.

Vyřazené vrstvy: žádné, `layer_track_record` je zatím prázdný. Výpočet: vážený průměr AI vrstev (střední jistota váha 2, nízká 1) vychází za 7 dní 32,9/38,7/28,4 a za 30 dní 33,5/31,8/34,7. Celek = 0,5 × historie + 0,5 × průměr vrstev. Strop 0,65 se neuplatnil.

## Scénáře 30 dní
1. Býčí průraz (30 %): $1 671 – $2 250 · spouštěč: denní close nad maximem minulého týdne $1 613 a stěnou asků ~$1 616 (order book), pak $1 750 · zneplatní: denní close pod $1 500
2. Pokračování v pásmu (34 %): $1 373 – $1 671 · spouštěč: cena kmitá mezi POC 7d ~$1 472 a $1 613–1 671, funding pod 30 % p.a. · zneplatní: denní close mimo pásmo
3. Medvědí návrat (24 %): $1 245 – $1 373 · spouštěč: ztráta POC $1 472 a VAL $1 369, smazání odrazu (křehký trh), expirace 25. 12. · zneplatní: denní close nad $1 613
4. Šok (12 %): $950 – $1 245 · spouštěč: prolomení 52týdenního minima $1 245,52 (hack, sankce nebo regulace, propad akcií) · zneplatní: návrat nad $1 373 do týdne

Pásma vycházejí ze sekce `scenarios`: 10.–90. percentil za 4 týdny je $1 133–2 250 při roční volatilitě 80 %. Navazují na prahy z podkladu.

## Klíčová data a události v horizontu
- pá 25. 12. 09:00 (Praha): čtvrtletní expirace opcí BTC/ETH na Deribitu (`events`)
- svátky a nízká likvidita na konci roku. CME gap z 19. 12. je zavřený (`sessions`)
- 31. 12.: rozhodnutí trhu Polymarketu, viz výše
- kalendář makrodat na příští týden chybí (chyba stažení). Termíny CPI, NFP a FOMC jsem z ověřeného zdroje nepotvrdil, proto je neuvádím.

## Spolehlivost
Zatím málo dat: `layer_track_record` je prázdný a žádná vrstva ani celek nemají verdikt. Proto platí váha historie 0,5 a strop 0,65.
FAKTA: čísla ze sekcí datového listu (19. 12. 11:00 UTC), z `scout.json` (20. 12.) a z uvedených URL.
ODHAD: všechny pravděpodobnosti vrstev, celku i scénářů. Odchylky od základu jsou malé (≤ 6 p. b.), protože fakta jdou proti sobě.
Nejde o finanční poradenství.
