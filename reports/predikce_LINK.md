# 🔮 LINK – predikce ceny (19. 12. 2026, referenční cena $6,952)

Referenční cena pro vyhodnocení je close z 16. 12. 2026 (svíčky ze zálohy, živá burzovní data v sandboxu nešla). Datový list je z ranního běhu GitHub Actions **18. 12. 2026 ~06:46 UTC**, kdy LINK stál na **$7,563** (1H close). V research/scout.json z 19. 12. LINK chybí, novější cenu tedy nemáme.

Celkově 7 dní: ↑ 37 % · → 34 % · ↓ 29 %   (růst = nad $7,235, pokles = pod $6,680)
Celkově 30 dní: ↑ 35 % · → 34 % · ↓ 31 %   (růst = nad $7,551, pokles = pod $6,400)

Kam se přiklání většina: trh se bojí. Fear & Greed je 10 (Extreme Fear, alternative.me, 18. 12.) a index nálady desku 15 (silně medvědí). Funding na Hyperliquid je +11 % p.a., longy tedy nejsou přeplněné. Polymarket „Chainlink dip to $6 by Dec 31, 2026“ dává 28 %, za 24 h −8 p. b. (orrery.me, kurz bez časové značky). Na lednové zvýšení sazeb Fedu sází trh 74,5 % (cryptobriefing.com, 12. 12.; tabulka v článku ale uvádí jiná čísla).

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 46 % · → 30 % · ↓ 24 %. 18. 12. byla cena $7,56, tedy +8,8 % nad referencí a těsně nad hranicí růstu $7,55. 4H RSI 61, cena v 88 % 20denního rozpětí. Denní trend je ale klesající (LH+LL, RSI 40, pod EMA20 1D $7,71, pod EMA200 o −27 %). Týden leží pod EMA21, která za 4 týdny klesla o 8 %, a cena je jen 0,4 % nad 52týdenním minimem $6,91 (datový list, structure/scenarios).
- 👥 Tradeři a deriváty: ↑ 38 % · → 33 % · ↓ 29 %. Funding +11 % p.a. (7 dní +8,5 %) je neutrální, OI $28,4 mil. máme jen jako snímek. Order book má převahu nabídek (imbalance +0,34 v pásmu 1 %), jde ale o jednu burzu. Opce na LINK nejsou. Kurz Polymarketu 28 % na pokles k $6 do konce roku drží riziko poklesu živé.
- 💬 Sentiment a o čem se mluví: ↑ 36 % · → 34 % · ↓ 30 %. Extrémní strach trvá (průměr 30 dní 9,3), na kontrariánský obrat je to málo. Radar vyprávění 15.–19. 12. má 49 medvědích a 32 býčích záznamů. Zprávy k LINK jsou převážně pozitivní: Ondo Perps používá Chainlink Data Streams, AWS postavil referenční architekturu pro tokenizovaná aktiva na Chainlinku, Curve posiluje oracle zabezpečení (titulky 17. 12., datový list events.news).
- 🏦 Makro a ekonomická politika: ↑ 32 % · → 34 % · ↓ 34 %. Fed zvýšil sazby na 4,00–4,25 % a naznačil další zvýšení v roce 2027 (cryptobriefing.com, 12. 12.). ECB zvedla sazby 17. 12. (titulek v datovém listu). US10Y je na 4,97 %, DXY nad MA50. Proti tomu stojí krátkodobý návrat k riziku: VIX 20,4 (−22 % za 5 dní), QQQ +4,45 % za den, korelace LINK–QQQ 0,66.
- 🌍 Geopolitika a události: ↑ 31 % · → 35 % · ↓ 34 %. Trh je křehký (K +0,39, před týdnem +0,35): špatné zprávy se dotahují (+0,58), dobré se smažou (−0,68). V titulcích je válka s Íránem (zmíněná u rozhodnutí ECB) a nový sankční balík EU proti Rusku, který zasahuje i krypto. Kalendář na příští týden se nenačetl (HTTPError) a čeká se sváteční nízká likvidita.
- ⛓️ On-chain: ↑ 31 % · → 35 % · ↓ 34 %. Stablecoiny za 30 dní −1,89 % ($280 mld., DefiLlama), kapitál tedy spíš odtéká. Ke spotovému ETF na LINK (Grayscale GLNK) píše coinstats.app (5. 12.), že očekávaná poptávka „nikdy nepřišla“ a aktiva zůstala ve stovkách milionů USD. Konkrétní toky ETF za prosinec chybí.
- 📜 Historie (základ): ↑ 34,4 % · → 35,2 % · ↓ 30,4 % (n = 3 265, stejná volatilita).

