# 🔮 XRP – predikce ceny (29. 12. 2026, cena $0.7722)

> Referenční cena $0.7722 je denní close 28. 12. z podkladu (svíčky ze zálohy predict_input). Vyhodnocení (research/predictions.py) měří od téhož close, takže prahy níže platí přímo.
> Datový list je **z ranního běhu GitHub Actions** (29. 12. 2026, 13:59 UTC). Podle něj byla cena v tu chvíli **$0.7542** (1H close), tedy asi −2,3 % pod referencí. K prahu poklesu na 7 dní ($0.7382) chybí jen asi −2,1 %, k prahu růstu ($0.8078) je to +7,1 %.

Celkově 7 dní: ↑ 25 % · → 42 % · ↓ 34 %   (růst = nad $0.8078, pokles = pod $0.7382; práh ±4,6 %)
Celkově 30 dní: ↑ 25 % · → 38 % · ↓ 37 %   (růst = nad $0.8476, pokles = pod $0.7035; práh ±9,77 %)
Kam se přiklání většina: mírně dolů, bez extrému.
- Polymarket „What price will XRP hit in 2026“ dává 18 % na dip k $0.70 do 31. 12. a 2 % na $1.00. Trh je tenký, objem na $0.70 je jen $3,76K ([cryptorank.io](https://cryptorank.io/prediction-markets/what-price-will-xrp-hit-before-2027), uložená kopie 28. 12. 14:11 UTC).
- CME FedWatch ukazoval 73,5 % na zvýšení sazeb v lednu 2027 ([regardsofwallstreet.com](https://www.regardsofwallstreet.com/news/fomc-minutes-december-30-2026-what-time-january-hike) s odkazem na InvestmentNews). Pozor, údaj je z 9. 12., novější číslo jsem neověřil.
- Funding na Hyperliquid je +8 % p.a. a 7denní průměr +2,2 %, takže longy nejsou přeplněné (datový list).

## Podle vrstev (30 dní; v závorce 7 dní)
- 📈 Indikátory: ↑ 23 · → 37 · ↓ 40 (7d 21/39/40), jistota střední.
  - Týden je pod EMA21 (sklon −11,4 % za 4 týdny), týdenní RSI 31,8, měsíc je pod SMA10 a pozice v 52týdenním pásmu jen 5,1 %.
  - Na 4H je struktura LH+LL a cena sedí u spodku 20barového pásma (4,5 %), RSI 34.
  - Denní swingy jsou ale HH+HL a denní RSI 41,6.
  - Delta za 24 h vyšla +23,6 % objemu (odhad ze svíček).
  - Pod cenou je jediný likviditní pool $0.7489, pak low minulého týdne $0.7357 (datový list).
  - Pozor: tato vrstva má zatím nejhorší skill (−0,108 při n = 16).
- 👥 Tradeři a deriváty: ↑ 25 · → 38 · ↓ 37 (7d 24/42/34), jistota nízká.
  - Funding je neutrální (+8 % p.a., 7d +2,2 %), premium −0,06 % a OI na Hyperliquid $63,2M (jen snímek).
  - Order book je mírně na straně bidů: imbalance +0,08 do 0,5 % a zdi $0.7476–0.7481 za ~$0,47M.
  - Polymarket dává 18 % na $0.70 do 31. 12.
  - Opce pro XRP nejsou (Deribit má jen BTC a ETH).
  - Novější data o likvidacích a long/short ratio jsem neověřil, poslední, která jsem viděl, jsou z 22. 12. (94 % likvidací byly longy, [crypto.news](https://crypto.news/xrp-slips-below-0-75-as-long-futures-positions-take-the-brunt/)).
- 💬 Sentiment a o čem se mluví: ↑ 27 · → 38 · ↓ 35 (7d 25/42/33), jistota nízká.
  - Fear & Greed je 12 (Extreme Fear, 30denní průměr 10). Je to kontrariánský kontext, mírně pro odraz na 30 dní.
  - 🌡️ Nálada je 26, pásmo medvědí (29. 12.).
  - 📡 Radar ráno ukazuje smíšená až medvědí vyprávění o BTC (Cowen „three-bear market“, Cointelegraph „record outflows“).
  - Zdroje s n ≥ 10 a úspěšností > 55 %, například WatcherGuru, CoinDesk a Telegram @cointelegraph, nemají k XRP nic specifického.
  - Zmínek XRP v médiích je 0,65× průměru, takže bez hype (scout.json). Titulky k XRP jsou převážně neutrální.
- 🏦 Makro a ekonomická politika: ↑ 24 · → 37 · ↓ 39 (7d 24/42/34), jistota nízká.
  - Fed 9. 12. zvýšil sazby na 4,00–4,25 %. Zápis FOMC vyjde ve **středu 30. 12. ve 14:00 ET** (regardsofwallstreet.com).
  - US10Y je 5,06 % (+1,1 % za 5 d) a DXY 106,4, obojí nad MA50 (datový list). Titulek Bloombergu z 29. 12.: „Treasuries Fall as Attack on Cuba Fuels Fiscal, Inflation Fears“.
  - Proti tomu VIX 15,8 a QQQ nad MA50. Korelace XRP s QQQ za 30 d je 0,42.
- 🌍 Geopolitika a události: ↑ 25 · → 38 · ↓ 37 (7d 24/41/35), jistota nízká.
  - Napětí kolem úderu USA na Kubu dokládají dva zdroje z 29. 12. (titulky AFR a Bloomberg v datovém listu).
  - Eskalaci obchodní války USA–Čína má jen jeden titulek (Livemint), proto ji nevážím.
  - 🧊 Křehkost K +0,57 („křehký“, před týdnem +0,61): špatné zprávy se dotahují (+1,07), dobré se mažou (−0,79).
  - Kalendář ForexFactory v datovém listu chybí (HTTPError).
- ⛓️ On-chain: ↑ 24 · → 38 · ↓ 38 (7d 25/42/33), jistota nízká.
  - Spotová XRP ETF měla v prosinci rekordní čistý odliv −$36,12M (do 18. 12.). Poslední kladná seance byla 3. 12. ([beincrypto.com](https://beincrypto.com/xrp-etf-outflows-price-rebound/), [tradingnews.com](https://www.tradingnews.com/news/bitwise-xrp-etf-slips-to-8-34-as-xrp-loses-0-75-9-71-usd-upside-target-needs-a-0-87-token)).
  - CryptoSlate 28. 12. píše, že na Bitwise připadlo 99 % XRP přidaného do ETF o vánočním týdnu (titulek ve scout.json). Číslo jsem neověřil.
  - Stablecoiny jsou ploché (−0,04 % za 7 d, −0,7 % za 30 d) a TVL XRPL $0,02 mld. klesl za 30 d o −18 % (DefiLlama, datový list).
- 📜 Historie (základ): ↑ 25,8 · → 38,4 · ↓ 35,8 (7d 26,0/42,2/31,7). Je to n = 3277, resp. 3300 dní při stejné volatilitě, beze změny z podkladu.

Vyřazené vrstvy: žádné, všechny mají 🧪 málo dat (16/30). `final` = 0,5 × historie + 0,5 × vážený průměr vrstev (technika váha 2, ostatní 1). Strop 0,65 nebyl potřeba.

## Scénáře 30 dní (cena k ~28. 1. 2027)
1. Býčí průraz (24 %): $0.848 – $1.05
   - Spouštěč: denní close nad $0.80 / POC $0.8045 a pak nad high minulého týdne $0.8323. Pomohl by mírnější zápis FOMC 30. 12. a úleva z extrémního strachu.
   - Zneplatní: denní close pod $0.7357.
2. Pokračování v pásmu (38 %): $0.704 – $0.847
   - Spouštěč: zápis FOMC i NFP 8. 1. bez překvapení, ETF toky kolem nuly.
   - Zneplatní: close mimo pásmo.
3. Medvědí pokračování (30 %): $0.616 – $0.703
   - Spouštěč: close pod $0.7357 a prosincovým low $0.7153 (tradingnews.com), jestřábí zápis, silné NFP 8. 1. nebo CPI 13. 1., další odliv z ETF.
   - Zneplatní: denní close nad $0.80.
4. Šok (8 %): $0.50 – $0.616
   - Spouštěč: zvýšení sazeb 27. 1. spolu s geopolitickou eskalací (Kuba/Írán) nebo celotržní kapitulace pod 10. percentil 4týdenního pásma ($0.616).
   - Zneplatní: cena drží $0.70.

## Klíčová data a události v horizontu
- **30. 12. 2026, 14:00 ET**: zápis FOMC z 8.–9. 12.
- **31. 12. 2026**: vyhodnocení Polymarket trhu „XRP 2026“.
- **8. 1. 2027, 8:30 ET**: NFP za prosinec.
- **13. 1. 2027, 8:30 ET**: CPI za prosinec (regardsofwallstreet.com).
- **26.–27. 1. 2027**: FOMC. Rozhodnutí padne těsně před koncem 30denního horizontu.
- CME gap −2,6 % ($0.818 → $0.797) zatím není zavřený. Historicky se do 5 dní zavřelo 74 % gapů, náhodná úroveň 67 % (datový list, sessions).

## Spolehlivost
Úspěšnost vrstev z layer_track_record (n = 16 z 30, vše 🧪):
- Skill proti základu: technika −0,108, tradeři −0,046, sentiment +0,006, makro +0,014, geopolitika +0,034, on-chain +0,028.
- Zatím tedy málo dat a technika s deriváty spíš ubírají přesnost. Proto se odhad drží blízko historie.

FAKTA (se zdrojem):
- ceny, indikátory, funding, F&G, ETF odliv, Polymarket 18 %, FedWatch 73,5 % (z 9. 12.) a data událostí.

ODHAD:
- všechny pravděpodobnosti a scénáře.
- Posun proti základu stojí hlavně na tom, že cena je ráno 29. 12. už −2,3 % pod referencí a v týdenním i měsíčním downtrendu. Proti němu jdou extrémní strach a neutrální funding.

Nejde o finanční poradenství.
