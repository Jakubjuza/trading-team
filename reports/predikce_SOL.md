# 🔮 SOL – predikce ceny (20. 12. 2026, cena $57,69)

Celkově 7 dní: ↑ 33 % · → 35 % · ↓ 32 %   (růst = nad $60,67, pokles = pod $54,86; práh ±5,16 %)
Celkově 30 dní: ↑ 36 % · → 31 % · ↓ 33 %   (růst = nad $64,02, pokles = pod $51,99; práh ±10,97 %)
Kam se přiklání většina: nejasně. Funding SOL na Hyperliquid je +11 % p.a. (7denní průměr 6,2 %), longy tedy platí, ale trh nepřeplňují (datový list). Sociální sentiment na OKX ukazuje 56 % býčích (tradingnews.com, 14. 12.). Proti tomu stojí Fear & Greed 12, tedy Extreme Fear (alternative.me), a 3 týdny odlivů ze SOL ETF.

> Cena a prahy jsou z podkladu: denní svíčky ze zálohy, poslední close 18. 12. 2026. Datový list je z ranního běhu GitHub Actions **19. 12. 2026 v 11:00 UTC**. Živá data v sandboxu nebyla dostupná. Od té doby se cena hýbala: datový list ukazuje $59,90 (1H), research/scout.json večer 19. 12. $59,15.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 34 % · → 32 % · ↓ 34 %. Denní struktura klesá (LH+LL), cena je 34 % pod EMA200 a RSI(1D) je 37,6. Týden je pod EMA21 (sklon −10 % za 4 týdny) a cena leží na 4,6 % 52týdenního rozpětí. Proti tomu stojí krátkodobý odraz na 4H (HH+HL, RSI 67,7) a delta za 24 h +22,8 % objemu (datový list). Podle `scenarios` se směr odvozený z režimu v testu nepotvrdil, proto je posun jen malý.
- 👥 Tradeři a deriváty: ↑ 38 % · → 31 % · ↓ 32 % (= základ). Funding +11 % p.a. ani přeplnění, ani panika. OI na Hyperliquid je 284 mil. USD, ale jen jako snímek bez historie. Premium −0,02 %. Opce na SOL na Deribitu nejsou. Kalshi trh na SOL měl na stránce nekonzistentní kurzy, takže jsem ho nepoužil. Jasná asymetrie tu není.
- 💬 Sentiment a o čem se mluví: ↑ 41 % · → 29 % · ↓ 30 %. Fear & Greed je 12, 30denní průměr 9,4 a před týdnem byl 7 (alternative.me). 🌡️ Nálada je 17, „silně medvědí“, ale stoupá z 11 (17. 12.). Média: ratio zmínek SOL je 1,4, takže SOL není „hot“ (scout.json). Titulky 19. 12. psaly „Solana Breaks Above $60 as Futures OI Rises by $114M“ (Kriptofoni) a „Solana lost market share…“ (CryptoSlate). Extrémní strach beru jako slabý kontrariánský argument.
- 🏦 Makro a ekonomická politika: ↑ 35 % · → 30 % · ↓ 35 %. Fed zvedl 9. 12. sazby na 4,00–4,25 % a projekce počítají se dvěma dalšími zvýšeními v roce 2027 (tradingnews.com, 10. 12.). DXY je 106,3 nad MA50 a US10Y 4,98 %. Proti tomu VIX spadl na 17,4 (−25 % za 5 dní) a QQQ přidal +5,8 % za 5 dní při korelaci SOL–QQQ 0,6 (datový list).
- 🌍 Geopolitika a události: ↑ 34 % · → 30 % · ↓ 36 %. 🧊 Křehkost K = +0,39 („křehký“): špatné zprávy se dotahují (+0,58), dobré se smažou (−0,69). V titulcích jsou válka s Íránem a sankce na ropu (Investing.com, 19. 12.) a 22. balík sankcí EU, který zahrnuje zákaz KuCoinu (Cryptonews, 19. 12.).
- ⛓️ On-chain a toky: ↑ 31 % · → 31 % · ↓ 38 %. Stablecoiny klesly za 30 dní o 1,98 % na 278,8 mld. USD a TVL Solany o 14,5 % na 4,07 mld. USD (DefiLlama v datovém listu). SOL ETF mají za 30 dní odliv −122,7 mil. USD a týden 7.–11. 12. byl třetím týdnem odlivů za sebou. Forward Industries odvedla 9. 12. ze stakingu ~2,44 mil. SOL a přesunula je na FalconX a Fireblocks (tradingnews.com, 14. 12.).
- 📜 Historie (základ): ↑ 37,8 % · → 30,6 % · ↓ 31,7 % (n = 2384 oken při stejné volatilitě).