Vrstvy za 7 dní: technika 55/27/18, tradeři 38/34/28, sentiment 37/34/29, makro 36/34/30, geopolitika 32/35/33, on-chain 33/35/32, historie 34/35,1/30,9 (↑/→/↓ v %).

Výpočet celku: final = 0,5 × historie + 0,5 × vážený průměr AI vrstev (technika a makro střední jistota, váha 2; ostatní nízká, váha 1). Žádná vrstva zatím není vyřazená, `layer_track_record` je prázdný.

## Scénáře 30 dní
1. Býčí průraz (33 %): $7,55 – $10,50. Spouštěč: denní close nad EMA20 1D $7,71 a nad maximem minulého týdne $7,75, BTC drží nad $46 000. Zneplatní ho denní close pod POC $7,23.
2. Pokračování v pásmu (34 %): $6,40 – $7,55. Spouštěč: odraz se zastaví u $7,71 a do FOMC 28. 1. 2027 přijde sváteční klid. Zneplatní ho close nad $7,75 nebo pod $6,40.
3. Medvědí pokračování (26 %): $5,42 – $6,40. Spouštěč: ztráta 52týdenního minima $6,91 a VAL $6,79, BTC zpět pod $44 000. Zneplatní ho close zpět nad $7,23.
4. Šok (7 %): $4,50 – $5,42. Spouštěč: výprodej celého trhu (hack, eskalace konfliktu, jestřábí překvapení) v křehkém trhu. Zneplatní ho, když LINK udrží $6,40.

Pásma se opírají o percentily ze sekce `scenarios` (4 týdny: 10 % $5,42, 90 % $9,75; 13 týdnů: 10 % $4,54) a o prahy z podkladu.

## Klíčová data a události v horizontu
- 7denní horizont se vyhodnotí 26. 12., 30denní 18. 1. 2027 (proti $6,952).
- Polymarket „LINK pod $6 do 31. 12.“: 28 %.
- FOMC 28. 1. 2027 je až za 30denním horizontem, sázky na zvýšení se ale budou naceňovat průběžně.
- Svátky a konec roku: nižší likvidita. Kalendář dat na příští týden chybí.

## Spolehlivost
- Pro vrstvy LINK zatím není dost dat: `layer_track_record` je prázdný a celkový verdikt není ✅, proto platí strop 0,65 a váha historie 0,5.
- FAKTA (se zdrojem): cena a ukazatele z datového listu 18. 12. 06:46 UTC; F&G, stablecoiny, funding, křehkost, titulky; Fed 4,00–4,25 % (cryptobriefing 12. 12.); ETF GLNK (coinstats 5. 12.); Polymarket 28 % (orrery, bez data).
- ODHAD: všechny pravděpodobnosti vrstev a scénářů. Hlavní nejistota je, že cenu LINK z 19. 12. neznáme. BTC a ETH ve stejné době rostly (scout 19. 12.: BTC +5,4 % a ETH +9,2 % za 24 h), LINK ale mohl jít jinak.
- Kurz Polymarketu bez časové značky a nekonzistentní pravděpodobnost Fedu mají v odhadu jen malou váhu.

Nejde o finanční poradenství.
