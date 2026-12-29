# 🔮 ETH – predikce ceny (29. 12. 2026, $1 573)

Celkově 7 dní: ↑ 31 % · → 39 % · ↓ 31 %   (růst = nad $1 647, pokles = pod $1 502; práh ±4,70 %)
Celkově 30 dní: ↑ 34 % · → 32 % · ↓ 34 %   (růst = nad $1 730, pokles = pod $1 430; práh ±9,97 %)
Kam se přiklání většina: Polymarket „What price will Ethereum hit in 2026?“ dává ↑ $1 750 do 31. 12. 15 ¢ a ↓ $1 250 3,1 ¢ (kopie stránky z 27. 12. 2026). Funding na Hyperliquidu je +11 % p.a., takže longy mírně převažují, ale nejsou přeplněné. Na Deribitu je put/call OI 0,77 a skew 25d +5,1, tedy puty jsou dražší.

Cena $1 572,89 je close z 28. 12. (podklad ze zálohy predict_input). Datový list je z ranního běhu GitHub Actions 29. 12. 2026 (13:58 UTC), kdy ETH stál kolem $1 550.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 33 · → 31 · ↓ 36 (nízká jistota). Na 1D je trend dolů: cena je pod EMA50 $1 673 a pod EMA200 $2 036 (−22,6 %). Na týdnu je pod EMA21 $1 952, týdenní RSI je 35,3 a režim je „týden ↓ · měsíc ↓“. Delta za 24 h je −32,9 % objemu a v order booku převažuje nabídka (imbalance −0,15). Proti tomu stojí rostoucí swingy na 1D (HH+HL) a RSI 1D 51,9. Zdroj: datový list, sekce structure, scenarios, orderflow a orderbook.
- 👥 Tradeři a deriváty: ↑ 33 · → 32 · ↓ 35 (nízká). Funding je +11 % p.a. (průměr za 7 dní 5,5 %) a OI $1,03 mld. Skew +5,1 znamená strach z poklesu. Implikovaný pohyb za 7 dní je 8,8 % a DVOL za týden klesl o 7,2. Polymarket nenaceňuje do konce roku žádný velký pohyb. Zdroj: derivatives, options a Polymarket.
- 💬 Sentiment a o čem se mluví: ↑ 36 · → 31 · ↓ 33 (nízká). Fear & Greed je 12 (Extreme Fear) a průměr za 30 dní je 10, což je kontrariánský kontext. 🌡️ Nálada je 26 (medvědí, 29. 12.). 📡 Radar vyprávění se za poslední 2 dny mírně naklání k medvědímu výkladu (38 záznamů, součet směrů −6). Zmínky ETH v médiích jsou na 0,86× obvyklého průměru (scout.json), tedy bez humbuku.
- 🏦 Makro a ekonomická politika: ↑ 31 · → 32 · ↓ 37 (střední). Podle CME FedWatch trh naceňuje s pravděpodobností 85 % zvýšení sazeb o 25 b. b. na FOMC 26.–27. 1. 2027 (Cointribune, 26. 12. 2026). US10Y je 5,06 % a nad MA50, DXY 106,4 je nad MA50 (titulky uvádějí 21měsíční maximum). Tlumí to VIX 15,8 a QQQ nad MA50. Korelace s QQQ za 30 dní je 0,49. Zdroj: macro a titulky z events.
- 🌍 Geopolitika a události: ↑ 32 · → 31 · ↓ 37 (nízká). Útok USA na Kubu potvrzují dva zdroje ze stejného dne (Bloomberg 29. 12.: „Treasuries Fall as Attack on Cuba Fuels Fiscal, Inflation Fears“; AFR 29. 12.). Válka s Íránem dál narušuje nabídku ropy (IEA podle EnergyNow, 28.–29. 12.). 🧊 Křehkost K +0,57 (křehký): špatné zprávy se dotahují (+1,07), dobré se smažou (−0,79). Kalendář ForexFactory se nenačetl (HTTPError).
- ⛓️ On-chain: ↑ 33 · → 32 · ↓ 35 (nízká). Stablecoiny se za 30 dní zmenšily o 0,7 % (DefiLlama). TVL Etherea je $33,0 mld.: za 7 dní +3,2 %, za 30 dní −8,4 %. Z ETH ETF za rok 2026 do 18. 12. odteklo netto $1,74 mld. Po 11 týdnech odtoků přišlo 14.–18. 12. $47,8 mil. (Bitcoin.com podle SoSoValue, 25. 12. 2026).
- 📜 Historie (základ): ↑ 34,9 · → 32,2 · ↓ 32,9 (n = 3 277; 7 dní: 31,6 / 38,9 / 29,5).

