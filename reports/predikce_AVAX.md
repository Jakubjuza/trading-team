# 🔮 AVAX – predikce ceny (20. 12. 2026, $6,06)
Celkově 7 dní: ↑ 29 % · → 37 % · ↓ 34 %   (růst = nad $6,31, pokles = pod $5,81; práh ±4,27 %)
Celkově 30 dní: ↑ 29 % · → 34 % · ↓ 38 %   (růst = nad $6,60, pokles = pod $5,55; práh ±9,03 %)
Kam se přiklání většina: konsenzus k ceně AVAX jsem neověřil (trh Polymarket/Kalshi na AVAX ani veřejné cílové ceny analytiků jsem nenašel). Tradeři na Hyperliquidu jsou po odrazu mírně v longu (funding +11 % p.a., 7denní průměr −0,1 %). Fear & Greed je 12 (Extreme Fear). Na lednovém zasedání Fedu (27. 1. 2027) trh čeká zvýšení sazeb: Robinhood ~82 % (staženo 19. 12.).

Cena a prahy jsou z podkladu `predictions.py prepare` (svíčky ze zálohy, poslední close 18. 12. 2026). **Datový list je z ranního běhu 19. 12. 2026 (11:01 UTC).** Živá data v sandboxu nešla stáhnout.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 29 % · → 34 % · ↓ 37 % – krátkodobě se cena odráží: 1H trend nahoru, 4H HH+HL, RSI 4H 70, cena na 100 % 20svíčkového rozpětí. Denní trend je ale dolů: cena pod EMA50 ($6,78) i EMA200 ($8,19), týden pod EMA21 (sklon −9,5 %/4 t.), měsíc pod SMA10, 52týdenní pozice 10 % (`structure`, `scenarios.state`). Režim týden/měsíc se jako směrový signál v testu nepotvrdil, proto se od základu skoro neodchyluju.
- 👥 Tradeři a deriváty: ↑ 29 % · → 34 % · ↓ 37 % (= základ) – funding na Hyperliquidu se otočil ze záporného (7d průměr −0,1 % p.a.) na +11 % p.a., takže shorty se zavřely. Přeplněné longy to nejsou (hranice je ~30 %). OI je malé ($10,7 mil.) a jde jen o jeden snímek. Opce na AVAX nejsou, predikční trh ani cílové ceny jsem neověřil. Jasná asymetrie tu není.
- 💬 Sentiment a o čem se mluví: ↑ 31 % · → 34 % · ↓ 35 % – Fear & Greed 12, 30denní průměr 9,4 (kontrariánský kontext). 🌡️ Nálada 17 („silně medvědí“, ale roste z 11 ze 17. 12.). 📡 Radar za 17.–19. 12.: zdroje s n ≥ 10 a úspěšností > 55 % psaly 7× medvědí a 4× býčí vyprávění, všechny zdroje dohromady 20 medvědích a 35 býčích. K minci se objevil titulek o kvantově odolném podpisu Quill na testnetu (Kriptofoni, PrimeXBT, 17. 12.). V `scout.json` AVAX není.
- 🏦 Makro a ekonomická politika: ↑ 27 % · → 33 % · ↓ 40 % – Fed 12. 12. 2026 zvýšil sazby na 4,00–4,25 % a naznačil další zvyšování v roce 2027 ([Crypto Briefing, 12. 12.](https://cryptobriefing.com/fed-raises-rates-signals-more-hikes-in-2027-to-fight-inflation/)). Na leden trh dává zvýšení ~82 % ([Robinhood](https://robinhood.com/us/en/prediction-markets/economics/events/fed-rate-decision-in-january-2027-jan-27-2027/)). Rozhodnutí 27. 1. ale padne až po 30denním horizontu. DXY 106,3 nad MA50, US10Y 4,98 %. Proti tomu stojí ústup VIX na 17,4 (−25 % za 5 dní) a QQQ +5,8 % za 5 dní. AVAX má s QQQ korelaci 0,72 (`macro`).
- 🌍 Geopolitika a události: ↑ 27 % · → 33 % · ↓ 40 % – 🧊 křehkost K +0,39 („křehký“, před týdnem +0,35): špatné zprávy se dotahují (+0,58), dobré se smažou (−0,69) (`fragility`). V titulcích je válka s Íránem a zpřísnění sankcí na ropu (Investing.com, 19. 12.) a 22. sankční balík EU proti Rusku se zákazem KuCoinu v EU (Cryptonews, 19. 12.). V kalendáři je jen čtvrtletní expirace opcí BTC/ETH 25. 12. Kalendář ForexFactory na příští týden se nenačetl (chyba).
- ⛓️ On-chain: ↑ 27 % · → 34 % · ↓ 39 % – stablecoiny $278,8 mld. (−0,75 % za 7 dní, −2,0 % za 30 dní = odliv). TVL Avalanche $0,42 mld. (+5,1 % za 7 dní, −4,5 % za 30 dní) (DefiLlama, `onchain`). Americké spotové AVAX ETF měly v listopadu čistý odliv ~$1,05 mil., od 13. do 30. 11. nulové toky, AUM ~$35,8 mil. ([CryptoDaily, 1. 12.](https://cryptodaily.co.uk/2026/12/avax-etfs-log-11-straight-days-of-zero-flows-after-a-1m-november-outflow)). Prosincové toky jsem neověřil.
- 📜 Historie (základ): ↑ 29,3 % · → 33,7 % · ↓ 37,0 % (n = 2221). Pro 7 dní ↑ 28,7 % · → 37,4 % · ↓ 33,8 % (n = 2244).

Vyřazené vrstvy: žádné (`layer_track_record` je zatím prázdný). Všechny AI vrstvy mají nízkou jistotu, jen makro na 30 dní střední. `final` = 0,5 × historie + 0,5 × vážený průměr vrstev.

## Scénáře 30 dní
1. Býčí průraz (24 %): $6,60 – $8,65 · spouštěč: denní close nad EMA50 ($6,78) a pak nad $7,20, případně start obchodování REX-Osprey AVAX + Staking ETF (registrace je účinná od 18. 12. 2026, datum obchodování neoznámeno – [Coinranking](https://coinranking.com/news/avalanche-avax-etf-registration-takes-effect-december-18-2026)) · zneplatní: denní close pod $5,81
2. Pokračování v pásmu (37 %): $5,55 – $6,60 · spouštěč: odraz vyprchá pod EMA50 a cena drží value area 7d ($5,56–5,98) a $6 · zneplatní: close nad $6,60 nebo pod $5,55
3. Medvědí pokračování (31 %): $4,66 – $5,55 · spouštěč: ztráta minima minulého týdne $5,53 a likviditních poolů $5,63–5,72, slabší BTC, jestřábí Fed · zneplatní: close zpět nad $6,20
4. Šok (8 %): $3,86 – $4,66 · spouštěč: prolomení 52týdenního minima $5,04, kapitulace BTC nebo geopolitický šok · zneplatní: týdenní close nad $5,04

Krajní body pásem vycházejí z 10. a 90. percentilu za 4 týdny ($4,66 / $8,65) a ze 13týdenního 10. percentilu ($3,86) v sekci `scenarios`.

## Klíčová data a události v horizontu
- 25. 12. 2026 09:00 (Praha): čtvrtletní expirace opcí BTC/ETH na Deribitu
- Svátky: tenčí likvidita na konci roku (CME gap ze 14. 12. je vyplněný)
- REX-Osprey AVAX + Staking ETF: datum zahájení obchodování zatím není oznámené
- 27. 1. 2027: FOMC (mimo 30denní horizont, ale trh ho už nacenuje, zvýšení ~82 %)
- Termíny CPI/NFP na leden jsem neověřil (kalendář ForexFactory se nenačetl)

## Spolehlivost
Úspěšnost dosavadních predikcí: zatím málo dat, `layer_track_record` je prázdný. Celkový verdikt proto není ✅ a platí strop 0,65 na výsledek v `final` (tady ho nic nepřekračuje).
FAKTA: čísla z datového listu (19. 12. 2026 11:01 UTC), z podkladu (close 18. 12.), z logů desku a z uvedených URL.
ODHAD: všechny pravděpodobnosti vrstev a scénářů. Odchylky od základu jsou malé (±2–3 p. b.), protože signály stojí proti sobě (krátkodobý odraz a extrémní strach proti sestupnému trendu, jestřábímu Fedu, křehkosti trhu a odlivu stablecoinů).
Nejde o finanční poradenství.
