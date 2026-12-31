# 🔮 ETH – predikce ceny (31. 12. 2026, $1 594,56)

Celkově 7 dní: ↑ 32 % · → 39 % · ↓ 30 %   (růst = nad $1 671, pokles = pod $1 522; práh ±4,79 %)
Celkově 30 dní: ↑ 35 % · → 32 % · ↓ 33 %   (růst = nad $1 757, pokles = pod $1 447; práh ±10,17 %)
Kam se přiklání většina: CME FedWatch dává 83,8 % na zvýšení sazeb 27. 1. 2027 (Coinpaper, 21. 12. 2026). Funding ETH na Hyperliquidu je +11 % p.a., longy tedy mírně převažují, ale přeplněné nejsou. Na Deribitu je put/call OI 0,84 a skew 25d +3,1, puty jsou jen mírně dražší (před dnem +5,5). Fear & Greed je 19, tedy Extreme Fear (alternative.me).

Cena $1 594,56 je close z 30. 12. (podklad prepare, svíčky ze záložního CSV z ranního běhu). **Datový list je z ranního běhu GitHub Actions 31. 12. 2026 (13:29 UTC).** Živý datový list v sandboxu nešel spustit, protože chybí ccxt. Ráno stál ETH kolem $1 639 (1H close), o 2,8 % výš než cena podkladu. Do horního 7denního prahu mu tak zbývá jen +1,9 %, do dolního −7,2 %.

Celek se rovná historickému základu, protože všechny vrstvy mají v `layer_track_record` verdikt ❌ (n = 32) a do průměru se nezapočítávají.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 35 · → 32 · ↓ 33 (nízká; za 7 dní 37 / 37 / 26). Za 7 dní pomáhá výchozí bod. 1H trend je nahoru (RSI 65,2), 4H RSI 66,6 a 1D swingy HH+HL. Delta za 24 h je +13 % objemu. Proti stojí 1D trend dolů (EMA50 $1 665, EMA200 $2 026, cena −21 % pod EMA200), týdenní RSI 35,3 a režim „týden ↓ · měsíc ↓“. Delta za 7 dní je −4,9 %. Zdroj: structure, orderflow, scenarios.
- 👥 Tradeři a deriváty: ↑ 35 · → 32 · ↓ 33 (nízká). Funding je +11 % p.a. (průměr 7 dní 6,1 %), OI $1,09 mld. (Hyperliquid). Skew +3,1 a put/call 0,84 ukazují jen mírný strach z poklesu. Implikovaný pohyb za 7 dní je 8,74 %, DVOL 66,1 (za týden −6,6). Max pain expirace 1. 1. je $1 540. Zdroj: derivatives, options. Polymarket na cenu ETH za 30 dní jsem neověřil (trh „before 2027“ dnes končí).
- 💬 Sentiment a o čem se mluví: ↑ 37 · → 31 · ↓ 32 (nízká). Fear & Greed je 19 (před týdnem 13, průměr za 30 dní 10), což je kontrariánský kontext. 🌡️ Nálada spadla na 19 (silně medvědí, 31. 12., mood_log). Zmínky ETH v médiích jsou na 1,03× obvyklého průměru, humbuk tedy není (scout.json, štítky etf 2, hack 1). Titulky: „Ethereum posts largest weekly gain since May 2024“ (Moomoo, 31. 12.), proti tomu varování před kvantovým rizikem podpisů validátorů (unchainedcrypto, 31. 12.) a před riziky ~$500 mil. v privacy pools (Coinpedia, Crypto News, 31. 12.).
- 🏦 Makro a ekonomická politika: ↑ 31 · → 32 · ↓ 37 (střední). FedWatch dává 83,8 % na zvýšení 27. 1. 2027 (Coinpaper, 21. 12.). Podle zápisu z FOMC úředníci počítají s dalším zvyšováním v roce 2027 (The Economic Times, Livemint, 31. 12.). US10Y je 5,06 %, DXY 107,12 nad MA50, QQQ pod MA50 a VIX za 5 dní +14,5 % (17,95). Korelace s QQQ za 30 dní je 0,46. Zdroj: macro, events.
- 🌍 Geopolitika a události: ↑ 32 · → 32 · ↓ 36 (nízká). Nová cla na měď (NBC News, London South East, 31. 12.) a obavy z války s Íránem zvedají ropu (Israel Hayom, Investing.com, 31. 12.). Trump podepsal zákon, který zakazuje sázky na válku a smrt na predikčních trzích (Cointelegraph, BitKE, 30.–31. 12.). 🧊 Křehkost K +0,57 (křehký): špatné zprávy se dotahují (+1,07), dobré se smažou (−0,79). Kalendář ForexFactory se nenačetl (HTTPError).
- ⛓️ On-chain: ↑ 35 · → 32 · ↓ 33 (nízká). Stablecoiny jsou za 7 dní +0,15 % a za 30 dní −0,27 % ($278,6 mld., DefiLlama). TVL Etherea je $33,5 mld.: za 7 dní +2,8 %, za 30 dní −7,4 %. Titulek „Ethereum ETF outflows fell 85% in December but BlackRock accounted for the entire improvement“ (CryptoSlate, 30. 12., viděn jen titulek ve scout.json, stránka se nenačetla). Odtoky se tedy zmenšily, ale nezmizely.
- 📜 Historie (základ): ↑ 34,9 · → 32,2 · ↓ 32,9 (n = 3 279; 7 dní: 31,6 / 38,9 / 29,5, n = 3 302).

