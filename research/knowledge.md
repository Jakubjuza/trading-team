# Znalostní báze desku (mentor)

Spravuje agent **mentor** (`.claude/agents/mentor.md`), týdenní naplánovaná úloha „Mentor – znalosti a hodnocení“.
Desk ji čte před verdiktem spolu s `research/lessons.md` – hlavně sekce ✅ a ❌.

Pravidla:
- každý poznatek = **tvrzení** – zdroj (odkaz) – co z toho plyne pro náš desk – datum zápisu,
- známky: ✅ ověřeno na našich datech (odkaz na report) · 🧪 vnější důkaz, u nás neověřeno · ❌ u nás vyvráceno,
- jen ověřitelné zdroje (odborné studie, data, oficiální dokumenty); blogy a videa jen jako tip k ověření, ne jako důkaz,
- nic se nepoužije jako pravidlo skeneru, dokud to neprojde testem (předem stanovené parametry, IS/OOS, náhodné vstupy,
  náklady) – viz „Hypotézy k testu“,
- max. ~40 poznatků; slučovat podobné, nejslabší mazat.

## ✅ Ověřeno na našich datech

- **Trend na denním grafu má v kryptu výhodu i po nákladech** – donchian_1d OOS +0,18 R, pullback_1d OOS +0,15 R
  (s filtrem paniky), nad náhodnými vstupy – `reports/setup_library.md`, `reports/adaptive.md` – 25. 10. 2026.
  Shoduje se s vnějším důkazem: time-series momentum v kryptu ([Liu & Tsyvinski 2021, RFS](https://ideas.repec.org/a/oup/rfinst/v34y2021i6p2689-2727..html)),
  ve futures napříč trhy ([Moskowitz, Ooi, Pedersen 2012, JFE](https://papers.ssrn.com/abstract=2089463)).
- **Výhoda trendu od roku 2022 slábne** (Ø +0,50 → +0,15 R) – `reports/adaptive.md`; sleduje se „zdravím strategií“.
- **Nevstupovat v panice** (ATR % v horních 20 % roku) zlepšilo OOS obou denních strategií, robustní v 9 sousedních
  nastaveních – `reports/adaptive.md` – 25. 10. 2026. Shoda s vnějším důkazem: propady momenta se shlukují v „panice“
  (po poklesu trhu, při vysoké volatilitě, s prudkými odrazy) – [Daniel & Moskowitz, Momentum Crashes, NBER w20439 / JFE 2016](https://www.nber.org/papers/w20439)
  (akcie a další třídy aktiv, ne krypto; otevřen abstrakt) – 15. 11. 2026. → H14 (shorty po propadu).
- **Carry z fundingu (long spot + short perp) vydělává i v letech, kdy trend ztrácí** – +2 až +8,5 % p.a., propad do
  1,3 %, 2026 v plusu – `reports/carry.md`. Vnější důkaz: crypto carry v průměru > 10 % ročně, poháněné poptávkou po páce
  a omezeným arbitrážním kapitálem ([BIS WP 1087, Schmeling, Schrimpf, Todorov](https://www.bis.org/publications/working-paper-1087-crypto-carry)).
- **Vstup z nižších TF (1D signál → 4H/1H spouštěč) pomáhá hlavně pullbacku** (+0,104 vs. +0,015 R/signál), u Donchianu
  ne; zatím nevýznamné – papírově souběžně – `reports/mtf_entry.md`.
- **Scénáře z vol-normalizovaných výnosů jsou kalibrované** (walk-forward 2022–2026: 81–83 % v pásmu 80 %) –
  `reports/scenarios.md`.

- **Přikupování do vydělávající pozice (pyramiding, P2)** – start 0,5 R, +1 kus za každý +1 ATR (max. 4), stop po přidání
  − 2 ATR, trailing 3 ATR, max. 20 dní: Ø +0,70 vs. +0,33 R, MAR 2,04 vs. 0,89, odložený rok +28,7 vs. +2,4 R, robustní
  v sousedních nastaveních – `reports/pyramid.md` – 25. 10. 2026. Od 25. 10. 2026 běží jako samostatná papírová část 🔺 Pyramida (scanner/pyramid.py) – ověření naživo.

- **Donchian ensemble s cílovou volatilitou** (5 kanálů 10–160 dní, jen long, 40 % vol na minci) – +19 %/rok, Sharpe 1,24,
  IS/OOS 1,42/1,47; s jádrem korelace −0,03, kombinace Sharpe 1,86 – `reports/portfolio_review.md` – 26. 10. 2026.
  Shoda se studií Zarattini, Pagani, Barbon, „Catching Crypto Trends“ ([SFI RP 25-80](https://ideas.repec.org/p/chf/rpseri/rp2580.html);
  Donchian ensemble, kanály 5–360 dní, cílová vol 25 %, rotace top-20 mincí, Sharpe > 1,5 po poplatcích; zdroj jsem otevřel jen
  přes RePEc a shrnutí, ne plný text SSRN) – liší se rozsahem kanálů, cílovou volatilitou a rotací (u nás 10–160 dní, 40 %, jen long
  na pevném seznamu) – 1. 11. 2026. Od 26. 10. 2026 běží jako 🧭 Ensemble (papír + spotové demo).

- **Atlas strategií (41 664 kombinací, 15 rodin, 15M–1D, poplatky MEXC 0,05 %/stranu)** – průrazové longy
  (Bollinger, Keltner, Donchian, průraz s objemem) porážejí náhodu v OOS i HOLDOUT u 32–51 % kombinací (náhodou ~0,25 %);
  návratové strategie u longu pod náhodou; shorty slabé; 15M po poplatcích ztrátové. Předem stanovený výběr splnil
  jen long 12H MACD 19/39/9 (IS +0,78 / OOS +0,65 / HOLDOUT +0,19 R, nezávisle ověřeno) – `reports/strategy_atlas.md` –
  27. 10. 2026. Kandidát na papírové ověření (H10).

## ❌ U nás vyvráceno (neopakovat naslepo)

- **Mean reversion RSI(2) v trendu, denní** – Ø −0,10 R, horší než náhoda – `reports/adaptive.md`.
- **Rotace dual momentum** a **držení nad SMA 200** – propady −72 až −87 %, nestabilní – `reports/adaptive.md`.
- **Filtry BTC režimu, ADX, equity křivky, walk-forward parametrů, týdenního/měsíčního trendu** – nezlepšily OOS nebo
  zhoršily 2026 – `reports/adaptive.md`.
- **Hodinový breakout-retest (brh_1h)** – OOS +0,01 R, vypnuto – `reports/setup_library.md`.
- **Vynechat víkendové vstupy (H3)** u donchian_1d a pullback_1d – OOS lepší o +0,10 / +0,07 R, ale IS horší u obou – `reports/scanner_review_2026-12-24.md` – 24. 12. 2026.
- **Vynechat shorty po propadu BTC ≥ 15 % za 20 dní (H14)** – OOS bez zlepšení, vzorek 6 a 10 obchodů – `reports/scanner_review_2026-12-24.md` – 24. 12. 2026.
- **Ensemble s kanály 5–360 dní (H11)** – OOS Sharpe 1,46 vs. 1,47 – `reports/scanner_review_2026-12-24.md` – 24. 12. 2026.
- **Trendový signál ensemblu přidává nad škálované držení (H20)** – v OOS ne (Sharpe 1,47 vs. 1,46, větší propad), v celém období ano (1,20 vs. 0,74) – `reports/scanner_review_2026-12-24.md` – 24. 12. 2026.
- **Sweep & reclaim na 1H jako vstup pro denní signál (H4)** – −0,03 R/signál proti dnešnímu vstupu, IS záporný –
  `reports/mtf15.md` – 25. 10. 2026.
- **Poziční styl (1W) a intradenní swing (4H)** se stejnými pravidly – OOS −0,11 až −0,29 R, korelace s denními
  strategiemi +0,24 až +0,44 – `reports/styles.md` – 25. 10. 2026.
- **Kronos-small (open-source „foundation model“ pro svíčky) na předpověď další 2H svíčky** – BTC/ETH/SOL 9/2025–11/2026,
  15 543 předpovědí: směr 51,5 % (statisticky nad 50 %, ale hrubá výhoda jen +0,02–0,03 % na obchod), velikost pohybu
  odhadne hůř než „cena se nezmění“ (MAE poměr 1,26); po nákladech 0,30 % −0,27 % na obchod, ani nad náhodou – NEPROJDE –
  `reports/kronos.md` – 6. 11. 2026. Podnět: virální příspěvek (getintoai); model [arXiv 2508.02739](https://arxiv.org/abs/2508.02739).

- **15M vstupy po krachu a prudkém pohybu s těsným stopem a cíli 10–50R** (sloučeno 20. 12. 2026): začínající uptrend po
  panice – 60 vstupů, Ø −0,04 ± 0,42 R ≈ náhoda (`reports/recovery.md`); obrat po ≥ 4 ATR za 4 h – 1 177 pokusů, Ø −0,22 až
  −0,42 R, horší než náhoda, výzva 100 USD → ztráta účtu ve 100 % simulací (`reports/reversal.md`) – 25. 10. 2026.
- **Index křehkosti BTC (reakce na špatné vs. dobré zprávy) jako filtr denních obchodů** – T1 NEPROŠLO: obchody „proti stavu“
  1. pol. +0,19 R, 2. pol. −0,35 R (n = 59), znaménko rozdílu se v polovinách obrací – `reports/fragility.md` – 5. 11. 2026.
  Vnější shoda (20. 12. 2026): u 7 velkých likvidačních kaskád BTC perpů 2022–2025 (vč. 10. 10. 2025) žádná proměnná
  (cena, páka, order flow; rozptyl a autokorelace, 39 nastavení) nedává konzistentní varování; cena „funguje“ u 5 ze 7, ne u
  dvou kaskád spuštěných náhlou zprávou o clech; jediný společný vzorec (pokles rozptylu taker order flow) jen na úrovni
  populace, ne jako alarm pro jednotlivou událost – [Garcia Seuma, arXiv 2607.27070 (7/2026)](https://arxiv.org/abs/2607.27070)
  (preprint jednoho autora, otevřen jen abstrakt). Pro desk: křehkost a „předzvěsti krachu“ brát jako popis, ne jako
  předpověď; proti exogenním šokům (cla, geopolitika) chrání velikost pozice a stop, ne odhad načasování.
- **Průraz ve směru pohybu na 15M s těsným stopem (0,3–1,5 %) a posouváním stopu (BE + trailing, schody, chandelier)** –
  10 280 spouštěčů, Ø −0,07 až −0,12 R po nákladech 0,07 %, o 0,02–0,05 R lepší než náhoda, ale záporné; účet 1 000 USD
  při riziku 1 % → 103–421 USD, při **5–10 % → 0–2 USD** – `reports/scalp15.md` – 26. 10. 2026.
- **Dokupování při poklesu ≥ 20 % (kus 0,25 účtu, max. 1,5×), řez poloviny při −15 % a znovuotevření níž / na místě** –
  Ø +10 % na kampaň vs. jeden nákup +18,7 % a náhodné starty +10,3 %; OOS ≈ 0; portfolio 45–87 tis. vs. buy & hold
  345 tis. USD – `reports/scale_in.md` – 26. 10. 2026. Dokupovat do zisku (pyramid) ano, do ztráty ne.
  Zrcadlový short (dokupování shortu při růstu) Ø −4 až −12 % na kampaň, likvidace; long nad / short pod SMA200
  horší než jeden vstup, OOS záporné; short pod SMA200 Ø −3 %. 15M průraz: long i short zvlášť −0,07 až −0,13 R.
- **1H vstupy oběma směry bez denního směru** a **pevné cíle 2R/4R s držením 5 dní** – Ø −0,05 / −0,04 R –
  `reports/bias_entry.md` – 26. 10. 2026. Denní směr a nechat obchod běžet jsou podstatné.
- **Long BTC 21:00–23:00 UTC** – před náklady +0,04 %/den, po nákladech −0,10 až −0,26 % – `reports/portfolio_review.md`.
- **Chycení kapitulace (long po panice: −30 % od maxima, top 10 % volatility, Fear & Greed < 20, sweep & reclaim)** –
  30 obchodů, Ø +0,30 ± 0,83 R vs. náhoda +0,34; zisk ze 2 obchodů, stop medián 11 % – `reports/capitulation.md` – 25. 10. 2026.
- **Protnutí klouzavých průměrů – 27 648 kombinací** (1H–1D, SMA/EMA, 32 dvojic, 3 signály, 3 filtry, 4 výstupy) –
  žádná neprošla předem stanoveným výběrem. Shorty bez stabilní výhody nad náhodou (OOS kladných 8–18 %), kladný
  HOLDOUT 7/2025– je efekt klesajícího trhu (náhodné shorty také v plusu). Longy mají trendový efekt nad náhodou, ale
  bez přísného potvrzení a s propady 100–300 R. Short MA 30 × 60 na 4H: 3 ze 72 variant kladné ve všech obdobích –
  `reports/ma_grid.md` – 27. 10. 2026.
- **Stejné denní strategie na hlavních měnových párech** – OOS −0,24 R, pod náhodou – `reports/markets.md` – 25. 10. 2026.
  Na 8 tech akciích +0,27 R, ale náhodné vstupy +0,22 R (výběr vítězů) – výhoda strategie malá.
- **Optimalizace výstupů a filtrů denních strategií (72 nastavení × 5 vah)** – walk-forward MAR 0,77 vs. dnešní 0,83,
  odložený rok bez rozdílu – `reports/optimize.md` – 25. 10. 2026. Výběr „nejlepšího“ z historie je přeladěný.
- **Index nálady (trend, šíře trhu, volatilita, makro) jako předpověď směru BTC** – od 2022 korelace s výnosem
  7/30/90 dní +0,03 až +0,09, pásma neseřazená; slouží jen jako popis nálady – `reports/mood.md` – 26. 10. 2026.
- **Smart DCA (pool na propady) a lotový DCA bot (TP/SL na každý nákup)** – horší než obyčejné DCA na BTC/ETH/SOL ve
  všech variantách (rolling 3 roky: smart DCA vyhrál v 0–20 % období) – test v chatu 26. 10. 2026.

<!-- combo-study:start -->
- **Kombinace: filtr ATR (atrhi) jako potvrzení na 1D** – průměrně zhoršil OOS spouštěčů o -0,24 R (n spouštěčů 8, IS také bez zlepšení) – `reports/combo_study.md` – 2026-12-23.
- **Kombinace: filtr F&G (fng) jako potvrzení na 12H** – průměrně zhoršil OOS spouštěčů o -0,24 R (n spouštěčů 10, IS také bez zlepšení) – `reports/combo_study.md` – 2026-12-23.
- **Kombinace: filtr F&G (fng) jako potvrzení na 2H** – průměrně zhoršil OOS spouštěčů o -0,22 R (n spouštěčů 11, IS také bez zlepšení) – `reports/combo_study.md` – 2026-12-23.
- **Kombinace: filtr F&G (fng) jako potvrzení na 1D** – průměrně zhoršil OOS spouštěčů o -0,21 R (n spouštěčů 8, IS také bez zlepšení) – `reports/combo_study.md` – 2026-12-23.
- **Kombinace: filtr F&G (fng) jako potvrzení na 6H** – průměrně zhoršil OOS spouštěčů o -0,18 R (n spouštěčů 12, IS také bez zlepšení) – `reports/combo_study.md` – 2026-12-23.
- **Kombinace: filtr F&G (fng) jako potvrzení na 4H** – průměrně zhoršil OOS spouštěčů o -0,12 R (n spouštěčů 15, IS také bez zlepšení) – `reports/combo_study.md` – 2026-12-23.
<!-- combo-study:end -->

## 🧪 Vnější důkazy (u nás neověřeno)

- **Vysoký carry (funding) předpovídá propady ceny** – [BIS WP 1087](https://www.bis.org/publications/working-paper-1087-crypto-carry).
  → hypotéza H1.
- **Proxy pozornosti investorů předpovídají výnosy kryptoměn** – [Liu & Tsyvinski 2021](https://ideas.repec.org/a/oup/rfinst/v34y2021i6p2689-2727..html).
  → hypotéza H2 (chybí nám data pozornosti).
- **Momentum bitcoinu trvá zhruba 1–8 týdnů, pak se částečně obrací** – [Hong 2017](https://www.doi.org/10.1007/s10799-016-0264-6).
  Odpovídá našemu max. držení 20 dní; delší držení by podle toho nemělo pomáhat.
- (29. 11. 2026 smazán poznatek „část výhody TSMOM ze škálování volatility“ – zdroj jen blog Alpha Architect; otázku řeší H13.)

- **Spouštěč vstupu na 15M (1H potvrzení → 15M obrat)** – za 2 roky +0,28 ± 0,25 R/signál nad dnešním 1H vstupem, kladný
  v obou polovinách a na 6/8 mincích, ale OOS horší (−0,15 vs. +0,12) – `reports/mtf15.md`. Nerozhodnuto → H5.

- **Výhoda LLM investičních strategií mizí při delším a širším testu** – FINSABER (2 dekády, 100+ symbolů): dříve hlášené
  výhody LLM „výrazně slábnou“; LLM jsou příliš opatrné v býčím trhu a příliš agresivní v medvědím –
  [Li, Kim, Cucuringu, Ma, arXiv 2505.07078](https://arxiv.org/abs/2505.07078) (otevřen jen abstrakt) – 1. 11. 2026.
  Pro desk: verdikt AI oddělení nepovažovat za výhodu, dokud ho neporazí mechanický signál bez AI na stejných obchodech → H12.

- **Výsledky LLM obchodních agentů nejsou důkaz použitelnosti** – hlášený zisk (FinCon, FinMem, TradingAgents) může být
  časová kontaminace, nezapočtené tření, krátké okno, dopasování příběhu; autoři navrhují minimální protokol P1–P6
  (časová integrita, tření, robustnost, kalibrace, numerické provedení, rozklad multi-agenta) –
  [Ye et al., arXiv 2605.16895](https://arxiv.org/abs/2605.16895) (otevřen jen abstrakt, detaily P1–P6 neověřeny) – 8. 11. 2026.
  Pro desk: náš postup (papírové obchody až po zápisu verdiktu, náklady započtené, srovnání s mechanickým signálem v H12)
  jde stejným směrem; verdikty hodnotit jen prospektivně.
  Doplněno 22. 11. 2026: přehledová studie (literatura do 31. 8. 2026) neshledala žádnou AI architekturu (ML, foundation
  modely, LLM, RL, agenti) s doloženou trvalou čistou alfou napříč režimy; pokrok je hlavně „před obchodem“ (předpověď,
  text, workflow), chybí auditované záznamy živého kapitálu; spot, perpy a on-chain je nutné hodnotit zvlášť –
  [Zhu & Cai, arXiv 2609.04917](https://arxiv.org/abs/2609.04917) (přehled, jen abstrakt; bez vlastních čísel).
  Shoda s naším ❌ Kronos (`reports/kronos.md`).
  Doplněno 6. 12. 2026: **LLM jsou v pravděpodobnostních předpovědích systematicky přehnaně sebejistá** – 5 předních modelů
  na 300 otázkách z regulovaného predikčního trhu Kalshi (výsledky po datu znalostí modelů): přehnaná jistota u všech, nejlepší
  ECE 0,120, kladné Brier skill skóre (lepší než základní četnost) jen u 1 modelu, modely s rozšířeným uvažováním kalibrované
  nebyly lépe – [Nel, KalshiBench, arXiv 2512.16030](https://arxiv.org/abs/2512.16030) (preprint jednoho autora, jen abstrakt;
  ne finanční trhy). Doplněno 13. 12. 2026: **živé benchmarky bez kontaminace dat – obecná „inteligence“ modelu se
  nepřenáší do obchodování**: AI-Trader (6 LLM, US akcie, A-akcie a krypto, více frekvencí) – většina agentů slabé výnosy
  a slabé řízení rizika, robustnost napříč trhy určuje řízení rizika – [Fan et al., arXiv 2512.10971](https://arxiv.org/abs/2512.10971);
  LiveTradeBench (21 LLM, 50 dní živě, US akcie a Polymarket) – vysoké skóre LMArena nepředpovídá lepší obchodní výsledky –
  [Yu, Li, You, arXiv 2511.03628](https://arxiv.org/abs/2511.03628) (oba preprinty, otevřen jen abstrakt, čísla výnosů neověřena).
  Pro desk: lepší/novější model agentů nepovažovat za zlepšení desku bez prospektivního měření (H12, H19).
  Srovnání: ✅ obdobně u nás statistický model P(T1) – Brier 0,213 vs. 0,2069 bez modelu (donchian_1d),
  0,1909 vs. 0,1875 (pullback_1d), předpověď P(T1) nadsazená o 4 p. b. – `reports/probabilities.md`. Pro desk: P(short)/P(long)
  head-tradera a JISTOTU oddělení měřit proti základní četnosti → H19.
- **Parametrická „look-ahead“ předpojatost LLM** – model s trénovacími daty obsahujícími testované události „zná“ výsledky;
  oprava na vstupu nestačí, navržená korekce při dekódování (FinCAD) snížila vnitrosampleový výnos v průměru o 67 %, OOS
  se skoro nezměnil – [Li, Wang, Ma, arXiv 2605.24564, EMNLP 2026](https://arxiv.org/abs/2605.24564) (jen abstrakt; testováno
  na 5 mega-cap akciích, ne na kryptu) – 8. 11. 2026. Pro desk: zpětné „AI verdikty“ na historii (před datem znalostí
  modelu) nepoužívat jako důkaz; jen živé verdikty od 24. 10. 2026.

- **Snižování rizika při vysoké volatilitě zvyšuje Sharpe faktorových strategií** (trh, value, momentum, měnový carry),
  protože výnos s volatilitou proporčně neroste – [Moreira & Muir, Volatility-Managed Portfolios, NBER w22208 / JF 2017](https://www.nber.org/papers/w22208)
  (akcie a měny, ne krypto; otevřen abstrakt) – 15. 11. 2026. Pro desk: 🧭 Ensemble má cílovou volatilitu 40 %, ale
  `reports/portfolio_review.md` neodděluje, kolik přidává samotné škálování → H13.
  **Protidůkaz (22. 11. 2026):** u 103 akciových strategií realistické out-of-sample verze s řízením volatility obvykle
  dosáhly *nižšího* Sharpe a jistotního ekvivalentu než původní neřízené portfolio; alfy ze spanning regresí nejdou
  v reálném čase využít kvůli strukturální nestabilitě – [Cederburg, O'Doherty, Wang, Yan, JFE 138(1) 2020, s. 95–117](https://ideas.repec.org/a/eee/jfinec/v138y2020i1p95-117.html)
  (otevřen abstrakt; akcie, ne krypto). Pro desk: přínos škálování v 🧭 Ensemble nebrat jako samozřejmost – H13 rozhodne,
  a to jen s parametrem škálování zvoleným předem (bez ladění na historii).
  Doplněno 13. 12. 2026: **výsledek time-series momenta (Moskowitz, Ooi, Pedersen 2012) táhne hlavně škálování volatilitou;
  bez něj mají TSMOM a „kup a drž“ podobný kumulativní výnos a statisticky nerozlišitelnou alfu** (většina sektorů futures) –
  [Kim, Tse, Wald, Time series momentum and volatility scaling, J. Financial Markets 30 (2016), s. 103–124](https://ideas.repec.org/a/eee/finmar/v30y2016icp103-124.html)
  (otevřen abstrakt na RePEc; futures, ne krypto). Srovnání: 🧪 částečná shoda – v `reports/portfolio_review.md` má 🧭 Ensemble
  Sharpe 1,24 vs. 1,21 u držení 8 mincí (OOS 1,47 vs. 1,25); hlavní rozdíl je propad −26 vs. −88 % při Ø expozici 17 %.
  Report neodděluje podíl trendového signálu a podílu škálování → H13 (škálování vs. pevná váha) + nová H20 (signál vs. škálované držení).

- **Perpetual futures: odchylky od bezarbitrážní ceny jsou v kryptu velké (|ρ| ~60–90 % p.a.), ale zmenšují se ~11 % ročně
  (po roce 2022 menší a klidnější); příspěvek fundingu k výnosu arbitráže se zmenšuje (u BTC v 2022 a 2023 záporný);
  přímé poplatky dominují nepřímým nákladům a s vyššími poplatky je strategie aktivní jen 20 % času (BTC) místo 85 %;
  výnos za 120 dní předpovídá odchylku, volatilita ne** – [He, Manela, Ross, von Wachter, Fundamentals of Perpetual Futures, arXiv 2212.06888 (v7, 9/2026)](https://arxiv.org/abs/2212.06888)
  (otevřen abstrakt a HTML v5; data jedné burzy – Binance, vlastní předpoklady nákladů) – 22. 11. 2026.
  Srovnání: ✅ částečná shoda s `reports/carry.md` – u nás carry 2026 nižší než 2025 u všech 8 mincí (2026: ADA −1,00 %,
  ostatní +0,46 až +5,26 %; 2026 jen do 10/2026, report neuvádí, zda je roční přepočet), pravidlo vstupu > 10 % p.a.
  přidalo málo; vzorek jen ~1 rok Hyperliquid. → H15.
- **Bitcoin reaguje na inflační překvapení negativně, ale málo: −24 bp na 1 směrodatnou odchylku překvapení CPI; ostatní
  hlavní kryptoměny na makrozprávy nereagují; úrokový kanál se nepotvrdil** – [Pinchuk, Bitcoin Does Not Hedge Inflation, arXiv 2301.10117](https://arxiv.org/abs/2301.10117)
  (preprint bez recenze, jen abstrakt) – 22. 11. 2026. Pro desk: směrový efekt CPI je proti denní volatilitě BTC (jednotky %)
  malý – events-analyst by CPI měl brát hlavně jako riziko knotu, ne jako směrový argument. Riziko knotu u CPI zatím
  neměříme (`reports/events.md`: data vydání „se zatím neměří“; u FOMC 1,45× rozpětí) → H16.
  Doplněno 6. 12. 2026: **při zveřejnění prohlášení FOMC volatilita BTC/ETH výrazně roste, po 12/2021 víc; neočekávané
  zpřísnění BTC a ETH snižuje, zbytek trhu ne** – [Kyriazis, Ofeidis, Palaiokrassas, Tassiulas, Monetary Policy, Digital
  Assets, and DeFi Activity, arXiv 2302.10252](https://arxiv.org/abs/2302.10252) (preprint bez recenze, otevřen jen abstrakt;
  čísla efektu neověřena). Srovnání: ✅ volatilita – `reports/events.md` (rozpětí BTC 1H po FOMC 1,45×, den předem 1,06×);
  směr po FOMC neměříme (16 zasedání málo). Pro desk: veto FOMC dál jako riziko knotu, ne jako směrový argument.

- **Stop-loss přidává očekávaný výnos jen tam, kde je momentum; při náhodné procházce jednoduchý stop (0/1) očekávaný
  výnos vždy snižuje** – [Kaminski & Lo, When Do Stop-Loss Rules Stop Losses?, J. Financial Markets 18 (2014) 234–254](https://ideas.repec.org/p/hhs/sifrwp/0063.html)
  (otevřen abstrakt; empirie na US akciích 1950–2004 měsíčně, ne krypto) – 29. 11. 2026.
  Srovnání: nepřímá shoda – stop + trailing funguje u denního trendu (✅ `reports/setup_library.md`, `reports/pyramid.md`),
  kde máme doložený trendový efekt, a selhal u těsných stopů na 15M, kde efekt po nákladech není (❌ `reports/scalp15.md`,
  `reports/reversal.md`). Pro desk: o přínosu stopu rozhoduje, zda má daný timeframe momentum; přímý test „s / bez stopu“
  nemáme a nezakládám ho (stop je u nás i měřítko R a řízení rizika).
- **Průřezové momentum (žebříček mincí podle výnosu za 1–4 týdny, long nejlepší / short nejhorší) je jeden ze tří faktorů
  vysvětlujících výnosy kryptoměn (trh, velikost, momentum); zátěže na momentum jsou přechodné** –
  [Liu, Tsyvinski, Wu, Common Risk Factors in Cryptocurrency, NBER w25882 / J. Finance 77(2) 2022, s. 1133–1177](https://www.nber.org/papers/w25882)
  (otevřen abstrakt) – 29. 11. 2026. Srovnání: náš ❌ test rotace dual momentum (`reports/adaptive.md`: top 3 za 28 dní,
  jen long, propad −87 %) je jiná konstrukce – jen long, bez neutrality vůči trhu. Tržně neutrální long/short verzi jsme
  netestovali → H18 (pozor: jen 8 mincí, studie používá široký průřez).
  **Protiargument (6. 12. 2026):** momentum v kryptu přetrvává u větších mincí, ale nese vysoké obchodní náklady, velká část
  abnormálního výnosu pochází ze short nohy, většina výnosů anomálií vzniká v býčím trhu a anomálie časem slábnou; autoři
  doporučují hledat obchodovatelné anomálie hlavně v long pozicích a s náklady – [Fieberg, Liedtke, Zaremba, Cryptocurrency
  anomalies and economic constraints, IRFA 94 (2024), 103218](https://ideas.repec.org/a/eee/finana/v94y2024ics1057521924001509.html)
  (otevřen abstrakt na RePEc). Pro desk: shoda s naším ❌ „shorty slabé“ (`reports/strategy_atlas.md`, `reports/ma_grid.md`);
  H18 proto doplněna o rozklad na long/short nohu.

- **Nulové poplatky neznamenají nižší náklady: po zrušení maker–taker poplatků na Binance (BTC, 7/2022) market makeři
  rozšířili spread a ztenčili hloubku knihy; celkové transakční náklady zákazníků (takerů) vzrostly** –
  [Galati, Journal of Banking & Finance 165 (2024), 107222](https://ideas.repec.org/a/eee/jbfina/v165y2024ics0378426624001390.html)
  (otevřen abstrakt na RePEc; jedna burza, jeden pár, čísla neověřena) – 20. 12. 2026. Srovnání: 🧪 – naše testy počítají
  náklad jako poplatek + pevný skluz (`reports/setup_library.md`: 0,10 % + 0,05 %; atlas a kombinace jen poplatek MEXC
  0,05 %/stranu bez spreadu – `reports/strategy_atlas.md`, `reports/combo_study.md`); skutečný spread a dopad příkazu
  na knihu neměříme → H22. Pro desk: u burz a párů s nulovým poplatkem nepočítat s nulovým nákladem.
- **Rozklad multi-agentního LLM desku: v leave-one-out ablaci většina analytických agentů přidávala šum** – 5 agentů
  (technický, kvantitativní, kvalitativní, zprávy, makro), TOPIX 100, 9/2023–11/2025 (po datu znalostí GPT-4o), měsíční
  long-short: při jemně rozepsaných úkolech odebrání technického agenta snížilo Sharpe (až o 0,66), odebrání ostatních ho
  většinou zvýšilo (+0,12 až +0,50); při hrubých úkolech byl klíčový agent zpráv (odebrání −0,26 až −0,75); jemné rozepsání
  úkolů zlepšilo rizikově vážený výnos; ablace bez nákladů – [Miyazaki, Kawahara, Roberts, Zohren, arXiv 2602.23330 (2/2026)](https://arxiv.org/abs/2602.23330)
  (preprint, otevřeno HTML; akcie, ne krypto) – 20. 12. 2026. Pro desk: přínos oddělení se nedá předpokládat a závisí na
  zadání – hodnotit každé oddělení vynecháním z váženého skóre na vlastních uzavřených obchodech → H23 (doplňuje H12, H19).

## Metodika (proč testujeme přísně)

- **Zpětné testy se snadno přeladí**; klasický hold-out nestačí, když se zkouší hodně variant –
  [Bailey, Borwein, López de Prado, Zhu: The Probability of Backtest Overfitting](https://papers.ssrn.com/abstract=2326253).
  → u nás: varianty předem, sousední hodnoty parametrů, IS/OOS, náhodné vstupy.
- **Při mnoha testech je potřeba vyšší laťka** (t > 3 místo 2) – [Harvey, Liu, Zhu 2016, RFS](https://www.nber.org/papers/w20592).
  → u nás: změna jen při OOS zlepšení ≥ 0,05 R, ≥ 100 OOS obchodů a výhodě nad náhodou.
- **Výsledek se musí „deflovat“ počtem vyzkoušených variant; předem stanovená hypotéza má nižší laťku než hledání hrubou
  silou** – při logování všech pokusů roste práh deflace rychleji než nejlepší IS Sharpe; všechny strategie objevené LLM
  agentem (2 modely, až 100 kandidátů, 5 běhů, 453 US akcií a 39 ETF, s náklady) byly zamítnuty, pasivní benchmarky
  prošly; záměrně „prosáklý“ orákl se Sharpe 35 přitom testy Deflated Sharpe i PBO prošel, takže statistická korekce
  nenahrazuje kontrolu pohledu do budoucnosti – [Gençay, arXiv 2608.27734 (8/2026)](https://arxiv.org/abs/2608.27734)
  (preprint, otevřen abstrakt; akcie a ETF, ne krypto) – 29. 11. 2026. Původní Deflated Sharpe Ratio (Bailey & López de
  Prado, JPM 40(5) 2014, SSRN 2460551) jsem neotevřel (SSRN 403) – jen odkaz, ne ověřený zdroj. Pro desk: atlas (42 048
  kombinací) a mřížka MA (27 648) jsou „hledání hrubou silou“ → H17; nové strategie (i od ai-scout) jen s počtem pokusů.
- **Chyby implementace (časování informací, účtování výnosů, pokrytí předpovědí) mohou vytvořit celý „efekt“ i v recenzované
  studii** – audit kódu trendového faktoru CTREND (JFQA 2025, > 3 000 mincí): po úplné opravě Ø týdenní hrubý výnos
  4,07 % → 0,05 %, Sharpe 2,08 → 0,01, týdenní alfa −1,38 % (nevýznamná); long-short při nejnižších nákladech čistě −0,87 %
  týdně; prediktivní koeficienty zůstaly kladné, ale bez obchodovatelného výnosu – [Wang & Pang, The Cryptocurrency Trend
  Factor Revisited, arXiv 2611.01951 (11/2026)](https://arxiv.org/abs/2611.01951) (preprint bez recenze, otevřen abstrakt;
  původní článek jsem neotevřel – cambridge.org/jfqa.org nedostupné) – 13. 12. 2026. Srovnání: ✅ u nás atlas nezávisle
  přepočítán (`reports/strategy_atlas.md`, `research/experiments/atlas_verify.py`); 🧭 Ensemble a 🔺 Pyramida podle reportů
  nezávislý přepočet nemají → H21. Pro desk: výsledek bez nezávislé reimplementace brát jako předběžný.


## Hypotézy k testu (fronta pro rutinu „Kontrola a ladění skeneru“)

| ID | Hypotéza (předem stanovená) | Zdroj | Data | Stav |
|---|---|---|---|---|
| H1 | Long signál při 7denním fundingu > 30 % p.a. dopadá hůř než ostatní longy (→ snížit stupeň / vynechat) | BIS WP 1087 | funding Hyperliquid ~1 rok – málo signálů | čeká na data |
| H2 | Prudký nárůst pozornosti (Google Trends / Wikipedie) před signálem zhoršuje výsledek longu | Liu & Tsyvinski 2021 | chybí zdroj dat | čeká na data |
| H3 | Vstupy ze sobotní/nedělní denní svíčky (UTC) dopadají hůř; varianta `skip_weekends: true` zvlášť pro pullback_1d a donchian_1d (jiné parametry se nemění) zlepší OOS Ø R o ≥ 0,05 R při ≥ 100 OOS obchodech a výhodě nad náhodou | vlastní pohled 25. 10. 2026: pullback OOS všední +0,11 vs. víkend −0,22 ± 0,25 R (n=122), Donchian +0,28 vs. +0,07 ± 0,31 (n=75); za 10 let bez rozdílu (víkend +0,44 / +0,22) – jen podezření, ne důkaz | denní data 8 mincí 2016–2026 (`scanner/evaluate.py`) | **neprošla** 24. 12. 2026: OOS lepší (donchian +0,181 → +0,282 R, n=149, náhoda +0,046; pullback +0,164 → +0,231 R, n=199, náhoda +0,055; obě poloviny OOS), ale IS horší u obou (−0,008 / −0,023 R) – `reports/scanner_review_2026-12-24.md` |
| H4 | Sweep & reclaim na 1H (propíchnutí min/max 12 h a zavření zpět do 2 h) jako vstup pro denní signál je lepší než dnešní 1H vstup | video „timeframe ladder“ (raventraders) – jen tip | 15M OKX 11/2024–10/2026 | **neprošla** 25. 10. 2026: −0,03 ± 0,19 R/signál vs. C, IS −0,06 – `reports/mtf15.md` |
| H5 | Spouštěč na 15M (1H close vs EMA20 → 15M dotek EMA20 → 15M obratová svíčka) je lepší než dnešní 1H vstup | test 25. 10. 2026 (`reports/mtf15.md`) | nová data od 26. 10. 2026 | nerozhodnuto: celé období +0,28 R/signál, OOS −0,15 vs. +0,12 – rozhodnout na nových datech (papírově) |
| H6 | Donchian: celá pozice bez výběru na T1, držení až 60 dní, trailing 4 ATR, bez víkendových vstupů (pullback beze změny) má lepší poměr zisku k propadu než dnešní výstup | optimalizace 25. 10. 2026 (`reports/optimize.md`) – vzorec vybraný ve všech 5 krocích walk-forwardu, ale celý postup výběru dnešek neporazil | nová data od 26. 10. 2026 | nerozhodnuto – rozhodnout na nových datech (papírově) |
| H7 | Směr z denního grafu (Close vs. EMA200 + sklon EMA50) a průběžné vstupy na 1H (návrat k EMA20 + obratová svíčka), trailing 3 denní ATR, max. 20 dní – vydělá víc R za rok než čekání na denní signál | test 26. 10. 2026 (`reports/bias_entry.md`): +0,10 ± 0,16 R, +45 vs. +30 R/rok, neprůkazné | nová data od 26. 10. 2026 | nerozhodnuto – kandidát na papírové ověření |
| H8 | AI úprava týdenního indexu nálady (události a geopolitika, ±10 bodů) zlepší vztah indexu k výnosu BTC za další 4 týdny (korelace AI skóre s výnosem > 0,2 a vyšší než u měřeného indexu) | vlastní, 26. 10. 2026 | `research/mood_ai.jsonl` – týdenně | čeká na data (≥ 26 týdnů) |
| H9 | Short podle protnutí MA 30 × MA 60 na 4H v nejjednodušší podobě (EMA, signál „cross“, bez filtru, výstup opačné protnutí – zvoleno předem, ne podle výsledků) má výhodu nad náhodnými shorty mimo medvědí trh | uživatel 27. 10. 2026; mřížka `reports/ma_grid.md`: z 72 variant kladné ve všech obdobích jen 3, v HOLDOUT kladné i náhodné shorty | nová data od 27. 10. 2026 (papírově, bez peněz) | nerozhodnuto – IS/OOS záporné, vypadá jako efekt režimu |
| H10 | Long 12H MACD (19, 39, 9): vstup při protnutí signální linie zespodu, výstup při opačném protnutí, riziko 2 ATR na velikost pozice, 8 mincí – vydělá na nových datech po poplatcích MEXC víc než náhodné vstupy | atlas 27. 10. 2026 (`reports/strategy_atlas.md`), jediná kombinace z 41 664, která splnila předem stanovené pravidlo; nezávisle ověřeno | nová data od 27. 10. 2026 (papírově) | kandidát na papírové ověření |
| H11 | Ensemble (🧭) s kanály rozšířenými na 5–360 dní (7 kanálů místo 5) a stejnou cílovou volatilitou nemá horší OOS Sharpe než dnešních 5 kanálů 10–160 dní; zvoleno předem, bez ladění dalších parametrů | Zarattini, Pagani, Barbon (SFI RP 25-80) | denní data 8 mincí, `reports/portfolio_review.md` | **neprošla** 24. 12. 2026: OOS Sharpe 1,46 vs. dnešní 1,47 (potřeba ≥ 1,57); bez jednoho kanálu 1,40–1,53 – `reports/scanner_review_2026-12-24.md` |
| H13 | 🧭 Ensemble se škálováním min(1; 40 % / roční vol) má OOS Sharpe aspoň o 0,1 vyšší než stejný ensemble s pevnou vahou 1/8 na minci (stejné kanály 10–160 dní, stejné signály, náklady 0,15 % z obratu, srovnání při stejné průměrné expozici); jinak škálování není zdroj výhody | Moreira & Muir 2017 (NBER w22208); protidůkaz Cederburg et al. JFE 2020 (OOS u akcií spíš horší) | denní data 8 mincí, `research/experiments/ensemble.py` | **prošla jen podle OOS – beze změny configu** 24. 12. 2026: OOS Sharpe 1,47 vs. 1,31 u pevné váhy (+0,16), ale celé období 1,20 vs. 1,34 a IS 1,41 vs. 1,58 opačně → přínos škálování není stálý; škálování už běží – `reports/scanner_review_2026-12-24.md` |
| H14 | Short signály donchian_1d a pullback_1d vzniklé, když BTC za posledních 20 dní ztratil ≥ 15 % (BTC výnos 20D ≤ −15 %), mají Ø R o ≥ 0,15 R horší než ostatní shorty téže strategie (po nákladech); varianta „vynechat je“ se přijme jen při ≥ 100 OOS obchodech, výhodě nad náhodou a v sousedních prazích −10/−20 % | Daniel & Moskowitz 2016 (NBER w20439); naše 4 ztrátové shorty po výprodeji 29. 10. 2026 (`research/lessons.md`, slabý důkaz) | denní data 8 mincí 2016–2026 (`scanner/evaluate.py`) | **neprošla** 24. 12. 2026: v OOS jen 6 (donchian) a 10 (pullback) shortů po propadu a dopadly lépe než ostatní (+0,72 vs. +0,21; +0,41 vs. +0,19 R); vynechání OOS nezlepšilo – `reports/scanner_review_2026-12-24.md` |
| H15 | Carry (long spot + short perp, pravidla z `reports/carry.md`: vstup 7denní funding > 10 % p.a., výstup < 0 %) jen když má mince výnos za 120 dní > 0 má vyšší poměr výnos p.a. / max. propad než stejný carry bez filtru; přijmout jen při zlepšení u ≥ 6 z 8 mincí a v sousedních oknech 90/150 dní, jinak zamítnout (práh 120 dní zvolen předem podle studie, neladit) | He, Manela, Ross, von Wachter (arXiv 2212.06888): výnos za 120 dní předpovídá odchylku perpu od spotu | funding Hyperliquid od 11/2024 + denní ceny 8 mincí (`research/carry.py`) | k testu (zapsáno 22. 11. 2026); vzorek ~1 rok – výsledek jen orientační, opakovat s delší historií |
| H16 | V den vydání US CPI (8:30 New York) je rozpětí BTC 1H svíček v okně 8:30–10:30 NY ≥ 1,3× průměru stejného okna v běžné pracovní dny bez makro událostí (stejná metoda jako FOMC v `reports/events.md`); při ≥ 1,3× brát CPI jako riziko knotu jako FOMC, při < 1,15× ho events-analyst jako veto neuplatňuje, mezi tím beze změny | Pinchuk (arXiv 2301.10117): směrová reakce BTC na CPI malá (−24 bp/1 SD) – podstatné je riziko knotu, ne směr | termíny vydání CPI z oficiálního kalendáře BLS 2022–2026 (bls.gov – ověřit dostupnost), 1H svíčky BTC | k testu (zapsáno 22. 11. 2026); směr po CPI neměřit jako signál |
| H17 | Long 12H MACD 19/39/9 (H10) má Deflated Sharpe Ratio ≥ 0,95 (a) při N = 42 048 pokusů (všechny kombinace atlasu) a rozptylu Sharpe ze všech kombinací, (b) při N = počet shluků kombinací (korelace denních výnosů > 0,7 = jeden shluk). DSR ≥ 0,95 v (a) i (b) → H10 zůstává kandidátem; < 0,95 v obou → H10 přijmout jen z nových dat od 27. 10. 2026 (≥ 100 obchodů, nad náhodou); jinak nerozhodnuto. Nic se neladí | Gençay (arXiv 2608.27734); Bailey & López de Prado (JPM 2014, neotevřeno) | výsledky atlasu (`reports/strategy_atlas.md`, `research/experiments/atlas_verify.py`) – IS výnosy každé kombinace (Sharpe, šikmost, špičatost, délka) | k testu (zapsáno 29. 11. 2026) |
| H18 | Tržně neutrální průřezové momentum na 8 mincích: každé pondělí seřadit podle výnosu za 21 dní, long 2 nejlepší / short 2 nejhorší, stejná váha, držet 7 dní, náklady 0,15 % z obratu + funding perpů. Kandidát jen při OOS Sharpe ≥ 0,5, Ø týdenním výnosu nad 95. percentilem 1 000 náhodných permutací pořadí a kladném OOS i s lookbackem 14 a 28 dní; korelace s 🧭 Ensemble se jen reportuje | Liu, Tsyvinski, Wu (NBER w25882 / JF 2022); jiné než ❌ dual momentum (jen long) | denní data 8 mincí 2019–2026, funding Hyperliquid od 11/2024 (základ `research/experiments/rotation.py`) | k testu (zapsáno 29. 11. 2026); malý průřez – při neúspěchu nezkoušet další lookbacky. 6. 12.: výsledek reportovat zvlášť za long a short nohu a za období BTC nad/pod SMA200; pokud kladný OOS stojí jen na short noze v medvědím období, nepřijmout (Fieberg et al., IRFA 2024) |
| H19 | Pravděpodobnosti head-tradera jsou informativní: u verdiktů s `two_sided` je Brierovo skóre P(směr signálu) pro událost „1D signál dosáhl T1“ (`t1` v `outcomes.jsonl`, bez +mtf) nižší než Brier základní četnosti P(T1) strategie z `reports/probabilities.md` (donchian_1d 32 %, pullback_1d 27 %). Při ≥ 30 uzavřených verdiktech s `two_sided`: Brier skill > 0 → pravděpodobnosti zůstávají v souhrnu; ≤ 0 → v souhrnu uvádět jen backtestové P(T1). Nic se neladí, prahy předem | Nel (arXiv 2512.16030); naše `reports/probabilities.md` (model P(T1) horší než základní četnost) | `verdicts.jsonl` (`two_sided`, od 31. 10. 2026) × `outcomes.jsonl` | čeká na data (zapsáno 6. 12. 2026; zatím 1 uzavřený – DOGE 29. 10.) |
| H20 | Trendový signál 🧭 Ensemble přidává nad samotné škálování: ensemble (5 kanálů 10–160 dní, váha × min(1; 40 % / roční vol) / 8, jen long) má OOS Sharpe aspoň o 0,1 vyšší a max. propad menší než „škálované držení“ (stejná váha min(1; 40 % / roční vol) / 8, vždy long) přepočtené na stejnou Ø expozici (17 %); náklady 0,15 % z obratu u obou, OOS a odložený rok jako v reportu. Jinak je zdrojem výhody hlavně škálování / nižší expozice, ne trend. Nic se neladí | Kim, Tse, Wald (JFM 2016): bez škálování TSMOM ≈ kup a drž; `reports/portfolio_review.md`: Sharpe 1,24 vs. 1,21 u držení | denní data 8 mincí, `research/experiments/ensemble.py` | **neprošla** 24. 12. 2026: OOS Sharpe 1,47 vs. 1,46 u škálovaného držení, propad −15 vs. −9 %; v celém období ale 1,20 vs. 0,74 ve prospěch signálu – `reports/scanner_review_2026-12-24.md` |
| H21 | Nezávislá reimplementace (jiný kód, ne úprava původního skriptu) dá u 🧭 Ensemble OOS Sharpe v rozmezí ±0,15 a u 🔺 Pyramidy (P2) Ø R v rozmezí ±0,10 R od hodnot v `reports/portfolio_review.md` a `reports/pyramid.md`, při stejných datech a nákladech; kontrola časování (signál z uzavřené svíčky, vstup další svíčka). Mimo rozmezí → výsledek reportu označit za neověřený, dokud se rozdíl nevysvětlí | Wang & Pang (arXiv 2611.01951): audit kódu CTREND – Sharpe 2,08 → 0,01 po opravě časování a účtování | denní data 8 mincí; postup jako `research/experiments/atlas_verify.py` | k testu (zapsáno 13. 12. 2026) |
| H22 | Skutečný náklad vstupu je v rámci předpokladu testů: z OKX order booku (20 úrovní) ukládaného každou hodinu pro 8 mincí spočítat polovinu spreadu + dopad tržního příkazu o velikosti dnešní papírové pozice (nominál podle risk-managera, a pro srovnání 10 000 USD). Předpoklad drží, když medián ≤ 0,05 %/stranu a 90. percentil ve dnech „paniky“ (ATR % v horních 20 % roku) ≤ 0,15 %/stranu u všech 8 mincí. Jinak přepočítat `reports/setup_library.md` a atlas s naměřeným nákladem (90. percentil) – nic jiného se nemění. Doplňkově (jen orientačně, demo plní simulovaně): rozdíl `price` vs. `paper_price` v `research/demo_trades.jsonl` | Galati (JBF 2024): spread a hloubka se mění s poplatky a celkový náklad může růst | snímky order booku OKX ≥ 8 týdnů včetně ≥ 10 dní paniky (hodinový sběr zatím neběží; `research/factsheet.py` měří hloubku knihy jen při signálu); `research/demo_trades.jsonl` (16 záznamů) | k testu (zapsáno 20. 12. 2026) |
| H23 | Leave-one-out oddělení: při ≥ 50 uzavřených denních signálech s verdiktem přepočítat vážené skóre bez každého oddělení zvlášť (stejné váhy, přenormované) a změřit Spearmanovu korelaci se skutečným R (`outcomes.jsonl`, denní varianta, bez +mtf). Oddělení, jehož vynechání zvýší korelaci o ≥ 0,05 v obou polovinách vzorku (podle data), je kandidát na „snížit váhu“; vynechání, které korelaci sníží o ≥ 0,05 v obou polovinách, = oddělení přispívá. Návrh jde uživateli, žádná změna vah automaticky; prahy předem, nic se neladí | Miyazaki et al. (arXiv 2602.23330): v ablaci většina agentů přidávala šum | `verdicts.jsonl` (`scores`, `weighted_score`) × `outcomes.jsonl` | čeká na data (zapsáno 20. 12. 2026; teď 6 uzavřených denních signálů, z toho 3 se `scores`) |
| H12 | Stupně A/B head-traderu mají vyšší Ø R než všechny signály téže strategie bez AI filtru (rozdíl ≥ 0,15 R) | FINSABER (arXiv 2505.07078) | `verdicts.jsonl` × `outcomes.jsonl` | čeká na data (≥ 50 uzavřených obchodů s verdiktem) |

## Hodnocení agentů desku

Až bude ≥ 20 uzavřených obchodů s verdiktem (`research/outcomes.jsonl` × `research/verdicts.jsonl`); do té doby jen počet.
Historie kontrol: 1. 11. – 1 obchod; 8. 11. a 15. 11. – 4 záznamy / 3 signály; 22. 11. – 8 záznamů / 4 signály;
29. 11. – 5 uzavřených denních signálů (10 záznamů 1D + mtf), Ø 1D +1,457 R.
Kontrola 6. 12. 2026: `outcomes.jsonl` 11 záznamů = 5 uzavřených denních signálů s verdiktem (beze změny: ETH, SOL, XRP – C;
DOGE – NO_TRADE; vše 29. 10.; SOL 5. 11. – NO_TRADE) + nově LINK 28. 11. (C) jen ve variantě +mtf (stop, −1,118 R); denní
LINK short 28. 11. zatím otevřený. `verdicts.jsonl` 8 záznamů (1 SKIPPED, 7 verdiktů: 4× C, 3× NO_TRADE; nově LINK 1. 12. –
NO_TRADE, neuzavřen). Uzavřeno 5 denních signálů s verdiktem (6 signálů včetně mtf, 11 záznamů), potřeba ≥ 20 – nehodnotím.
Stupeň A/B zatím nebyl; uzavřené signály jsou shorty jednoho poklesu (korelované).
Kontrola 13. 12. 2026: beze změny – `outcomes.jsonl` 11 záznamů, `verdicts.jsonl` 8 záznamů (7 verdiktů), žádný nový signál
od 1. 12. (`scanner/signals.jsonl` 8 záznamů). Uzavřeno 5 denních signálů s verdiktem (6 včetně mtf); otevřené LINK 28. 11.
(denní, C) a LINK 1. 12. (NO_TRADE). Potřeba ≥ 20 – nehodnotím. H19: 1 uzavřený verdikt s `two_sided` z potřebných 30.
Kontrola 20. 12. 2026: `outcomes.jsonl` 12 záznamů – nově uzavřen denní LINK short 28. 11. (C) časovým výstupem +1,816 R (T1
dosažen). Uzavřeno **6 denních signálů s verdiktem** (12 záznamů včetně +mtf): 4× C (ETH −1,039; SOL +2,294; XRP +1,782;
LINK +1,816 R), 2× NO_TRADE (DOGE +2,267; SOL 5. 11. +1,981 R); Ø 1D +1,517 R – jen popis, vše shorty jednoho poklesu
(korelované), stupeň A/B zatím nebyl. `verdicts.jsonl` 8 záznamů (7 verdiktů), `scanner/signals.jsonl` 8 záznamů – od 2. 12.
žádný nový signál; otevřený LINK 1. 12. (NO_TRADE). Potřeba ≥ 20 – nehodnotím. H19: 2 uzavřené verdikty s `two_sided` z 30.
