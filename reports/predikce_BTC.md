# 🔮 BTC – predikce ceny (20. 12. 2026, referenční cena $45 703)

Celkově 7 dní: ↑ 35 % · → 38,5 % · ↓ 26,5 %   (růst = nad $48 098, pokles = pod $43 427)
Celkově 30 dní: ↑ 36,4 % · → 35 % · ↓ 28,6 %   (růst = nad $50 801, pokles = pod $41 117)
Kam se přiklání většina: převládá strach. Fear & Greed je 12 (Extreme Fear, před týdnem 7, průměr za 30 dní 9,4; alternative.me přes datový list). Puty jsou dražší (skew 25d +8,5, Deribit), ale méně než před dnem, kdy byl skew +14,2. Longy přeplněné nejsou: funding na Hyperliquid je +7,5 % p.a. Predikční trhy čekají spíš pásmo. BTC nad $50 000 k 22. 12. má Polymarket i Kalshi kolem 10 %, nad $46 000 asi 60 % a $60 000 do 31. 12. 4 % (Polymarket) a 5 % (Kalshi) ([coinstats.app](https://coinstats.app/prediction-markets/odds/crypto/pm-will-bitcoin-reach-60000-by-december-31-2026-from-december-9/)). Stránka uvádí jen čas aktualizace (06:39 UTC), ne datum.

> **K výkladu:** predikce se hodnotí proti referenční ceně z podkladu, což je close 18. 12. ve výši $45 703 (svíčky ze zálohy predict_input). **Datový list je z 19. 12. ráno (běh GitHub Actions v 11:00 UTC)**, protože živá data v sandboxu nejdou. Cena od reference vzrostla:
> - 1H close v datovém listu: $47 161,
> - radar vyprávění 19. 12. ve 23:18 UTC: $47 169,
> - Lovec talentů 20. 12. v 05:21 UTC: $46 352.
>
> Výchozí bod je tedy asi o 1,5–3 % nad referencí, ale pod hranicí růstu pro 7 dní ($48 098). Volatilitu beru jako kompromis: realizovaná je ~83 % p.a., implikovaná 30d 63,9 %, takže počítám ~3,8 % denně. Z ní a ze startu ~$46 500 vychází kotva 7d ↑ 37 / → 38 / ↓ 25 a 30d ↑ 34 / → 39 / ↓ 28. Vrstvy se od kotvy dál odchylují podle vlastních faktů.

## Podle vrstev (30 dní)
- 📈 **Indikátory: ↑ 36 · → 36 · ↓ 28** (7d 38/37/25, jistota střední). Denní trend je klesající (LH+LL). Cena je na 1D 34,4 % pod EMA200, týden je pod EMA21 a ta za 4 týdny klesla o 9,4 %. Pozice v 52týdenním rozpětí je 8,5 %. Proti tomu je trh přeprodaný (RSI 1D 33,3, týdenní 27,9) a krátkodobě roste: 4H má HH+HL, RSI 1H je 67 a cena je nad VAH 7denního profilu ($46 236). Nad cenou leží pooly $47 851–48 157 a ask zeď $48 378, pod ní pooly $46 409 a $45 095 a bid zeď $45 931. Zdroj: datový list, sekce structure, levels, orderbook a scenarios.
- 👥 **Tradeři a deriváty: ↑ 35 · → 37 · ↓ 28** (7d 36/39/25, jistota nízká). Funding +7,5 % p.a. (průměr 7 dní +6,7 %) je neutrální. Put/call OI je 0,79, implikovaný pohyb za 7 dní ±8,84 % a DVOL 67,1 (−5,4 za týden). Predikční trhy dávají malou šanci na velký růst do konce roku (viz výše). Order flow za 24 h má odhadovanou deltu +19,5 % objemu, ale objem je jen 0,47× sedmidenního průměru, takže růst stojí na slabém objemu. Long/short napříč burzami (CoinGlass) jsem neověřil.
- 💬 **Sentiment a o čem se mluví: ↑ 37 · → 35 · ↓ 28** (7d 37/38/25, jistota nízká).
  - Nálada: F&G 12 a 🌡️ nálada 17 (silně medvědí, 19. 12., research/mood_log.jsonl) jsou kontrariánský kontext. Titulek PrimeXBT z 19. 12. uvádí, že skončila rekordní 14denní série strachu.
  - 📡 Radar 17.–20. 12.: zdroje s n ≥ 10 a úspěšností nad 55 % se kloní spíš k medvědímu výkladu. Medvědí titulky měly The Block 3× (úspěšnost 57 %), @wublockchainenglish 1× (68 %) a Decrypt 1×. Býčí měly @WatcherGuru 1× (92 %, n30 = 26) a @glassnode 2:1 býčí. Převahu býčích titulků (24:9) dodávají „Analytici (Google News)“ s úspěšností 49 %, proto jim nedávám váhu.
  - Zmínky BTC v médiích jsou pod normálem, poměr 0,51 (research/scout.json).
  - Celkově se vlivy ruší.
- 🏦 **Makro a ekonomická politika: ↑ 33 · → 36 · ↓ 31** (7d 37/38/25, jistota střední).
  - Fed: sazby jsou po zvýšení 4,00–4,25 % a Williams (NY Fed) 15. 12. signalizoval další zvyšování v roce 2027 ([Crypto Briefing](https://cryptobriefing.com/feds-williams-signals-more-rate-hikes-in-2027/)). Polymarket tabulka k FOMC 28. 1. 2027 má hlavní výsledek 82,5 %, ale bez popisku. Podle článku je snížení sazeb nepravděpodobné.
  - ECB zvýšila sazby (titulek Cointelegraph 17. 12. v datovém listu).
  - Trhy: US10Y je 4,98 % a DXY 106,3 nad MA50. Bloomberg 19. 12. píše, že BTC je těžko prodejný proti bezrizikovým 5 %.
  - Krátkodobě je trh v režimu risk-on: QQQ +5,8 % za 5 dní, VIX 17,4 (−25 % za 5 dní), korelace BTC–QQQ 0,47.
  - V horizontu 30 dní vychází NFP 8. 1. a CPI 13. 1. 2027 ([BLS](https://www.bls.gov/schedule/2027/01_sched_list.htm)).
  - Na 30 dní to dává mírný příklon dolů.
- 🌍 **Geopolitika a události: ↑ 33 · → 36 · ↓ 31** (7d 35/38/27, jistota nízká).
  - 🧊 Křehkost K je +0,39 (křehký, před týdnem +0,35): špatné zprávy se dotahují (+0,58), dobré se smazávají (−0,69). Stávající odraz tak může vyprchat.
  - Sankce: 22. balík sankcí EU odřízl kyrgyzský kryptosektor a zakázal KuCoin. Píšou o tom CoinDesk 17. 12., Cryptonews 19. 12. a The Block 17. 12. a Binance omezila transakce s KuCoin (Cointelegraph 18. 12.).
  - Válka s Íránem a zpřísnění ropných sankcí USA: Investing.com 19. 12. a EnergyNow 17. 12. Obojí jsou titulky v datovém listu.
  - Kalendář na příští týden se nenačetl (HTTPError).
- ⛓️ **On-chain a toky: ↑ 32 · → 36 · ↓ 32** (7d 34/38/28, jistota střední).
  - ETF: spot BTC ETF měly 10.–16. 12. pět sessions odtoků, celkem asi −$1,06 mld., z toho 16. 12. −$281,6 mil. ([FinanceFeeds/Farside](https://financefeeds.com/crypto-etfs-record-291-million-in-outflows-as-bitcoin-funds-lose-over-1-billion-in-five-sessions/)). Za prosinec do 15. 12. odteklo ~−$1,35 mld. ([CryptoSlate](https://cryptoslate.com/blackrock-and-fidelity-wipe-out-nearly-all-of-bitcoin-etfs-809-million-rebound/)) a za 30 dní do poloviny prosince ~−$5,49 mld. ([Crypto Briefing](https://cryptobriefing.com/bitcoin-ether-etf-outflows-2026-recovery/)). Toky z 17.–18. 12. jsem neověřil.
  - Stablecoiny: oběh $278,8 mld., za 7 dní −0,75 % a za 30 dní −1,98 % (DefiLlama).
  - Síť BTC: hashrate 966,5 EH/s (+1 % za 30 dní), poplatky 1 sat/vB a transakce −4 % za 30 dní, tedy nízká aktivita.
- 📜 **Historie (základ): ↑ 38,6 · → 33,9 · ↓ 27,6** (7d 33,6/39,2/27,2). Jde o `base_rates` z podkladu (n = 3 589 a 3 612), převzaté beze změny.

**Výpočet celku:** vážený průměr AI vrstev (jistota střední = váha 2, nízká = 1) je 7d 36,2/37,9/25,9 a 30d 34,1/36,0/29,9. Celek = 0,5 × historie + 0,5 × průměr vrstev. Žádnou vrstvu jsem nevyřadil, protože `layer_track_record` je prázdný.

## Scénáře 30 dní
1. **Býčí průraz (36 %): $50 800 – $68 000.**
   - Spouštěč: denní close nad $48 100–48 400 (pooly a ask zeď), pak nad $51 118 (high týdne do 13. 12.) a návrat přítoků do ETF.
   - Zneplatní: denní close pod $43 400.
2. **Pokračování v pásmu (35 %): $41 117 – $50 800.**
   - Spouštěč: sváteční nízká likvidita a čtvrtletní expirace opcí 25. 12.
   - Zneplatní: close mimo pásmo.
3. **Medvědí pokračování (22 %): $34 135 – $41 117.**
   - Spouštěč: další odtoky z ETF, průraz 52týdenního minima $40 864 a jestřábí CPI 13. 1.
   - Zneplatní: návrat nad $45 000.
4. **Šok (7 %): $25 000 – $34 135.**
   - Spouštěč: kaskáda likvidací pod $40 000, bezpečnostní nebo kvantová panika, případně eskalace kolem Íránu či sankcí při křehkém trhu.
   - Zneplatní: udržení zóny $40 000–40 900.

Hranice $34 135 a $68 000 vycházejí z 10. a 90. percentilu pásma na 4 týdny (datový list, sekce scenarios). Spodní hranici šoku $25 000 jsem odhadl.

## Klíčová data a události v horizontu
- **25. 12. v 08:00 UTC:** čtvrtletní expirace opcí BTC/ETH na Deribitu (datový list). Max pain nejbližší expirace 20. 12. byl $45 000.
- **Vánoce a Nový rok:** nízká likvidita a CME zavřená. Historicky se do 5 dní zaplnilo 81 % CME gapů (n = 69, sekce sessions).
- **8. 1. 2027:** NFP za prosinec. **13. 1. 2027:** CPI za prosinec ([BLS](https://www.bls.gov/schedule/2027/01_sched_list.htm)).
- **FOMC 27.–28. 1. 2027:** je za 30denním horizontem, ale očekávání dalšího zvýšení sazeb působí už teď.

## Spolehlivost
`layer_track_record` je zatím prázdný, takže dat je málo a žádná vrstva nemá verdikt. Proto platí strop 0,65 a historie má váhu 0,5.

**FAKTA** (se zdrojem): prahy, indikátory, funding, opce, F&G, toky ETF, sazby Fedu, data BLS, křehkost a kurzy predikčních trhů (u nich chybí datum aktualizace).

**ODHAD**: všechny pravděpodobnosti, kotva z volatility a pásma scénářů.

Datový list je z 19. 12. ráno. Novější cena (~$46 350, 20. 12. v 05:21 UTC) je z interního logu Lovce talentů, ne přímo z burzy.

Nejde o finanční poradenství.