Vyřazené vrstvy: žádné. `layer_track_record` je zatím prázdný.
Výpočet: final = 0,5 × historie + 0,5 × vážený průměr vrstev. Všechny vrstvy mají váhu 1 (nízká jistota), on-chain váhu 2 (střední).

## Scénáře 30 dní
1. Býčí průraz (33 %): $64–$86. Spouštěč: denní close nad $63,23 (high minulého týdne) a $65 a návrat přítoků do ETF. Zneplatní ho close pod $57.
2. Pokračování v pásmu (34 %): $52–$64. Spouštěč: svátky s nízkou likviditou, expirace Deribit 25. 12. bez šoku, NFP a CPI bez překvapení. Zneplatní ho close mimo pásmo.
3. Medvědí (23 %): $45–$52. Spouštěč: ztráta 52týdenního dna $53,33 a tříletého dna $52,10 (tradingnews.com), další odlivy z ETF nebo prodeje Forward Industries, horké CPI. Zneplatní ho návrat nad $60.
4. Šok (10 %): $36–$45. Spouštěč: BTC pod prosincové dno ~$40,8 tis., kaskáda likvidací nebo geopolitická eskalace v křehkém trhu. Zneplatní ho BTC zpět nad $48 tis.

Pásma se opírají o `scenarios` (4 týdny: 10. percentil $42,96, 90. percentil $86,23) a o prahy z podkladu.

## Klíčová data a události v horizontu
- pá 25. 12. 08:00 UTC: čtvrtletní expirace opcí BTC/ETH na Deribitu (datový list)
- pá 8. 1. 2027 14:30 SEČ: US zaměstnanost za prosinec (bls.gov)
- st 13. 1. 2027 14:30 SEČ: US CPI za prosinec (bls.gov)
- FOMC 27. 1. 2027 leží mimo 30denní horizont (thriveinmarkets.com)
- Solana: snížení emise (dezinflace 15 % → 30 % ročně) dosáhlo nejdřívějšího data aktivace 14. 12. (tradingnews.com). Kvantově odolná finalita bloků je cílená na Q1 2027 (Cointelegraph, 17. 12.).
- Kalendář ForexFactory na příští týden se nenačetl (chyba v datovém listu).

## Spolehlivost
Zatím málo dat: `layer_track_record` je prázdný a žádná vrstva ani celek ještě nemají verdikt. Proto platí strop 0,65 a historie má váhu 0,5.
FAKTA: všechna čísla výše pocházejí z datového listu (19. 12. 11:00 UTC), z logů desku nebo z uvedených URL.
ODHAD: pravděpodobnosti vrstev a scénářů. Odchylky od základu jsou malé (±2–7 p. b.), protože fakta jdou proti sobě: krátkodobý odraz a extrémní strach na jedné straně, sestupný trend, odlivy a jestřábí Fed na druhé.
Nejde o finanční poradenství.

Zdroje: [tradingnews 14. 12.](https://www.tradingnews.com/news/solana-sol-usd-holds-5732-as-issuance-cut-goes-live-and-etfs-shed-14-8m-reclaiming-60-opens-65-usd) · [tradingnews 10. 12.](https://www.tradingnews.com/news/solana-sol-usd-holds-59-75-after-14-percent-rebound-from-52-10-quantum-roadmap-and-63-break-put-65-usd-in-play) · [BLS leden 2027](https://www.bls.gov/schedule/2027/01_sched_list.htm) · [FOMC 2027](https://thriveinmarkets.com/calendar/dates/fomc-2027/)