Vyřazené vrstvy: žádné. Všechny mají verdikt 🧪 (málo dat, 16/30).

## Scénáře 30 dní
1. Býčí průraz (31 %): $1 730 – $2 160. Spouští ho denní close nad $1 719 (maximum minulého týdne) a nad EMA50 $1 673, k tomu mírnější zápis z FOMC nebo přítoky do ETF. Zneplatní ho close pod $1 520.
2. Pokračování v pásmu (33 %): $1 430 – $1 730. Cena drží rozpětí minulého týdne $1 447–1 719 a nepřijde žádný makro šok. Zneplatní ho close mimo pásmo.
3. Medvědí pokles (28 %): $1 246 – $1 430. Spouští ho ztráta $1 447, jestřábí FOMC 26.–27. 1. 2027 a výnosy 10Y nad 5 %. Zneplatní ho návrat nad $1 595 (VAH 7d).
4. Šok (8 %): $1 050 – $1 246. Spouští ho eskalace kolem Kuby nebo Íránu (ropa), hack nebo kaskáda likvidací pod 52týdenním minimem $1 246. Zneplatní ho rychlý návrat nad $1 430.

Pásma vycházejí ze sekce `scenarios` (4 týdny: 10. percentil $1 246, 90. percentil $2 159; 13 týdnů: 10. percentil $1 055) a z prahů podkladu.

## Klíčová data a události v horizontu
- Tento týden zápis z FOMC (titulky TMGM z 29. 12. uvádějí „FOMC minutes week“; přesné datum jsem neověřil).
- 30. 12. 08:00 UTC expirace opcí na Deribitu, max pain $1 560.
- FOMC 26.–27. 1. 2027, kde trh čeká zvýšení s pravděpodobností 85 % (CME FedWatch přes Cointribune).
- Lido plánuje v lednu hlasování o post-kvantovém přechodu stakingu (Cointelegraph RSS, 29. 12.).
- Kalendář CPI a NFP nebyl v datovém listu dostupný (chyba ForexFactory).

## Spolehlivost
Dosavadní úspěšnost (layer_track_record, n = 16 u každé vrstvy, zatím málo dat): technika má skill −0,108 a tradeři −0,046, obě tedy horší než základ. Sentiment má +0,006, makro +0,014, geopolitika +0,034 a on-chain +0,028. Celek ještě nemá ✅, proto je váha historie 0,5 a žádný výsledek nepřekračuje 0,65.
FAKTA (se zdrojem) jsou čísla z datového listu, z logů desku a z uvedených URL. ODHAD jsou pravděpodobnosti vrstev a scénářů: odchylky od základu jsou jen ±2–4 p. b., protože fakta se navzájem ruší (extrémní strach a pozitivní funding proti jestřábímu Fedu, výnosům a trendu dolů).
Nejde o finanční poradenství.

Zdroje: [Polymarket](https://polymarket.com/event/what-price-will-ethereum-hit-before-2027) · [Cointribune – FedWatch 85 %](https://www.cointribune.com/en/fed-markets-price-in-an-85-chance-of-another-rate-hike-in-january/) · [Bitcoin.com – ETH ETF 2026](https://news.bitcoin.com/featured/ether-etfs-2026-1-74b-exodus-record-withdrawals-staking-pivot/)