Vyřazené vrstvy: technika, tradeři, sentiment, makro, geopolitika, on-chain i historie. Všechny mají verdikt ❌ „zatím nepřidává“ (n = 32). Celek je proto `final = historie`.

## Scénáře 30 dní
1. Býčí průraz (32 %): $1 757 – $2 184. Spouští ho denní close nad $1 719 (maximum minulého týdne) a nad EMA50 1D $1 665, k tomu pokračující přítoky do ETF. Zneplatní ho close pod $1 546 (VAL 7d).
2. Pokračování v pásmu (32 %): $1 447 – $1 757. Cena drží rozpětí minulého týdne $1 447–1 719 a FOMC 27. 1. nepřinese překvapení. Zneplatní ho close mimo pásmo.
3. Medvědí pokles (26 %): $1 266 – $1 447. Spouští ho ztráta $1 447, jestřábí FOMC 27. 1. 2027, US10Y nad 5 % a silný dolar. Zneplatní ho návrat nad $1 601 (VAH 7d).
4. Šok (10 %): $1 000 – $1 266. Spouští ho eskalace kolem Íránu, velký hack nebo kaskáda likvidací pod 52týdenním minimem $1 246. Zneplatní ho rychlý návrat nad $1 447.

Pásma vycházejí ze sekce `scenarios` (4 týdny: 10. percentil $1 266, 90. percentil $2 184) a z prahů podkladu.

## Klíčová data a události v horizontu
- 1. 1. 2027 08:00 UTC expirace opcí na Deribitu, max pain $1 540 (datový list).
- 18. 1. 2027 začínají platit stablecoinová pravidla New Yorku sladěná s GENIUS Act (FinanceFeeds, 31. 12.).
- 27. 1. 2027 FOMC, FedWatch 83,8 % na zvýšení (Coinpaper, 21. 12.).
- Data CPI a NFP v lednu jsem neověřil, protože kalendář se nenačetl.

## Spolehlivost
Všech 7 vrstev má po 32 vyhodnoceních verdikt ❌. Brier je 0,594–0,653 a skill proti základu od −0,082 (technika) po +0,015 (geopolitika), což je pod hranicí +0,02. Proto celek = historický základ. Celkový verdikt není ✅, takže platí strop 0,65 (dodržen).
FAKTA: čísla z datového listu (ranní běh 31. 12.), z podkladu prepare, z logů desku a z Coinpaper (FedWatch). ODHAD: posuny vrstev o ±2–6 p. b. od základu a pravděpodobnosti scénářů.
Nejde o finanční poradenství.
