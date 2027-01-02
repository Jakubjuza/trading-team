# Agentown – design log

Denní záznamy designéra Agentownu (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8): nalezené designové prvky, co bylo zapojeno, odloženo nebo zamítnuto. Před dalším během zkontroluj, co už tu je, a neopakuj to.

Stav stránky při založení logu (5. 11. 2026): 3D noční město (Three.js) s věžemi strategií, laboratorní čtvrť z kolekce `strategies` (db capability, zápis jen admin), kopule s 8 obrazovkami žebříčku, celostránkový žebříček (dialog) s řazením Ověření / Závěrečný test / Papírově, panel budovy (na mobilu bottom sheet), interiér věže s robotem. Záměrně jen tmavý vzhled.

## 2026-11-05

**Nalezené prvky**
1. Plynulé přeřazení řádků přes View Transitions API (same-document, bez knihovny) – [Chrome for Developers: What's new in view transitions (2025)](https://developer.chrome.com/blog/view-transitions-in-2025).
2. Filtrovací čipy s počtem položek a zaškrtnutým stavem – [Flutter/Material FilterChip](https://api.flutter.dev/flutter/material/FilterChip-class.html).
3. Žebříček, který u každé položky ukazuje velikost vzorku a nejistotu, a nováčky značí jako předběžné – [LMArena: ranking method](https://news.lmarena.ai/ranking-method), [Arena-Rank](https://news.lmarena.ai/arena-rank).
4. Živý žebříček AI obchodníků, kde rozhoduje skutečný výsledek, ne backtest – [Alpha Arena (Nof1) explained](https://www.datawallet.com/crypto/alpha-arena-nof1-ai-explained), kritika „leaderboard lied“ v [Towards AI](https://pub.towardsai.net/six-frontier-ai-models-traded-60-000-in-real-money-for-17-days-the-leaderboard-lied-to-everyone-9f73591a8d4b).

**Zapojeno (žebříček strategií)**
- Filtrovací čipy: timeframe (víc najednou), směr Vše / Long / Short, „Jen s papírovými obchody“; v čipu počet strategií, pod čipy „zobrazeno X z Y“, prázdný stav s radou zrušit filtr.
- Blok „Očekávání × papír“ u každé strategie: čekáno (ověření R/obchod) × papír Ø R × rozdíl, se středovými pruhy; ukazatel vzorku 10 dílků n/30 obchodů a štítek „malý vzorek“ pod 30. V souhrnu „papír pod očekáváním X/Y (malý vzorek)“. Jen z polí `backtest.oos_r`, `paper.n`, `paper.mean_r` – nic vymyšleného.
- Přeřazení a filtrování řádků animuje View Transitions (jen když je podpora a není `prefers-reduced-motion`), jinak se jen překreslí.
- Sloupec Papírově rozšířen (min 200 px), na mobilu vše v jednom sloupci.

**Ověření**: Playwright 1280 a 375 px, tmavý i světlý systémový režim, bez vodorovného posunu, bez chyb konzole. 3D scénu nešlo vykreslit (CDN jsdelivr je ze sandboxu blokované), proto byla Three.js nahrazena stubem; 3D kód se neměnil. Databáze, kolekce `strategies`, capabilities i všechny čtvrti beze změny.

**Odloženo**
- Světlý režim pro HUD a žebříček – stránka má záměrně jeden tmavý vzhled; kdyby se měnilo, pak celé město najednou.
- Sparkline papírové křivky u strategie – v kolekci je jen souhrn `paper`, chybí časová řada obchodů.
- Interval spolehlivosti (±) u R v ověření – v datech je jen t-statistika (`oos_t`), bez směrodatné chyby; až přibude, dát místo tečkového ukazatele.

## 2026-11-06

**Nalezené prvky**
1. Exkluzivní akordeon – nativní `<details name="…">`, kdy je otevřená vždy jen jedna sekce, bez JS knihovny – [Chrome for Developers: Exclusive accordion](https://developer.chrome.com/docs/css-ui/exclusive-accordion), [MDN Blog: Exclusive accordions using the HTML details element](https://developer.mozilla.org/en-US/blog/html-details-exclusive-accordions).
2. Živé hledání v seznamu se zvýrazněním shody a jasným prázdným stavem – [PatternFly: Search input – design guidelines](https://v5-archive.patternfly.org/components/search-input/design-guidelines), [Oracle Mobile UX: Search pattern](https://www.oracle.com/webfolder/ux/mobile/pattern/search.html).
3. Bento mřížka pro souhrnné ukazatele (dlaždice různé šířky, hlavní metrika větší) – [SaaSFrame: The bento layout trend](https://www.saasframe.io/blog/the-bento-layout-trend), [freeCodeCamp: Bento grids in web design](https://www.freecodecamp.org/news/bento-grids-in-web-design/).
4. Přehled trendů SaaS dashboardů 2026 (progresivní odkrývání detailu, klávesové zkratky v dev nástrojích) – [DEV: SaaS dashboard design trends in 2026](https://dev.to/thekitbase/saas-dashboard-design-trends-in-2026-with-examples-121m), [DEV: Five UI/UX patterns quietly defining 2026](https://dev.to/teriann_boisvert_5a7ad677/five-uiux-patterns-quietly-defining-2026-and-the-products-already-shipping-them-1mal).

**Zapojeno (žebříček strategií)**
- Profil strategie: každý řádek má rozbalovací „Profil strategie“ (exkluzivní akordeon, otevřený zůstává i po přeřazení/filtru) – pravidla (typ, parametry, výstup, filtr, režimy), tabulka testů vývoj / ověření / závěr / papír s R, t-statistikou (|t| ≥ 2 zlatě) a počtem obchodů, posledních 5 záznamů historie. Jen z polí `family`, `params`, `exit`, `filter`, `regimes`, `backtest.*_r/_t/_n`, `paper`, `history`.
- Hledání ve filtrech: bez ohledu na velikost písmen a diakritiku (název, typ, TF, směr, stav), shoda zvýrazněná `<mark>`, zkratka „/“, Esc vymaže, prázdný stav s radou; kombinuje se s čipy a počtem „zobrazeno X z Y“.
- Souhrn jako bento mřížka: 3 dlaždice počtů, „papír pod očekáváním“ zlatě a široká dlaždice „Nejlepší v ověření“ s R a t; na mobilu 2 sloupce.

**Ověření**: Playwright 1280 a 375 px, tmavý i světlý systémový režim, bez vodorovného posunu, bez chyb konzole (jen zablokované fonty v sandboxu); hledání „keltner“ → 3 z 25 se 3 zvýrazněními, akordeon drží max. 1 otevřený profil. Three.js nahrazen stubem (CDN ze sandboxu blokované), 3D kód beze změny. DB, kolekce `strategies`, capabilities a všechny čtvrti beze změny. Publikováno jako verze „Design 6. 11.“.

**Odloženo**
- Paleta příkazů (⌘K) pro skok na budovu ve 3D městě – nejde ověřit bez WebGL v sandboxu; hledání zatím jen v žebříčku.
- Profil strategie i v panelu laboratorní věže ve 3D (stejný obsah) – stejný důvod, ověřit až s funkčním vykreslením scény.
- Světlý režim, sparkline papírové křivky a interval spolehlivosti – důvody beze změny (viz 5. 11.).

## 2026-11-06 (večer) – redesign „chrome · neon · UFO“ na přání uživatele

**Zadání**: stránka působila rozházeně a některé údaje neseděly; vizuálně čistší, víc chrome, neon a UFO.

**Změněno**
- Jedna skleněná horní lišta s chromovým okrajem: logo (létající talíř) + nápis AGENTOWN chromovým písmem (Michroma), přepínač čtvrtí (Trade City · Žebříček · Downtown · Přehled), vpravo 3 živá čísla z databáze (aktivní strategie, papírové obchody z registru, Downtown živě v USDT).
- Odstraněno, co nesedělo: pás dnů 26. 10.–2. 11. (zastaralý), pevná čísla pokladny (0 obchodů / 3 pozice), záložka „DCA Town · brzy“, dlouhý návod přes scénu, „nabití (ukázka)“ v kartě budovy (u laboratorních věží místo něj skutečný papírový postup n/30). Texty jádra mají štítek „Stav k 27. 10.“, přehled města je bez starých dat.
- Karta budovy se ukáže až po klepnutí na budovu nebo na „Přehled“ (dřív zabírala třetinu obrazovky pořád).
- 3D: tmavší vesmírné nebe, chromové boky plošin s odrazy (RoomEnvironment jen pro kovové materiály), pod plošinami řada světel jako u talíře, radnice je chromový létající talíř se skleněnou kupolí, neonovým prstencem a světelným paprskem nad přistávací plošinou, nad městem krouží 3 malé talíře. Menší střešní nápisy.
- Žebříček a Downtown ve stejném stylu: chromové nadpisy, neonová linka, karty s chromovým okrajem.

**Ověření**: Playwright se skutečnou Three.js r160 (načtenou z GitHubu přes git, CDN je v sandboxu blokované) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled je záměrně jen tmavý), bez vodorovného posunu a bez chyb konzole. Databáze, kolekce `strategies` a `downtown`, capabilities i všechny čtvrti beze změny. Publikováno jako „Chrome · neon · UFO“.

## 2026-11-07

**Nalezené prvky**
1. Paleta příkazů (Ctrl/⌘ K): jedno místo pro hledání i akce, výsledky ve skupinách podle informační architektury a nahoře „nejlepší shoda“, ovládání jen klávesnicí – [Retool: Designing the command palette](https://retool.com/blog/designing-the-command-palette), [Superhuman: How to build a remarkable command palette](https://blog.superhuman.com/how-to-build-a-remarkable-command-palette/), [Solomon: Designing command palettes](https://solomon.io/designing-command-palettes/).
2. Porovnání položek vedle sebe: výběr 2–3 položek, zarovnané stejné údaje v řádcích, zvýraznění rozdílů a přepínač „jen rozdíly“ – [NN/g: 3 rules for better comparison tables](https://www.nngroup.com/videos/ux-rules-comparison-tables/), [Baymard: User-friendly comparison tools](https://baymard.com/blog/user-friendly-comparison-tools), [SAP Fiori: Comparison pattern](https://www.sap.com/design-system/fiori-design-web/v1-142/ui-elements/comparison-pattern/usage) (stránku se nepodařilo načíst, jen odkaz z vyhledávání).
3. Interest invokers (`interestfor`) – popovery na najetí/fokus bez JS – [MDN: Using interest invokers](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API/Using_interest_invokers).

**Zapojeno**
- Paleta příkazů: tlačítko lupy v horní liště (na desktopu „Hledat Ctrl K / ⌘ K“, na mobilu jen ikona) a zkratka Ctrl/⌘ K. Nativní `<dialog>` se skupinami Čtvrti · Jádro města · Laboratoř · Downtown a „Nejlepší shoda“ nahoře; hledání bez diakritiky se zvýrazněním `<mark>` (název, typ, TF, směr, stav, štítek Downtownu), šipky + Enter, Esc zavře, prázdný stav s radou. Výběr budovy přeletí kamerou na budovu a otevře její kartu (z interiéru nejdřív vystoupí); čtvrti otevřou žebříček / Downtown / přehled. Položky se berou z aktuálních budov, takže i z živých kolekcí `strategies` a `downtown`. (Splněno odložené z 6. 11.)
- Porovnání strategií v žebříčku: u každého řádku „+ Porovnat“ (max. 3), dole přichycený pruh s výběrem, „Zrušit výběr“ a „Porovnat vedle sebe“. Dialog s tabulkou Pravidla · Backtest (vývoj, ověření + t, závěr + t, propad, obchodů/měs.) · Papírově (n, Ø R, Σ R, úspěšnost); nejlepší hodnota v řádku zlatě ★ (u propadu nejmenší), shodné řádky ztlumené, přepínač „Jen rozdíly“. Jen z polí registru (`backtest.*`, `paper.*`, `family`, `tf`, `dir`, `status`, `exit`, `filter`, `regimes`) – nic dopočítaného navíc.
- Globální Esc nezavře žebříček, když je otevřený dialog (zavře jen dialog).

**Ověření**: Playwright se skutečnou Three.js r160 (z GitHubu přes git, CDN v sandboxu blokované) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez vodorovného posunu, bez chyb konzole (jen zablokované fonty); „keltner“ v paletě → 3 výsledky se zvýrazněním, Enter otevře kartu věže; porovnání 2 strategií → 6 nejlepších hodnot, „Jen rozdíly“ 8 řádků, tabulka se na 375 px vejde. Databáze, kolekce `strategies` a `downtown`, capabilities i všechny čtvrti beze změny. Publikováno jako „Design 7. 11.“.

**Odloženo**
- Interest invokers pro náhledy budov/strategií na najetí – MDN neuvádí stav podpory, na dotyku by byl jen záložní režim; zatím nepřidávat.
- Porovnání i pro Downtown (stejný vzor nad kolekcí `downtown`) – až podle ohlasu na porovnání v žebříčku.
- Světlý režim, sparkline papírové křivky a interval spolehlivosti – důvody beze změny (viz 5. 11.).

## 2026-11-07 (večer) – tři oddělené kupole a nápisy bez překryvů (na přání uživatele)

**Zadání**: Laboratoř a Downtown mají mít vlastní kupole; jedna velká kupole je překrývala a nápisy byly divně přeřezané.

**Změněno**
- Každá čtvrť má vlastní skleněnou kupoli: Trade City (r 80, uvnitř obrazovky žebříčku posunuté za okraj plošiny, r 61, výška 18–48), Laboratoř (fialová, střed z −152, r 62) a Downtown (červená, střed z 156, r 64). Kupole se nepřekrývají. Plošiny čtvrtí spojují dlouhé mosty s neonovým zábradlím, světly a branami LABORATOŘ / DOWNTOWN.
- Nápisy na střechách se kreslí navrch (budovy je neuříznou). Každý snímek se promítnou na obrazovku a ten s nižší prioritou, který by zakryl jiný nápis nebo horní lištu či kartu budovy, se schová. Pořadí: vybraná budova, jádro města, Downtown, Laboratoř (ověřené a papírové napřed), pak bližší. Schované nápisy nechytají kliknutí. Při čtení obrazovek žebříčku jsou nápisy budov skryté.
- Věže Laboratoře a Downtownu mají střešní nápisy se jménem a stavem. Malé talíře krouží uvnitř městské kupole nad obrazovkami. Výchozí kamera míří na město.
- Dispečer fází z Downtownu: fasáda „AI“ místo páky, vlastní myšlenky agenta (data přijdou z kolekce `downtown`).

**Ověření**: Playwright se skutečnou Three.js r160 a WebGL SwiftShader, 1280 a 375 px: bez chyb konzole, bez vodorovného posunu. Nápisy se nepřekrývají (kontrola promítnutím rohů nápisů), let na laboratorní věž z palety i „Ukázat ve městě“ v Downtownu míří na nové pozice. Paleta, porovnání i žebříček fungují. Databáze, kolekce `strategies` a `downtown` a capabilities beze změny. Publikováno jako „Tři kupole 7. 11.“.

## 2026-11-08

**Nalezené prvky**
1. Štítek čerstvosti dat („data z …“): čas brát z nejnovějšího záznamu v datech, ne z načtení stránky, mít pro každý přehled očekávanou frekvenci obnovy a neoznačovat jako živé, co živé není – [Basedash: Data freshness – how current your dashboard data really is](https://www.basedash.com/blog/data-freshness-how-current-your-dashboard-data-really-is), [Qualtrics: Dashboard data freshness](https://www.qualtrics.com/support/vocalize/dashboard-data-freshness/).
2. Relativní čas („před 3 hodinami“) u nedávných dat a přesné datum tam, kde na něm záleží – [Primer: RelativeTime guidelines](https://primer.style/product/components/relative-time/guidelines), [GitHub relative-time-element](https://github.com/github/relative-time-element/).
3. Plynulé otevírání oken a dialogů z „top layer“ jen v CSS (`@starting-style`, `transition-behavior: allow-discrete`, přechod `::backdrop`) s ohledem na `prefers-reduced-motion` – [Chrome for Developers: Animate to and from the top layer](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/animate-to-from-top-layer), [Frontend Masters: Animating the dialog element](https://frontendmasters.com/blog/animating-dialog/) (přesměrováno, nečteno).
4. CSS animace řízené posunem (`animation-timeline: view()`) – [codercops: View transitions & scroll animations 2026](https://blog.codercops.com/blog/css-view-transitions-scroll-animations-2026) (stav podpory v Safari/Firefoxu nebyl ověřen, článek s přehledem se nenačetl).

**Zapojeno**
- Štítek čerstvosti v hlavičce Downtownu: tečka + „data z D. M. RRRR HH:MM · před X hodinami“ (Intl.RelativeTimeFormat, česky), přesný čas a frekvence přepočtu v tooltipu, `<time datetime>`. Čas = nejnovější pole `updated` v kolekci `downtown`. Zelená pulzující tečka, když je stáří do 1,5× frekvence (6 h u 4hodinového přepočtu); jinak zlatý stav „Zpožděno“. Obnovuje se každou minutu. Stejný štítek je připravený v žebříčku (registr 1× denně, práh 36 h), ale ukáže se jen, když dokumenty v kolekci `strategies` dostanou pole `updated` – dnes ho nemají a datum poslední změny stavu v `history` není čas dat, takže se nic nepředstírá.
- Plynulé otevření palety příkazů, porovnání strategií (dialogy + ztmavení pozadí) a celostránkového žebříčku i Downtownu: krátké vyjetí a zprůhlednění přes `@starting-style`, jen při `prefers-reduced-motion: no-preference`. Zavření zůstává okamžité (spolehlivé i ve Firefoxu/Safari, kde přechod `display` při zavírání nefunguje).

**Ověření**: Playwright se skutečnou Three.js r160 (z GitHubu přes git, CDN v sandboxu blokované) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb konzole, bez vodorovného posunu (první verze štítku na 375 px přetékala o 137 px – opraveno zalamováním). Ze snímku z publikace štítek správně ukazuje „Zpožděno · data z 6. 11. 2026 22:55“; na živé stránce bere čas z databáze. Dialogy mají při otevření 2 běžící přechody s počáteční průhledností 0. Databáze, kolekce `strategies` a `downtown`, capabilities i všechny čtvrti beze změny. Publikováno jako „Design 8. 11.“ (verze 18).

**Odloženo**
- Animace řízené posunem (třeba odhalování karet Downtownu při posunu) – nepodařilo se ověřit podporu napříč prohlížeči; čistě dekorativní.
- Štítek čerstvosti pro žebříček – čeká na pole `updated` v kolekci `strategies` (doplnit v denní úloze, která kolekci plní; repozitář tento běh neměnil).
- Animace zavírání dialogů – vyžaduje JS záložní řešení pro Firefox/Safari; přínos malý.
- Světlý režim, sparkline papírové křivky strategií, interval spolehlivosti, porovnání pro Downtown, interest invokers – důvody beze změny (viz 5.–7. 11.).

## 2026-11-08 (večer) – statistiky jako v Downtownu pro Laboratoř a jádro (na přání uživatele)

**Zadání**: stejné statistiky jako u Downtownu u všech strategií Laboratoře i u hlavních strategií. Uživatel zvolil papírový účet 1 000 USDT s rizikem 1 % na obchod, přepínač Karty / Seznam a automatický přepočet.

**Změněno**
- Nový přepočet `research/city_accounts.py` (testy `tests/test_city_accounts.py`) a workflow „Agentown – papírové účty čtvrtí“ (`.github/workflows/city-accounts.yml`, denně 03:41 UTC po noční laboratoři) → `research/city_accounts.json`. Každá strategie: účet 1 000 USDT, riziko 1 % uzavřeného účtu na obchod, reinvestice, bez páky. Laboratoř = obchody celé historie atlasu se stejnými signály a výstupy jako papír + papír z `lab_trades.jsonl`; jádro = donchian_1d, pullback_1d (P0), pyramida (P2), ensemble (denní výnosy) + papír z `outcomes.jsonl`, `pyramid_outcomes.jsonl`, `equity_log.jsonl`. Carry, BRH a RSI(2) účet nemají (chybí zpětný test po obchodech ve stejném tvaru).
- Nová kolekce databáze `accounts` (35 dokumentů); denní úloha „Agentown – aktualizace z laboratoře“ ji teď synchronizuje spolu se `strategies`.
- Žebříček: přepínač Zobrazení Seznam / Karty (pamatuje se v prohlížeči) a v kartách přepínač Zpětný test / Papírově. Karty ve stylu Downtownu: čistě v USDT, účet, vloženo, křivka účtu, max. propad, nejdelší série ztrát (místo bankrotů a likvidací), max. účet, obchodů, výher, nejlepší/nejhorší obchod a měsíc, roky, poslední obchody, „+ Porovnat“. Řazení, filtry a hledání platí i pro karty. Jádro města má stejné karty.
- Poznámka pod kartami: zpětný test Laboratoře zahrnuje i období výběru strategie (optimistický) a složené úročení souběžných obchodů na 8 mincích dává velká čísla.

**Ověření**: pytest celé sady prošel; první běh workflow v Actions úspěšný (35 účtů). Playwright se skutečnou Three.js r160: 1280 a 375 px, tmavý i světlý režim, bez vodorovného posunu a bez chyb skriptu; hledání „keltner“ v kartách → 3 karty. Publikováno jako „Účty jako Downtown 8. 11.“ (verze 19).

## 2026-11-08 (noc) – Laboratoř jako čtvrť v horní liště (na přání uživatele)

- Nová záložka **Laboratoř** v horní liště mezi Žebříčkem a Downtownem; otevře celostránkovou čtvrť ve stylu Downtownu: štítek čerstvosti (čas přepočtu účtů), informační box, přepínač Zpětný test / Papírově, souhrn (počet účtů, v plusu, čistě dohromady, nejhlubší propad, nejvíc vydělala), karty všech strategií z registru seřazené podle čistého výsledku a pod nimi karty jádra města. „Ukázat ve městě“ přeletí kamerou na laboratorní plošinu. Laboratoř je i v paletě hledání (Ctrl K).
- Karty v Žebříčku (přepínač Seznam / Karty) zůstávají. Na mobilu je v liště 5 záložek (menší písmo, bez vodorovného posunu).
- Ověření: Playwright se skutečnou Three.js r160, 1280 a 375 px, tmavý i světlý režim, bez chyb skriptu a bez vodorovného posunu; Esc zavře čtvrť, přepnutí na Downtown ji zavře. Publikováno jako „Laboratoř v liště 8. 11.“ (verze 20).

## 2026-11-08 (noc) – 🧠 Mozek města a 4 nové kupole (na přání uživatele)

- Studie `research/experiments/brain_study.py` (pravidla stanovená předem, report `reports/brain_study.md`) prošla: vítěz „Mozek strategií“ – všechny strategie běží současně, mozek jen přesouvá váhy 1,5× / 1× / 0,5× podle fáze trhu (Sharpe testu 2,73 × 2,48 bez mozku, propad −16,5 % × −23,9 %).
- Papírový mozek `research/brain.py` (denně v workflow „Agentown – papírové účty čtvrtí“) → `research/brain.json` → kolekce `brain`, dokument `state` (synchronizuje denní úloha). Živý papír od 9. 11. 2026.
- 3D: čtyři nové kupole po stranách města s mosty – Pevnost (mint), Spořitelna (ledová), Motor (zlatá), Divočina (korálová). Věže = strategie (výška a barva podle násobku mozku, ▲ s neonovou střechou), nad kupolí nápis s podílem kapitálu a počtem ▲/▼, prstenec sílí s vahou. Paleta hledání umí přeletět ke každé kupoli.
- Horní lišta: nová záložka **Mozek** – fáze trhu (trend · pohyb · volatilita), pruh rozdělení kapitálu mezi kupole, Zpětný test od 2024 / Papírově živě, souhrn a karty účtu mozku a „všechno pořád“, kupole se čtvrtěmi (styl) a u každé strategie násobek a váha. Na mobilu se lišta se 6 záložkami posouvá do strany (stránka ne). Kamera se odsune až na 520.
- Ověření: Playwright se skutečnou Three.js r160, 1280 a 375 px, tmavý i světlý režim, bez chyb a bez vodorovného posunu stránky; přehled „Ukázat kupole“ ukáže všech 7 kupolí. Publikováno jako „Mozek a 4 kupole 8. 11.“ (verze 21).

## 2026-11-08 (noc) – 🤖 AI Lab: strategie vymyšlené AI (na přání uživatele)

- `research/ai_lab.py` (pravidla stanovená předem, report `reports/ai_lab.md`, workflow „AI Lab – strategie vymyšlené AI“ denně 04:29 UTC): čtyři vlastní nápady Clauda (Ozvěna BTC – lead-lag, Tichý průraz, Hodiny trhu, Rotace síly) a evoluce pravidel (4 340 vyzkoušených, fitness jen 2019–2023, vítěz zamčený v `research/ai_lab_genome.json`). Testem prošel jen vítěz evoluce; z 30 nejlepších pravidel evoluce prošlo ověřením 6, z 30 náhodných 0. Opravy po prvním běhu: vyřazení obchodů se stopem < 0,1 % (chyba dat) a klíč hodin u Hodin trhu.
- Agentown: záložka **AI Lab**, kupole s rotujícím „neuronovým jádrem“ za Laboratoří (most z laboratorní plošiny), věže = strategie (prošlé zeleně), nápis s počtem prošlých. Čtvrť: přepínač „Od 2024 (mimo učení)“ / „Papírově živě“, souhrn, karty účtů s pravidly a tabulkou učení / ověření / závěr, sekce Evoluce (počty, kontrola náhodou, top 10 pravidel). Kolekce `ailab`, dokument `state` (synchronizuje denní úloha).
- Ověření: Playwright se skutečnou Three.js r160, 1280 a 375 px, tmavý i světlý režim, bez chyb a bez vodorovného posunu. Publikováno jako „AI Lab 8. 11.“ (verze 22).

## 2026-11-09 – ▶ Prohlídka Agentownem (na přání uživatele)

- Tlačítko ▶ Prohlídka v horní liště (na mobilu a užším desktopu jen ikona). Kamera postupně přeletí 11 zastávek: celé město, Trade City, Laboratoř, AI Lab, Mozek, kupole Pevnost / Spořitelna / Motor / Divočina, Downtown a závěr. U každé skleněná karta v barvě čtvrti: krok x/11 s ukazatelem postupu, nadpis, popis co zóna dělá a obsahuje (počty a fáze trhu z živých dat), 2–4 body a tlačítko „Otevřít …“ pro danou čtvrť. Ovládání Zpět / Další, šipky, Esc; na mobilu spodní karta a kamera se posune, aby zóna byla nad kartou.
- Ověření: Playwright se skutečnou Three.js r160, 1280 a 375 px, tmavý i světlý režim: všech 11 kroků, bez chyb a bez vodorovného posunu; „Otevřít“ zavře prohlídku a otevře čtvrť. Publikováno jako „Prohlídka 9. 11.“ (verze 23).

## 2026-11-09 – 🤖 AI Lab jako průběžná laboratoř (na přání uživatele)

- `research/ai_lab.py --round` (workflow „AI Lab“ každou noc 02:13 UTC): jedno nové kolo evoluce se střídavým zaměřením (vše · jen short · rychlé 2–8 h · pomalé 16–32 h · jen long), přísný test (IS > 0, OOS t ≥ 2,5, HOLDOUT t ≥ 1, kolo musí porazit náhodnou kontrolu), registr max. 10 strategií z kol (`research/ai_rounds.json`), při přidání karta do Telegramu. Pravidla stanovená předem, doplněná do hlavičky skriptu.
- Kolo 1 (9. 11., „vše“): 4 204 pravidel, ověřením prošlo 22/30 (náhodných 1/30), přísným testem žádné → nic nepřidáno.
- Agentown: v AI Labu nová sekce „Průběžný výzkum · každou noc nové kolo“ (počet kol, obsazenost registru, zaměření dalšího kola, seznam kol s výsledkem); nové strategie z kol se automaticky objeví jako karty i věže v kupoli. Publikováno jako „AI Lab výzkum 9. 11.“ (verze 24).

## 2026-11-09 (denní běh designéra)

**Nalezené prvky**
1. Proud událostí (activity feed) s oddělovači dnů, slučováním souvisejících událostí („4 změny“), relativním časem s přesným časem na najetí, filtry podle aktéra a typu a navrženým prázdným stavem i koncem historie („Začátek historie“) – [SaaS UI: Activity feed & audit log UX patterns (7/2026)](https://www.saasui.design/blog/saas-activity-feed-audit-log-ux-patterns), [Stream: Activity feed design](https://getstream.io/blog/activity-feed-design/) (starší, 2017: model aktér–sloveso–objekt, agregované proudy, nulový stav).
2. Deep linking: každý stav, ke kterému se chce člověk vrátit, má mít vlastní adresu (identita v cestě, filtry v query, pozice ve fragmentu) – [Pattern Playground: Deep linking](https://pattern-playground.onrender.com/patterns/deep-linking).
3. CSS anchor positioning je od Firefoxu 147 „Baseline newly available“ (tooltipy a popovery ukotvené k prvku bez JS) – [web.dev: New to the web platform in January 2026](https://web.dev/blog/web-platform-01-2026) (tabulka verzí na stránce nesedí s textem, ověřit na MDN).

**Zapojeno – 📜 Kronika města** (nová záložka v horní liště mezi Downtownem a Přehledem, i v paletě Ctrl K)
- Celostránková čtvrť ve stylu ostatních (oranžovo-magentová linka): štítek čerstvosti (nejnovější `updated` z účtů, Downtownu, AI Labu a Mozku), informační box, souhrn 7 dní (počet papírových obchodů, čistě v USDT + výhry, poslední událost).
- Proud událostí nejnovější nahoře, oddělovače dnů (Dnes / Včera / den v týdnu, přichycené při posunu), časová osa s ikonou podle typu a barvou čtvrti. Typy: uzavřené papírové obchody (`live.last_trades` z kolekcí `accounts`, `downtown`, `ailab`, `brain`), otevřené pozice (`live.open`), změny stavu strategií (`history` v `strategies`), kola výzkumu AI (`ailab.research.rounds`) a spuštění papíru (`live.start`, jedna událost za čtvrť a den).
- Obchody jedné strategie z jednoho dne jsou sloučené („uzavřela 2 obchody · −11,64 USDT“) s rozbalovacím rozpisem. Relativní čas, přesný čas v `<time title>`. Filtrovací čipy Čtvrť × Typ s počty (prázdné kombinace vypnuté), stránkování po 14 dnech, konec „Začátek kroniky“, prázdné stavy. „Otevřít <čtvrť> →“ u každé události. Zpětné testy se nezobrazují, nic se nedopočítává navíc.
- Překreslí se při nových datech z databáze; otevření jiné čtvrti, prohlídky nebo Esc kroniku zavře.

**Ověření**: Playwright se skutečnou Three.js r160 (z GitHubu přes git, CDN v sandboxu blokované) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb konzole, bez vodorovného posunu; ze snímku dat 56 událostí ve 12 dnech, filtr Laboratoř → 48, „Otevřít“ otevře správnou čtvrť, Esc zavře. Opraveno při kontrole: nadpisy dnů přebíjelo pravidlo `.board h3`, tlačítka „Otevřít“ byla roztažená přes celou šířku. Databáze (stejné kolekce a čtení), capabilities i všechny čtvrti beze změny. Publikováno jako „Design 9. 11.“ (verze 25).

**Odloženo**
- Deep linking (např. `#kronika`, `#lab/<strategie>`) – stránka běží ve vloženém rámci claude.ai, adresu rámce uživatel nevidí ani nesdílí; bez ověření, že fragment projde, nemá smysl.
- Anchor positioning pro náhledy v Kronice/žebříčku – Safari podporu ověřit na MDN; zatím stačí `title`.
- Světlý režim, sparkline papírové křivky strategií, interval spolehlivosti, porovnání pro Downtown, interest invokers, animace řízené posunem – důvody beze změny (viz 5.–8. 11.).

## 2026-11-09 (večer) – 💰 $1M Future: simulace dvou let (na přání uživatele)

- Zadání: „představ si, že Agentown děláme už 2 roky a máme silné strategie – nasimuluj tu budoucnost“, kupole „$1M Future“. Výsledky se nevymýšlejí: `research/future_lab.py` (pravidla stanovená předem v hlavičce, testy `tests/test_future_lab.py`, workflow „$1M Future – simulace dvou let“, 12 paralelních úloh) spouští skutečný postup AI Labu: (A) **stroj času** – 24 měsíčních kol od 9. 11. 2024, každé vidí jen minulost, strategie obchodují až od přidání; (B) **zrychlená budoucnost** – 48 kol jen na datech do 9. 11. 2025 (t ≥ 3) a jeden závěrečný test na posledním roce. Výsledky `research/future_lab.json`, `reports/future_lab.md`, kola `research/future_rounds/`.
- Výsledek (poctivě): A – výzkum by přidal 11 strategií (t v ověření 2,69–4,74), naostro kladný průměr 7/11, průkazně jen 1; fond A (riziko 0,5 %/obchod, všechny strategie najednou) $46 z $1 000, BTC drž −2,3 %. B – 132 pravidel prošlo přísným testem, vybraných 10 mělo na závěrečném roce záporný průměr ve všech 10 případech, fond B Ø −0,08 R (t −5,5) → $12; 9/10 pravidel je „long vysoko nad EMA200“ (sázka na pokračující růst), BTC za ten rok −28,5 %.
- Agentown: záložka **$1M Future** a zlatá kupole s rotující mincí „$“ (vpravo za Laboratoří, most z laboratorní plošiny), věže = strategie obou simulací. Čtvrť: přepínač Stroj času / Zrychlená budoucnost, hlavní karta fondu s křivkou proti BTC drž (log), „Cesta k $1 000 000“ (log stupnice, přepočet tempa jen s jasným štítkem – teď „zatím ne“), box „Co simulace ukázala“ + hypotézy k testu (test v růstu i poklesu zvlášť, strop souběžného rizika fondu – nic se neměnilo), souhrn, karty strategií (účet $1 000, pravidlo, tabulka ověření × naostro / závěrečný test), časová osa 24 kol, mřížka 48 kol. Ceny v $. Paleta hledání umí otevřít $1M Future. Data jsou ve snímku stránky (simulace se nepřepočítává; kolekce `future` se čte, pokud vznikne).
- Ověření: Playwright se skutečnou Three.js r160, 1280 a 375 px, tmavý i světlý režim: bez chyb, bez vodorovného posunu; horní lišta s 9 záložkami na 1280 px bez překryvu (pod 1480 px skryté číslo Downtownu). Esc zavře, přepnutí čtvrtí funguje. Publikováno jako „$1M Future 9. 11.“ (verze 26).

## 2026-11-10 (denní běh designéra)

**Nalezené prvky**
1. Kalendářová mapa aktivity (GitHub styl: týdny × dny, 4–5 úrovní barvy, legenda „méně → více“, tooltip s počtem) – [21st.dev: React heatmap calendar components](https://21st.dev/blog/react-heatmap-calendar-components), [assistant-ui: Heat graph](https://www.assistant-ui.com/elements/heat-graph), [techinterview.org: Build a GitHub-style activity heatmap](https://www.techinterview.org/post/3233475390/build-github-style-activity-heatmap/).
2. Teplotní mapa výnosů po obdobích (řádek = strategie, sloupec = rok/měsíc, divergentní barva zisk/ztráta) z quant tearsheetů – [QuantStats (PyPI)](https://pypi.org/project/quantstats/).
3. Plynulé „dojetí“ čísla při změně hodnoty (animated number transitions) – [NumberFlow transitions (21st.dev)](https://21st.dev/@barvian/components/number-flow-transitions), [Rails Blocks: Animated number](https://railsblocks.com/docs/animated-number.md).
4. Deterministické generované avatary z názvu (gradient/hash) pro profily – [Reflex UI: gradient profile](https://www.mintlify.com/reflex-dev/reflex-ui/components/gradient-profile), [Hashvatar](https://aiuxplayground.com/playground/hashvatar-com).
5. Přehled klávesových zkratek na „?“ – [UI-Patterns: Keyboard shortcuts](https://ui-patterns.com/patterns/keyboard-shortcuts), [Salt DS: Keyboard shortcuts](https://main.saltdesignsystem.com/salt/patterns/keyboard-shortcuts).

**Zapojeno**
- Laboratoř: nová sekce „Rok po roku · výnos účtu v zpětném testu“ – tabulka účet × rok z pole `backtest.years` kolekce `accounts` (Laboratoř i jádro města), barva mint/korál podle logaritmu výnosu, čísla v % (k = tisíce), spodní řádek „v plusu X/Y“ za každý rok, šrafování = účet ještě neběžel, roky s méně než čtvrtinou účtů vynechané (s poznámkou). Prvních 12 podle čistého zisku, tlačítko „Zobrazit všech N účtů“. Na mobilu jméno nad řádkem buněk, 8 sloupců bez vodorovného posunu.
- Kronika: „Aktivita města · 8 týdnů“ – mřížka Po–Ne × týdny z událostí kroniky (respektuje filtry čtvrti a typu), 5 úrovní jantarové, dnešek s bílým rámečkem, popisek s počtem událostí a papírovým P/L dne; klepnutí skočí na den v proudu (dočte starší dny, když jsou skryté).
- Horní lišta: počty strategií, papírových obchodů a Downtown USDT při nové hodnotě z databáze plynule dojedou (700 ms, bez animace při `prefers-reduced-motion`).
- Ověření: Playwright 1280 a 375 px, tmavý i světlý režim, bez chyb skriptu a bez vodorovného posunu. Three.js z CDN v sandboxu nešla načíst (jsdelivr blokovaný), proto test se zástupným modulem – 3D scéna se tento běh neověřovala, změny se jí netýkají. Publikováno jako „Design 10. 11.“ (verze 27).

**Odloženo**
- Generované avatary strategií – hezké pro profily, ale přidaly by jen dekoraci bez dat; zvážit, až budou samostatné profily agentů.
- Přehled zkratek na „?“ – zkratek je zatím málo (Ctrl K, /, Esc), stačí patička palety příkazů.
- Mapa výnosů po měsících – v kolekci je jen `years` a řídká křivka `curve`; měsíční výnos by se musel dopočítávat z křivky.
- Světlý režim, sparkline papírové křivky strategií, interval spolehlivosti, porovnání pro Downtown, interest invokers, animace řízené posunem, deep linking – důvody beze změny (viz 5.–9. 11.).

## 2026-11-11 (denní běh designéra)

**Nalezené prvky**
1. Žebříček s trendem pořadí – u každé položky šipka ▲/▼ o kolik míst se posunula a zvýraznění nováčků – [shadcnblocks: Leaderboard with Trends](https://www.shadcnblocks.com/block/leaderboard3), [shadcn.io: Stats leaderboard with delta](https://www.shadcn.io/blocks/stats-leaderboard-with-delta), [UI-Patterns: Leaderboard](https://ui-patterns.com/patterns/leaderboard); otázka „jak se pořadí změnilo od minula“ – [PlayFab community](https://community.playfab.com/answers/24129/view.html), [CityStrides: Leaderboard rank change](https://community.citystrides.com/t/leaderboard-rank-change/29803).
2. Pilulka „nové položky“ v živém proudu: nové záznamy nepřeskočí čtenáři pod rukama, nahoře se objeví „↑ N nových“ a klepnutí vrátí nahoru – [21st.dev: New items pill](https://21st.dev/@ddoemonn/components/new-items-pill), [UX StackExchange: indikace nových položek v živém feedu](https://ux.stackexchange.com/questions/149353/approaches-to-indicate-and-handle-new-items-from-websocket-on-a-live-news-feed), [techinterview.org: Frontend real-time UX – liveness indicators](https://www.techinterview.org/post/3233475354/frontend-real-time-ux-liveness-activity-saving/).
3. Spodní navigační lišta na mobilu s položkou „Více“ v bottom sheetu – [UXPin: Mobile navigation (2026)](https://www.uxpin.com/studio/blog/mobile-navigation-examples/), [Design Studio: Mobile navigation UX (2026)](https://www.designstudiouiux.com/blog/mobile-navigation-ux/).

**Zapojeno – 👋 Od minulé návštěvy** (pamatuje si jen tento prohlížeč, `localStorage` klíč `agentown-seen-v1`; návštěva = sezení s pauzou < 1 h)
- Žebříček: pruh „Od minulé návštěvy · datum · před X“ se součty (výš / níž / nové / +N papírových obchodů / změny stavu) a čipem „Jen změněné“ (počet v čipu). U pořadí šipka ▲N / ▼N podle celkového pořadí pro zvolené řazení (tooltip „minule 4., teď 1.“), štítek „nová“, čip „+N obch.“ a „dřív <stav>“. Při první návštěvě jen vysvětlení, co se příště objeví.
- Kronika: události, které při minulé návštěvě v datech nebyly (porovnání otisků událostí, ne času – zachytí i pozdě synchronizované obchody), mají štítek NOVÉ a zvýrazněnou ikonu; čára „tady jste minule skončili“ a věta s počtem nových záznamů. Když při otevřené kronice přijdou z databáze nová data a čtenář je níž, nahoře se ukáže pilulka „↑ N nových událostí“ (klepnutím nahoru).
- Nic se nedopočítává ani nevymýšlí: porovnávají se jen data z databáze (`strategies` – pořadí, `paper.n`, `status`; kronika ze stejných kolekcí jako dosud). Kolekce, pole, zápisy i capabilities beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (z GitHubu, CDN v sandboxu blokované) a mockem databáze, 1280 a 375 px, tmavý i světlý systémový režim: bez chyb skriptu, bez vodorovného posunu; simulovaná minulá návštěva → ▲3 / ▼3 / nová / dřív ověřeno, „Jen změněné“ 4 z 25, v Kronice 4× NOVÉ + čára; nový obchod z mocku databáze při posunuté kronice → pilulka „↑ 1 nová událost“, klepnutí vrátí nahoru. Publikováno jako „Design 11. 11.“ (verze 28).

**Odloženo**
- Spodní navigace na mobilu – zásah do 3D ovládání a spodních karet (prohlídka, karta budovy), potřebuje samostatný test s živou scénou na telefonu.
- Generované avatary, přehled zkratek „?“, měsíční mapa výnosů, světlý režim, sparkline, interval spolehlivosti, porovnání pro Downtown, interest invokers, animace řízené posunem, deep linking – důvody beze změny (viz 5.–10. 11.).

## 2026-11-12 (denní běh designéra)

**Nalezené prvky**
1. Žebříček/profil obchodníka: výnos za stejné období pro všechny a **max. propad hned vedle výnosu ve stejné velikosti**, upozornění na minulé výsledky přímo na kartě (ne v patičce), žádné FOMO prvky u peněz – [VP0: Copy-trading leaderboard UI (6/2026)](https://vp0.com/blogs/copy-trading-leaderboard-ui-react-native) (blog prodejce, brát jako názor).
2. Animace řízené posunem (`animation-timeline: view()`) jsou od Firefoxu 159 „Baseline newly available“ (Chrome 115, Safari 26) – [web.dev: New to the web platform in October 2026](https://web.dev/blog/web-platform-10-2026). Tím padá důvod odkladu z 8. 11.
3. Investiční dashboardy: šipky/znaménko vedle barvy (nezávislé na barvě), přepínač částka × %, „chvíle poklesu“ (začít vloženým kapitálem, méně křiklavé červené), sparkline na kartě – [Lollypop: Investment dashboard UX guide (5/2026, akt. 11/2026)](https://lollypop.design/blog/2026/may/investment-dashboard-ux-design-guide/).
4. Profilová stránka: iniciály místo fotky, sekce v záložkách/akordeonech, hlavní akce v dosahu palce – [UXPin: Profile page UI design (2026)](https://www.uxpin.com/studio/blog/profile-page-ui-design/).

**Zapojeno**
- **Výnos × riziko na každé kartě účtu** (Laboratoř, Žebříček – Karty, AI Lab, Mozek, $1M Future, Downtown): nahoře dvojice stejně velkých čísel „Čistě +X USDT · ±Y % vkladu“ a „Max. propad −Z %“ (propad pod −50 % korálově). Procento vkladu = `net / deposited` z dat, nic jiného se nedopočítává. „Max. propad“ se z mřížky údajů přesunul nahoru, na jeho místo „Účet teď“.
- **Štítek režimu přímo na kartě**: „zpětný test · historie, ne slib“ (fialový), „papír živě“ (mint), „simulace“ (zlatý) podle přepínače čtvrti; pod ním „vloženo celkem“.
- **Odhalení karet při posunu** ve čtvrtích (karty účtů, kupole Mozku, řádky žebříčku): jemné vyjetí z 25 % průhlednosti, jen při `@supports (animation-timeline: view())` a `prefers-reduced-motion: no-preference`; karty viditelné při otevření jsou hned plně vidět.

**Ověření**: Playwright se skutečnou Three.js r160 (z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (jen zablokované fonty), bez vodorovného posunu ve všech 5 čtvrtích s kartami, žádná dvojice výnos × riziko nepřetéká. Opraveno při kontrole: obří procenta („+582889,7 %“) se lámala – nad 1 000 % se zaokrouhlují s mezerou tisíců. Databáze (kolekce a čtení), capabilities i všechny čtvrti beze změny. Publikováno jako „Design 12. 11.“ (verze 29).

**Odloženo**
- Výběr období (30 d / 90 d / 1 rok) stejný pro všechny – v datech jsou jen `years` a řídká `curve`; výnos za klouzavé období by se musel dopočítávat z křivky.
- Přepínač USDT × % pro celou čtvrť – s dvojicí výnos × riziko je % vidět vždy; zvážit podle ohlasu.
- Iniciály/avatary a profil v záložkách – stejný důvod jako 10. 11. (dekorace bez dat, až budou samostatné profily agentů).
- Spodní navigace na mobilu, přehled zkratek „?“, měsíční mapa výnosů, světlý režim, interval spolehlivosti, porovnání pro Downtown, interest invokers, deep linking – důvody beze změny (viz 5.–11. 11.).

## 2026-11-13 (denní běh designéra)

**Nalezené prvky**
1. Pás historie jako u stavových stránek („uptime ribbon“): řada sloupců za období, procházení ukazatelem nebo šipkami s detailem každého dne – [21st.dev: Uptime Ribbon](https://21st.dev/@ham7a311/components/uptime-ribbon.md), [Atlassian Statuspage: Display historical uptime of components](https://support.atlassian.com/statuspage/docs/display-historical-uptime-of-components).
2. Pás musí ukazovat jen naměřená data, ne vybraný příběh („measured, not published“), stav „zahřívá se“ místo předčasně zelené – [DEV: The status page you can't fake](https://dev.to/slima4/the-status-page-you-cant-fake-measured-uptime-not-published-ckp), [DEV: Status page best practices in 2026](https://dev.to/jensonhirst/status-page-best-practices-in-2026-5885) (článek prodejce).
3. Sportovní „forma“ (posledních 5 výsledků jako V/R/P odznaky) a kritika, že krátká série je hlavně šum – [Sportmonks: Latest matches widget](https://docs.sportmonks.com/v3/football-widgets/our-widgets/team-widgets/latest-matches), [Five-game form is noise wearing a trend line (6/2026)](https://adsense-7r1.pages.dev/articles/five-game-form-is-noise-wearing-a-trend-line) (názorový článek).
4. Sticky hlavičky, které se při přichycení změní, přes `@container scroll-state(stuck: top)` – [Chrome for Developers: State-aware sticky headers (akt. 8. 11. 2026)](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-atoms/state-aware-sticky-headers), [MDN: Container scroll-state queries](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_conditional_rules/Container_scroll-state_queries).

**Zapojeno – 📊 Forma: pás posledních obchodů** (na každé kartě účtu s jednotlivými obchody: Laboratoř, Žebříček – Karty, AI Lab, Mozek, $1M Future, Downtown)
- Sloupce z pole `last_trades` (až 12 obchodů, starší vlevo → novější vpravo): zisk nad osou mint, ztráta pod osou korálová (tvar nezávislý na barvě), výška = velikost obchodu (R, u Downtownu % marže, poměrně k největšímu v pásu). Nahoře ▲ výher · ▼ ztrát · Σ USDT jen za zobrazené obchody.
- Procházení: najetí myší / klepnutí na sloupec nebo fokus + ← → Home End; řádek pod pásem ukáže „2/12 · datum · mince směr · ±USDT (R)“, ostatní sloupce ztlumené. Přístupnost: `role="slider"` s `aria-valuetext`.
- Poctivě pod pásem: „Krátká série je z velké části náhoda – o strategii víc řekne celý účet výše.“ Pás se ukáže až od 2 obchodů; denní účty (Ensemble, mozek po dnech) ho nemají. Malé částky v detailu na 2 desetinná místa. Seznam „Poslední obchody“ zůstává.

**Ověření**: Playwright se skutečnou Three.js r160 (z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (jen zablokované fonty), bez vodorovného posunu v Downtownu, Laboratoři, AI Labu, Mozku a $1M Future; najetí i šipky přepínají detail. Opraveno při kontrole: popisek osy se překrýval (zkrácen), „+0 USDT“ u drobných obchodů (teď „+0,32“). Databáze (kolekce, pole, čtení), capabilities, čtvrti i 3D město beze změny. Publikováno jako „Design 13. 11.“ (verze 30).

**Odloženo**
- Hlavičky dnů v Kronice se stavem „přichyceno“ (scroll-state) – už mají plné pozadí, přínos malý; podporu napříč prohlížeči nešlo z MDN ověřit.
- Stav „zahřívá se“ pro nové papírové účty – štítek „malý vzorek“ pod 30 obchodů už v žebříčku je; zvážit sjednocení na kartách.
- Spodní navigace na mobilu, avatary, přehled zkratek „?“, měsíční mapa výnosů, výběr období, světlý režim, interval spolehlivosti, porovnání pro Downtown, interest invokers, deep linking – důvody beze změny (viz 5.–12. 11.).

## 2026-11-14 (denní běh designéra)

**Nalezené prvky**
1. Žebříček bez chybových úseček klame: ke každému skóre ukázat interval (tečka = odhad, čárka = 95% interval) a strategie s překrývajícími se intervaly brát jako jeden shluk, ne jako stupně vítězů – [Transpose: The leaderboard has no error bars (6/2026)](https://transpose-guide.pages.dev/articles/posts/the-leaderboard-has-no-error-bars/).
2. Rozptyl pořadí („rank spread“): vedle pořadí rozsah, jaké pořadí položka může mít podle intervalů, ± u skóre – [Arena Help Center: How to see AI rankings in Arena leaderboards](https://help.arena.ai/articles/7011479247-how-to-see-ai-rankings-in-arena-leaderboards-2-0-wip), [arXiv 2606.08679: Rank Intervals for Leaderboards (6/2026)](https://arxiv.org/html/2606.08679v1) (pořadí jako rozsah [nejlepší, nejhorší], shody jako „rank sets“).
3. Správa agentů: karta agenta s identitou, zdrojem, schopnostmi a stavem „na jeden pohled“, filtr podle stavu/schopnosti – [Cloudscape: Agent management pattern (6/2026)](https://cloudscape.design/gen-ai/patterns/agent-management/).
4. Prázdné / nedostatečné stavy dat na dashboardech (vysvětlit, proč číslo chybí, místo nuly) – [DEV: How we refactored three empty states out of a production dashboard](https://dev.to/137foundry/how-we-refactored-three-empty-states-out-of-a-production-dashboard-4gef) (jen z vyhledávání, nečteno).

**Zapojeno – 📏 nejistota v Žebříčku** (splněno odložené „interval spolehlivosti“ z 5. 11.: směrodatná chyba jde spočítat přímo z dat jako R / t)
- Řazení Ověření a Závěrečný test: místo prostého pruhu „whisker“ – tečka = R na obchod, čárka = 95% interval R ± 1,96 × R/t (z polí `backtest.oos_r/oos_t`, `hold_r/hold_t`), společná stupnice pro všechny řádky s čárou nuly. Interval nad nulou mint, pod nulou korál, přes nulu zlatě s textem „zahrnuje 0“. Řazení Papírově zůstává s pruhem (papír má malé vzorky).
- Rozptyl pořadí pod číslem pořadí (např. „1–6“): výš strategii předběhnou jen ty, jejichž celý interval leží nad jejím. Když se překrývají všechny (dnes v ověření všech 25), místo 25 stejných štítků jeden box „Pořadí je zatím orientační … kterákoli může být 1. i 25.“.
- Dlaždice „Nejlepší v ověření“: 95% interval a „od dalších N se zatím průkazně neliší“. V profilu strategie nový sloupec „95 %“ pro ověření a závěr. Poznámka pod žebříčkem vysvětluje výpočet a omezení (překryv intervalů není párový test; výběr z mnoha zkoušených strategií nejistotu ještě zvětšuje).

**Ověření**: Playwright se skutečnou Three.js r160 (z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (jen zablokované fonty), bez vodorovného posunu; 25 intervalů v seznamu, přepínání řazení funguje. Databáze (kolekce, pole, čtení), capabilities, čtvrti i 3D město beze změny. Publikováno jako „Design 14. 11.“ (verze 31).

**Odloženo**
- Interval i pro papír – `paper.t` je u 1–9 obchodů nespolehlivé (např. −80); dát, až budou účty mít ≥ 30 obchodů.
- Karta agenta podle Cloudscape (identita, zdroj, schopnosti, stav) – sedí na samostatné profily agentů, které zatím nejsou (viz avatary 10. 11.).
- Spodní navigace na mobilu, avatary, přehled zkratek „?“, měsíční mapa výnosů, výběr období, světlý režim, porovnání pro Downtown, interest invokers, deep linking, stav „zahřívá se“ – důvody beze změny (viz 5.–13. 11.).

## 2026-11-15 (denní běh designéra)

**Nalezené prvky**
1. Vysvětlivka pojmu („definition tooltip“): pojem podtržený tečkami, na najetí nebo klepnutí krátká definice v bublině, Tab ukáže, Esc zavře; bublina nemá zakrývat sousední text a nemá obsahovat ovládací prvky – [Carbon Design System: Tooltip – definition tooltip](https://carbondesignsystem.com/components/tooltip/usage/), [Hightouch UI: Definition](https://ui.hightouch.com/components/definition) (místo opakovaných ikon „i“ u záhlaví tabulek), [Cloudflare style guide: Glossary tooltip](https://developers.cloudflare.com/style-guide/build-the-page/components/glossary-tooltip/) (jeden slovník pojmů pro celý web).
2. Hvězdička „oblíbené / sledované“: hvězda u položky v seznamu i v detailu, osobní pro každého uživatele, sledované nahoře nebo ve vlastním filtru – [Netlify: Star your favorite sites](https://www.netlify.com/blog/star-your-favorite-netlify-sites-to-find-them-faster.md), [UI-Patterns: Favorites](https://ui-patterns.com/patterns/favorites).
3. Rozlišení připnout × uložit × oblíbit × označit (připnutí = pozice, oblíbení = osobní výběr bez termínu) – [UX Collective: Pinning is not saving…](https://uxdesign.cc/pinning-is-not-saving-saving-is-not-favoriting-favoriting-is-not-flagging-c3941c444bd5) (názorový článek).

**Zapojeno**
- **⭐ Sledované strategie** (Žebříček): hvězdička u každé strategie v seznamu (☆/★, `aria-pressed`), čip „★ Jen sledované“ s počtem ve filtrech; filtr platí i pro zobrazení Karty. Pamatuje si jen tento prohlížeč (`localStorage` klíč `agentown-stars-v1`), pořadí žebříčku se nemění – sledované se jen dají odfiltrovat (podle bodu 3: oblíbení, ne připnutí).
- **📖 Vysvětlivky pojmů**: jeden slovník (R, t, 95% interval, vývoj, ověření, závěrečný test, papírově, max. propad, čekáno × papír, forma) a pojmy podtržené tečkami v záhlaví žebříčku, ve sloupci Backtest, v bloku „čekáno × papír“, v tabulce testů profilu a na kartách účtů (Max. propad, Forma) ve všech čtvrtích s kartami. Klepnutí (dotyk) nebo najetí myší / fokus klávesnicí ukáže definici v bublině (Popover API, záložní režim bez něj), bublina primárně nad pojmem, aby nezakryla hodnotu; Esc zavře jen bublinu, ne čtvrť. Definice popisují metodiku, žádná čísla.
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu, bez vodorovného posunu; 2 hvězdičky → čip „Jen sledované 2“ → „zobrazeno 2 z 25“, po obnovení stránky zůstanou; bublina se vejde do 375 px, Esc ji zavře a žebříček zůstane otevřený; v Kartách 57 pojmů. Opraveno při kontrole: bublina pod pojmem zakrývala hodnotu „Max. propad“ – přesunuta nad pojem. Publikováno jako „Design 15. 11.“ (verze 32).

**Odloženo**
- Hvězdička přímo na kartách účtů a sledované v paletě příkazů (Ctrl K) – filtr už na Karty působí; přidat, pokud se hvězdičky ujmou.
- Řazení „sledované nahoru“ (vzor Netlify) – rozbilo by význam čísla pořadí; proto jen filtr.
- Spodní navigace na mobilu, avatary, přehled zkratek „?“, měsíční mapa výnosů, výběr období, světlý režim, porovnání pro Downtown, interest invokers, deep linking, stav „zahřívá se“ – důvody beze změny (viz 5.–14. 11.).

## 2026-11-16 (denní běh designéra)

**Nalezené prvky**
1. Graf „pod vodou“ (underwater): pokles od dosavadního vrcholu v čase; mělké úseky u nuly jsou zdravé, hluboká koryta = rizikové události; vedle max. propadu sledovat i dobu zotavení a celkovou dobu pod vrcholem – [MetricGate: Drawdown analysis (2/2025)](https://metricgate.com/docs/drawdown-analysis/), [Sling Academy: Visualizing drawdowns and underwater curves with QuantStats (12/2024)](https://www.slingacademy.com/article/visualizing-drawdowns-and-underwater-curves-with-quantstats/).
2. „Nejširší jezero“ – kromě nejhlubšího propadu zvýraznit nejdelší dobu pod vrcholem (high-water mark) – [Gregory Gundersen: Visualizing drawdown (2021)](https://www.gregorygundersen.com/blog/2021/08/27/drawdown/); hotová komponenta pro inspiraci – [21st.dev: Drawdown chart](https://21st.dev/@isaiahbjork/components/bjork-drawdown-chart.md) (bez návodu, jen ukázka).
3. Anatomie KPI karty: hodnota + srovnání se slovně uvedeným obdobím, směr šipky oddělený od barvy „dobré/špatné“, sparkline jen jako doplněk, rozlišit „zatím bez dat“ × skutečnou nulu × chybu načtení, kostra místo skoku při načítání – [SaaS UI: KPI card UX patterns (7/2026)](https://www.saasui.design/blog/saas-metric-kpi-card-ux-patterns).

**Zapojeno – 🌊 Pod vodou na každé kartě účtu** (Laboratoř, Žebříček – Karty, AI Lab, Mozek, $1M Future, Downtown – všude přes stejnou kartu)
- Pod křivkou účtu nový pruh: korálová plocha = o kolik % byl účet v každém bodě pod dosavadním vrcholem (osa nahoře = vrchol), zlatě podbarvený a čárkovaně ohraničený nejdelší úsek pod vrcholem.
- Hlavička: „Pod vodou · teď −X %“ (nebo „na vrcholu“ mint) a „nejdelší pod vrcholem N měs. (od – do / dosud)“. Pod pruhem nejhlubší bod křivky s datem; najetí myší / klepnutí ukáže den a hloubku (svislá čára, `aria-live`).
- Vše jen z pole `curve` (body po ~9 dnech). Ověřeno na snímku dat: nejhlubší bod křivky je u všech účtů stejný nebo o něco mělčí než přesný `max_dd_pct` (např. −37,0 × −40,6 %), proto vysvětlivka „Pod vodou“ ve slovníku pojmů říká, že přesné číslo je Max. propad nahoře. Kde se během křivky dokládalo (Downtown po bankrotech) nebo má křivka < 3 body, pruh se nezobrazí – dokládky by hloubku zkreslily.
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu, bez vodorovného posunu; Laboratoř 35 pruhů, Downtown 2 (ostatní mají dokládky), najetí ukáže den, vysvětlivka se otevře. Publikováno jako „Design 16. 11.“ (verze 33).

**Odloženo**
- Kostra (skeleton) při načítání a rozlišení „bez dat × nula × chyba“ (bod 3) – karty se kreslí ze snímku v publikaci, takže prázdné načítání téměř nenastává; prázdné stavy už mají vlastní text.
- Tabulka 5 největších propadů a doba zotavení zvlášť – z řídké křivky by data zotavení byla jen přibližná; zvážit, až bude přesná křivka z obchodů.
- Spodní navigace na mobilu, avatary, přehled zkratek „?“, měsíční mapa výnosů, výběr období, světlý režim, porovnání pro Downtown, interest invokers, deep linking, stav „zahřívá se“ – důvody beze změny (viz 5.–15. 11.).

## 2026-11-16 (odpoledne) – 📋 Otevřené pozice (na přání uživatele)

- Zadání: přehledné tlačítko se všemi otevřenými pozicemi – kde mají vstup, stop a cíl, jak na tom jsou a kolik je možná ztráta a možný zisk. Uživatel zvolil všechny části s hodinovou aktualizací.
- Skener: `scanner/positions_export.py` (testy `tests/test_positions_export.py`) při každém průchodu sestaví přehled jádra, pyramidy, laboratoře a ensemblu (vstup, cena teď, stop, cíle, výsledek teď, možná ztráta do stopu a možný zisk do posledního cíle v R a v USD = R × riziko z nastavení skeneru, plus poslední ceny mincí). Do `research/positions.json` ho zapíše jen při změně pozic/stopů nebo nejpozději po 55 minutách; workflow skeneru ho commituje. Na obchodování, riziko ani nastavení nesahá.
- Databáze: nová kolekce `positions` (dokument `state`), plní ji hodinová naplánovaná úloha „Agentown – otevřené pozice“.
- Stránka: tlačítko „Pozice“ s počtem v horní liště (na mobilu a užším desktopu jen ikona s počtem; „Hledat“ je v rozsahu 761–1360 px také jen ikona, aby se lišta nepřekrývala) otevře dialog: štítky čerstvosti (skener, Downtown), souhrn (počet, výsledek teď, když všechny dojdou na stop / na cíl), filtr Vše / Jádro / Pyramida / Laboratoř / Downtown, karta každé pozice s cenovým žebříkem (stop – vstup – teď – T1/T2), třemi čísly Teď / Možná ztráta (u jádra po T1 „Nejhůř“, zisk z T1 je jistý) / Možný zisk a řádkem cen. Downtown z kolekce `downtown` (marže × páka × pohyb ceny, bez stopu = celá marže do likvidace). Ensemble jako tabulka (bez stopu a cíle). Prázdný stav vysvětluje, kdy data dorazí.
- Ověření: pytest 200 testů prošel; Playwright se skutečnou Three.js r160, 1280 a 375 px, tmavý i světlý režim, s ukázkovými daty z exportu: bez chyb skriptu, bez vodorovného posunu, filtr a Esc fungují. Publikováno jako „Otevřené pozice 16. 11.“ (verze 34).

## 2026-11-17 (denní běh designéra)

**Nalezené prvky**
1. Indikátor velikosti vzorku u každého výsledku: bez štítku = dost dat, „Indicative“ = jen směr, „Insufficient“ = málo dat, u obou rada, jak to napravit (víc dat / delší období) – [Tracksuit: How do sample size indicators work (6/2026)](https://help.gotracksuit.com/en/articles/11641167-how-do-tracksuit-s-sample-size-indicators-work).
2. Stavový odznak metriky Pass / Warn / Fail / „Waiting“ (než dorazí data), jen upozornění, nic neblokuje – [LaunchDarkly: Metric health checks](https://launchdarkly.com/docs/home/metrics/metric-health-checks).
3. Klávesové zkratky: dialog „?“ jako přehled, každá zkratka musí mít i ovládací prvek, jednoznakové zkratky jen mimo psaní, klávesy v `<kbd>` – [Primer: Keyboard shortcuts](https://primer.style/accessibility/patterns/keyboard-shortcuts), [Pattern Playground: Keyboard shortcuts (akt. 7/2026)](https://pattern-playground.onrender.com/patterns/keyboard-shortcuts) (zkratky i v paletě příkazů, „?“ je v pořádku, když je dialog fokusovaný).
4. Index výnosu s překrytou čárou srovnávacího indexu (benchmark) – [Sharesight: Interpreting the return index graph (akt. 5/2026)](https://help.sharesight.com/interpreting-the-return-index-graph/).
5. Viditelná stopa akcí AI a stavy „přemýšlí / jedná“, latence podle kontextu – [Lazarev: UI trends 2026 (2/2026)](https://www.lazarev.agency/articles/ui-trends-2026) (přehledový článek).

**Zapojeno**
- **🌱 Velikost vzorku na papírových účtech** (splněno odložené „zahřívá se“ z 13. 11.): v režimu Papírově / Živě na každé kartě účtu (Laboratoř, Žebříček – Karty, AI Lab, Mozek, Downtown) štítek vedle „papír živě“: „čeká na data · 0/30“ bez obchodu, „orientační · n/30“ s 10dílkovým ukazatelem pod 30 obchody, od 30 bez štítku. U orientačních je číslo „Čistě“ ztlumené s čárkovaným podtržením a pod ním věta „Zatím jen směr, ne závěr – n obchodů z 30. Počkej na další obchody.“ Nový pojem „Orientační výsledek“ ve slovníku vysvětlivek. Laboratoř (Papírově): dlaždice „účtů s ≥ 30 obchody X/Y“ a u „Nejvíc vydělala“ štítek „orientační, n/30 obch.“ (dnes nejlepší účet má 1 obchod). Jen z pole `n_trades`, denní účty (Ensemble) bez štítku.
- **⌨️ Přehled klávesových zkratek**: klávesa „?“ (ne při psaní do pole, ne přes jiný dialog), položka „Klávesové zkratky“ v paletě Ctrl K (skupina Nápověda) a tlačítko „? všechny zkratky“ v patičce palety. Dialog ve stylu porovnání: Kdekoli, Paleta, Žebříček, pás Forma, Prohlídka, Vysvětlivky; Ctrl/⌘ podle systému, na dotykových zařízeních věta, že zkratky nejsou potřeba. Esc zavře jen dialog.
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu, bez vodorovného posunu; Laboratoř Papírově 13 orientačních + 21 čekajících, Downtown Živě 8 čekajících; vysvětlivka se otevře; „?“ v hledání žebříčku se jen napíše, mimo pole otevře dialog a Esc nechá žebříček otevřený; paleta „zkratky“ → dialog. Opraveno při kontrole: pátá dlaždice v Laboratoři nechávala díru v mřížce (dlaždice vzorku širší, „Nejvíc vydělala“ přes celou šířku). Publikováno jako „Design 17. 11.“ (verze 35).

**Odloženo**
- Srovnání s BTC drž (benchmark) na kartách účtů – v kolekci `accounts` není křivka BTC; musela by se přidat do exportu, ne dopočítávat na stránce.
- Stopa akcí AI / stavy „přemýšlí“ – Agentown nemá živé AI akce, výzkum běží v dávkách; Kronika už ukazuje proběhlé kroky.
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, výběr období, světlý režim, porovnání pro Downtown, interest invokers, deep linking – důvody beze změny (viz 5.–16. 11.).

## 2026-11-18 (denní běh designéra)

**Nalezené prvky**
1. Bodový graf riziko × výnos („Risk/Reward Analysis“): každá položka jako bod, srovnávací linie, rozbalení po jednotlivých položkách – [CapIntel: Core 4.0 – Graphs Overview](https://capintel.zendesk.com/hc/en-ca/articles/31276242121747-Core-4-0-Graphs-Overview) (bez data).
2. Volba typu grafu podle otázky: bodový graf pro vztah dvou veličin, KPI karta s rozdílem proti období, filtry a časové výběry nad obsahem – [Setproduct: Dashboard UI design (6/2026)](https://www.setproduct.com/blog/dashboard-ui-design).
3. Porovnání dvou portfolií posuvníkem, který dělí jeden graf na dvě nezávislé poloviny; nejlíp u grafů s pevnou osou (propady, teplotní mapa) – [Portfolio Charts: Two charts are better than one (7/2025)](https://portfoliocharts.com/2025/07/02/two-charts-are-better-than-one/).
4. Profil obchodního bota: souhrn ROI / P&L, křivka zisku s přepínačem All / 30 d / 7 d a popiskem na najetí – [Phemex: Trading bot profile page (1/2026)](https://phemex.com/help-center/trading-bot-profile-page).
5. Žebříček s časovými přepínači bez přenačtení a minulým obdobím dostupným přes adresu – [Bugcrowd: Redesigned leaderboard (8/2025)](https://docs.bugcrowd.com/changelog/researchers/new-leaderboard/).

**Zapojeno – 🎯 Mapa výnos × propad v Laboratoři** (nová sekce pod souhrnem, nad „Rok po roku“)
- Každý účet Laboratoře (●, mint/korál podle znaménka) a jádra města (◆ zlatě) jako bod: vodorovně max. propad (`max_dd_pct`), svisle čistý výnos v % vkladu (`net_pct`, záložně `net / deposited`) na symetrické log stupnici (zpětné testy mají −89 % až +583 000 %). Řídí se přepínačem Zpětný test / Papírově; v Papírově jsou účty pod 30 obchody duté (orientační) a účty bez obchodu se nekreslí (počet v legendě).
- Hranice výnos × propad (čárkovaně, body s bílým kroužkem): účty, které žádný jiný nepřekonal zároveň ve výnosu i v propadu; jen porovnání dvou polí, nic dopočítaného. Nový pojem „Hranice výnos × propad“ ve slovníku vysvětlivek. Dnes v zpětném testu 8 z 35 (začíná Věží Donchian s nejmenším propadem), papírově 1 z 14.
- Najetí myší / klepnutí na bod nebo fokus grafu + šipky (Home/End) ukáže řádek s názvem, výnosem, propadem, počtem obchodů, začátkem a štítkem „na hranici“ (`aria-live`); tlačítko „Karta účtu ↓“ (nebo Enter) posune na kartu účtu a krátce ji zvýrazní. Karty dostaly `data-acc`. Graf se kreslí podle šířky (na mobilu kratší popisky os a krok 25 %).
- Poctivá poznámka pod grafem: zpětné testy začínají v různých letech (2016–2019) a výnos není přepočtený na rok, proto víc řekne propad a poloha vůči hranici; test Laboratoře je optimistický.
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (jen zablokované fonty), bez vodorovného posunu; 35 bodů / 8 na hranici, Papírově 14 bodů / 13 dutých, šipky přepínají detail, „Karta účtu ↓“ zaostří správnou kartu. Opraveno při kontrole: popisek „lepší“ zakrýval bod v Papírově (přesunut do hlavičky grafu), na 375 px se slévaly popisky −80 % a −100 %. Publikováno jako „Design 18. 11.“ (verze 37).

**Odloženo**
- Porovnání posuvníkem (bod 3) – porovnání strategií vedle sebe už je; přidat by se dalo k pásu „Pod vodou“, až bude přesná křivka z obchodů.
- Přepínač období All / 30 d / 7 d (body 4–5) – stejný důvod jako výběr období 12. 11. (jen `years` a řídká `curve`).
- Výnos přepočtený na rok (CAGR) na ose – musel by se dopočítávat na stránce; lepší přidat pole do exportu `research/city_accounts.py`.
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, světlý režim, porovnání pro Downtown, interest invokers, deep linking, benchmark BTC – důvody beze změny (viz 5.–17. 11.).

## 2026-11-19 (denní běh designéra)

**Nalezené prvky**
1. Záložky, které se nevejdou: udržet je v jedné řadě a raději je posouvat (flex, `overflow-x: auto`, přichycení `scroll-snap` proximity, přechody na okrajích, posunout vybranou záložku do pohledu), nebo co se nevejde, dát do tlačítka „Více“ mimo řadu záložek; vybraný stav neoznačovat jen barvou – [Chrome for Developers: Modern web guidance – Tabs](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/tabs.md.txt) (bez data).
2. Nápověda, že jde posouvat: u vodorovných pásů záložek/čipů přechod (maska) jen na té straně, kde ještě něco je; `scroll-padding` o šířku přechodu; když je posuvník skrytý, je nápověda povinná (s náhradním řešením bez animací řízených posunem) – [Chrome for Developers: Scrollability affordance hints](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-atoms/scrollability-affordance-hints.md.txt) (bez data), [shadcn/ui: scroll-fade](https://ui.shadcn.com/docs/utils/scroll-fade) (bez data).
3. Vzor „Priority+“: položky navigace, které se nevejdou, se přesunou do nabídky „Více“ na konci a vrátí se, když je místo; měří se dostupná šířka, aktivní stav se přenáší do nabídky, některé položky lze připnout – [Tabler: Nav overflow (v1.7)](https://docs.tabler.io/ui/components/nav-overflow), [priority-plus (README)](https://cdn.jsdelivr.net/npm/priority-plus@1.5.1/README.md).
4. Stavové „semafory“ kvality a čerstvosti dat a „naposledy / příště aktualizováno“ u přehledů – [Robert Sahlin: Data quality traffic lights](https://robertsahlin.substack.com/p/data-quality-traffic-lights), [Port roadmap: Last updated / Next update na dashboardech](https://roadmap.port.io/ideas/p/show-data-pull-status-last-updated-next-update-on-built-in-dora-dashboards) (obsah neověřen, jen z výsledků hledání).

**Zjištěno při kontrole**: s 10 položkami (Trade City … Přehled) se horní lišta na desktopu nevešla – na 1280 px přetékala „Přehled“ přes souhrn „25 aktivních strategií“ a souhrn byl useknutý (lišta neuměla zúžit pás čtvrtí pod obsah).

**Zapojeno – 🧭 horní lišta čtvrtí podle šířky** (oprava přetékání + bod 1–3)
- Desktop (od 761 px), Priority+: když se čtvrti nevejdou, lišta nejdřív zúží tlačítka Prohlídka / Pozice / Hledat na ikony a skryje prostřední údaj souhrnu; teprve pak schovává čtvrti zprava a na konec pásu dá „Více ▾“ s počtem schovaných. Trade City je připnutá. Dnes: 1920 px vše, 1600 px 2 ve „Více“, 1280 px 3, 1000 px 6, 800 px 9.
- Nabídka „Další čtvrti“ (sklo jako zbytek lišty, barevná tečka podle čtvrti): šipky ↑↓ / Home / End, Esc zavře a vrátí fokus na „Více“, klepnutí mimo zavře. Položka jen klikne na původní tlačítko čtvrti, takže všechny funkce, id a otevírání čtvrtí zůstávají beze změny. Přepočet při změně šířky (ResizeObserver) a po načtení písem.
- Mobil (do 760 px): pás čtvrtí se dál posouvá, nově s přichycením k záložkám a přechodem jen na straně, kde ještě něco je (dřív pevný přechod vpravo i na konci pásu); záložka, na kterou přejde fokus, se posune do pohledu.
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu, bez vodorovného posunu; navíc šířky 800–1920 px: pás čtvrtí se nikdy nepřekrývá se souhrnem, „Více“ → Esc vrátí fokus, „Více“ → Likvidita otevře čtvrť Likvidita. Opraveno při kontrole: na 1600 px bylo ve „Více“ 6 čtvrtí, protože tlačítka měla ještě popisky (proto nejdřív zúžení tlačítek). Publikováno jako „Design 19. 11.“ (verze 38).

**Odloženo**
- Semafor čerstvosti pro všechny kolekce (bod 4) – kolekce `strategies` stále nemá pole `updated` (viz 8. 11.); štítky čerstvosti už jsou v Downtownu a Kronice.
- Spodní navigace na mobilu – posuvný pás s nápovědou zatím stačí; důvody beze změny (viz 11. 11.).
- Avatary, měsíční mapa výnosů, výběr období, světlý režim, porovnání pro Downtown, interest invokers, deep linking, benchmark BTC, CAGR – důvody beze změny (viz 5.–18. 11.).

## 2026-11-20 (denní běh designéra)

**Nalezené prvky**
1. Hlavička, která pozná, že je přilepená („stuck“), a změní vzhled (stín, pevné pozadí); `container-type: scroll-state` na přilepeném prvku, `overflow-anchor: none` na rodiči proti cukání, `scroll-padding-top` aspoň na výšku hlavičky, aby fokus nezajela pod ni (WCAG 2.4.11); bez podpory záložní IntersectionObserver – [Chrome for Developers: State-aware sticky headers](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-atoms/state-aware-sticky-headers.md.txt) (bez data), [modern-css.com: scroll-state() :stuck a :snapped (akt. 2. 11. 2026)](https://modern-css.com/sticky-snapped-styling-without-javascript/) (podpora jen Chrome/Edge 133+, „Limited availability“).
2. Scrollspy / navigace po sekcích: odkazy na sekce, aktivní sekce označená `aria-current` (ne jen barvou), cílové nadpisy s `tabindex="-1"`, aby na ně po skoku přešel fokus – [Chrome for Developers: Scrollspy](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/scrollspy.md.txt) (bez data), [USWDS: In-page navigation (10/2026)](https://designsystem.digital.gov/components/in-page-navigation) (odkazy z nadpisů, nejméně 2 nadpisy), [Nord: Outline](https://nordhealth.design/raw/components/outline.md) (bez data; scrollspy uvnitř vlastního posuvného kontejneru).
3. CSS anchor positioning pro tooltipy a popovery (`position-area`, `position-try-fallbacks`), podle článku Baseline od Firefoxu 147 (1/2026) – [buildmvpfast: CSS Anchor Positioning is Baseline (7/2026)](https://www.buildmvpfast.com/blog/css-anchor-positioning-baseline-delete-floating-ui-2026) (blog třetí strany).
4. Bump chart: vývoj pořadí v čase, když záleží víc na pořadí než na hodnotě – [Perceptive Analytics: Bump charts (akt. 10/2025)](https://www.perceptive-analytics.com/bump-charts-when-rank-matters-more-than-value/).

**Zapojeno – 📌 přilepená hlavička čtvrti** (všech 8 celostránkových čtvrtí: Žebříček, Downtown, Laboratoř, Mozek, AI Lab, Kronika, $1M Future, Likvidita)
- Po posunu o kus dolů se hlavička čtvrti zúží na skleněnou lištu nahoře (rámeček jako horní lišta města): název čtvrti, tlačítko „↑ Nahoru“ (na mobilu jen šipka; vrátí na začátek a fokus na název) a Zavřít; „Ukázat ve městě“ zůstává na desktopu. Popisek nad názvem a štítek čerstvosti se v liště schovají, u horního okraje se hlavička vrátí do původní podoby (hystereze, aby necukala; jen když je čtvrť dost dlouhá).
- Navigace po sekcích v liště (bod 2), když má čtvrť aspoň 2 sekce: krátké názvy z nadpisů (Laboratoř: Výnos × propad · Rok po roku · Laboratoř · Jádro města; dále AI Lab, $1M Future, Likvidita). Aktivní sekce má `aria-current="true"`, tečku a obrys (ne jen barvu), pás sekcí se k ní sám posune; klepnutí posune plynule (bez animace při `prefers-reduced-motion`) a fokus přejde na nadpis. Na mobilu pás sekcí na druhém řádku s přechodem na pravém okraji.
- Tenký pruh průběhu čtení dole na liště (cyan → magenta) podle posunu čtvrti.
- `scroll-padding-top` na čtvrtích, aby fokus nezajel pod lištu; `overflow-anchor: none`. Stav přilepení počítá malý skript z posunu (scroll-state queries mají jen Chrome/Edge, tak jednotné chování všude); na data nesahá.
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu, bez vodorovného posunu stránky ani čtvrtí; Laboratoř: lišta se přilepí, aktivní sekce sedí, klepnutí na „Rok po roku“ posune a zaostří nadpis, „↑ Nahoru“ vrátí na začátek a lišta se rozbalí; Žebříček a Downtown: lišta funguje bez pásu sekcí. Publikováno jako „Design 20. 11.“ (verze 39).

**Odloženo**
- Anchor positioning pro vysvětlivky (bod 3) – vysvětlivky už umístí skript spolehlivě i na starších prohlížečích; přínos jen v kódu, ne pro uživatele.
- Bump chart pořadí v Žebříčku (bod 4) – kolekce `strategies` nemá historii pořadí; „Od minulé návštěvy“ ukazuje ▲▼ jen proti poslední návštěvě. Až bude denní snímek pořadí v exportu.
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, výběr období, světlý režim, porovnání pro Downtown, interest invokers, deep linking, benchmark BTC, CAGR, semafor čerstvosti pro `strategies` – důvody beze změny (viz 5.–19. 11.).

## 2026-11-21 (denní běh designéra)

**Nalezené prvky**
1. Skóre důvěry, které „ukazuje výpočet“: u čísla přepínač „Show the math“, rozpad na jednotlivé signály s pravidlem a hodnotou, seznam toho, co chybí, a upozornění, že příznaky popisují data, ne úmysl – [RNWY: profil agenta (skóre z 13. 11. 2026)](https://rnwy.com/explorer/base/17885).
2. Stavový řádek na kartě agenta: stav, „poslední kontrola před X“, trendy za 30 dní a stupně certifikace s pevnými prahy – [AgentStatus: The agent marketplace problem (11/2026)](https://agentstatus.dev/blog/agent-marketplace-trust).
3. Žebříček obchodníků se dvěma oddělenými měřítky (soutěžní pořadí × dlouhodobý postup), odznaky za milníky a sdílitelné karty profilu – [FX Replay: Battles leaderboard](https://www.fxreplay.com/learn/fx-replay-battles-leaderboard-more-than-just-a-high-score).
4. Dashboard: jedna hlavní otázka, 3–5 hlavních čísel, akce u metriky, progresivní odhalení (souhrn → detail), prázdný stav jako navržená obrazovka – [SaaSFrame: SaaS dashboard design (akt. 12. 11. 2026)](https://www.saasframe.io/blog/the-anatomy-of-high-performance-saas-dashboard-design-2026-trends-patterns).
5. Karta metriky: hodnota + odznak trendu se šipkou a tónem, celá dlaždice jako odkaz na detail, mřížka podle šířky kontejneru – [Shopify App Home: Metrics card](https://shopify.dev/docs/api/app-home/latest/patterns/compositions/metrics-card.md).
6. Nové funkce platformy: `contrast-color()` Baseline, `ariaNotify()` – [web.dev: New to the web platform in April 2026](https://web.dev/blog/web-platform-04-2026).

**Zapojeno – 🔍 Kontrola účtu s ukázaným výpočtem** (bod 1 + 2; na každé kartě účtu přes společnou `accCard`: Laboratoř, Žebříček – Karty, AI Lab, Mozek; $1M Future a Downtown ji nemají – jiný tvar dat)
- Rozbalovací řádek „Kontrola účtu“: v souhrnu řada značek ✓ / ✕ / … (tvar nezávislý na barvě) a „X z N splněno · Y čeká na data“; po rozbalení každé pravidlo s hodnotami: test bez likvidace a vynulování, test aspoň 3 kalendářní roky, víc let v plusu než v minusu, papír ≥ 30 obchodů, propad papíru ≤ propad testu, série ztrát papíru ≤ série z testu. Bez papíru (srovnání bez mozku) a u denních účtů se papírová pravidla nezobrazují; bez papírového obchodu stav „čeká na data“.
- Řádek čerstvosti (bod 2): papír od data, poslední papírový obchod, „data z“ (`updated`).
- Žádné skóre ani známka, nic se nedopočítává – jen porovnání polí `backtest`/`live` (`liquidations`, `wipes`, `years`, `n_trades`, `max_dd_pct`, `lose_streak`, `last_trades`, `start`). Poznámka: „Kontrola jen porovnává čísla… není to doporučení.“ Pro čtečky obrazovky skrytý text Splněno / Nesplněno / Čeká na data.
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (jen zablokované fonty), bez vodorovného posunu; kontrola na 35 kartách Laboratoře, 5 v AI Lab, 2 v Mozku. Opraveno „−0,0 %“ u nulového propadu. Publikováno jako „Design 21. 11.“ (verze 40).

**Odloženo**
- Sdílitelná karta strategie (bod 3) – stránka nesmí spouštět stahování souborů a schránka funguje jen někde; zvážit textové shrnutí ke zkopírování.
- Odznaky za milníky (bod 3) – herní prvek u obchodních výsledků by tlačil k honbě za sériemi; v rozporu s poctivým zobrazením.
- Odznak trendu za 30 dní (bod 2, 5) – kolekce nemají historii metrik po dnech.
- `contrast-color()` (bod 6) – barvy jsou ručně laděné pro jeden tmavý vzhled, přínos malý.
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, výběr období, světlý režim, porovnání pro Downtown, interest invokers, deep linking, benchmark BTC, CAGR, bump chart – důvody beze změny (viz 5.–20. 11.).

## 2026-11-22 (denní běh designéra)

**Nalezené prvky**
1. Tlačítko kopírovat: jedna sdílená funkce `navigator.clipboard.writeText` volaná přímo v kliknutí, popisek pojmenuje obsah, zpětná vazba v `role="status"` (ne jen barvou – mění se i ikona), tlačítko se během potvrzení nevypíná, poslední záloha přes skryté textové pole – [Chrome for Developers: Modern web guidance – Copy button](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/copy-button.md.txt) (bez data; přehled návodů publikován 10. 11. 2026).
2. Scénář „Copy“: potvrzení až po skutečném zápisu (ne předem), ikona ✓ a „Copied!“ asi 2 s, chyba s ruční náhradou (označit a zkopírovat zkratkou), tlačítko vždy viditelné vedle obsahu – [Primer: Copy (scenario pattern)](https://primer.style/product/scenario-patterns/copy) (bez data).
3. Kopírovací prvek: obsah + tlačítko + nápověda, varianty inline a blokový/rozbalovací, každé tlačítko jednoznačně pojmenované vůči svému obsahu – [PatternFly: Clipboard copy – design guidelines (v6.7)](https://www.patternfly.org/components/clipboard-copy/design-guidelines); tlačítko „Copy reference“ na kartách souhrnu, „Copied“ + skrytá hláška pro čtečky – [MOJ Design System: Copy button (přidáno 1/2026, experimentální)](https://design-patterns.service.justice.gov.uk/components/copy-button).
4. Trvalé toasty (`popover="manual"`, `ariaNotify()` se záložní `aria-live` oblastí, nikdy přes modální okno, informace musí jít dohledat i bez toastu) – [Chrome for Developers: Persistent toast notifications](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/persistent-toast-notifications.md.txt) (bez data).
5. Responzivní tabulka: obal s `role="region"` a `tabindex="0"`, přilepené záhlaví řádků i sloupců, pod 600 px šířky kontejneru skládání do karet přes `@container` – [Chrome for Developers: Responsive tables](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-atoms/responsive-table.md.txt) (bez data).

**Zapojeno – 📋 Kopírovat shrnutí** (splněno odložené „textové shrnutí ke zkopírování“ z 21. 11. místo sdílitelné karty)
- Na každé kartě účtu přes společnou `accCard` (Laboratoř, Žebříček – Karty, AI Lab, Mozek, $1M Future) pod „Kontrolou účtu“ tlačítko „Kopírovat shrnutí“; v Žebříčku v rozbaleném „Profilu strategie“ tlačítko „Kopírovat shrnutí strategie“. Popisek pro čtečky obsahuje název účtu/strategie.
- Shrnutí je prostý text jen z polí databáze, nic se nedopočítává (kromě výnosu v % vkladu, který karta už ukazuje): účet = název, štítky, režim (zpětný test · historie, ne slib / papír živě / simulace), čistě a vloženo, max. propad, účet teď a max., obchody/měsíc, výhry, série ztrát, nejlepší/nejhorší měsíc, roky, 3 poslední obchody, od kdy a „data z“; u papíru pod 30 obchody věta „orientační výsledek, ne závěr“. Strategie = stav, TF, směr, typ, parametry, výstup, filtr, režimy, R na obchod ve vývoji / ověření / závěrečném testu (t, počet obchodů), papír, poslední změna. Na konci vždy „Jen popis dat, není to doporučení.“
- Chování podle bodů 1–3: zápis do schránky přímo v kliknutí, ✓ a „Zkopírováno“ až po úspěchu (2 s), hláška v `role="status"`; když schránku rámec odmítne, zkusí `execCommand('copy')`, a když ani to ne, zobrazí pod tlačítkem označené textové pole s návodem (Ctrl/⌘ C, na telefonu podržet prst) a stav „Nejde zkopírovat“ (4 s). Animace ikony jen bez `prefers-reduced-motion`.
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu, npm i CDN v sandboxu blokované) a WebGL SwiftShader, data z exportů `research/*.json` přes zástupnou databázi, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu, bez vodorovného posunu; Laboratoř 39 tlačítek, kopírování do schránky vrátí očekávaný text; se zablokovanou schránkou se ukáže označené pole (747 znaků); Žebříček – profil strategie kopíruje správný text. Opraveno při kontrole: výnos nad 1000 % se v textu psal bez mezer tisíců. Publikováno jako „Design 22. 11.“ (verze 41).

**Odloženo**
- Toasty (bod 4) – potvrzení u tlačítka stačí a stránka žádné jiné akce s výsledkem nemá; toast by duplikoval zpětnou vazbu.
- Skládání tabulek do karet (bod 5) – tabulky Rok po roku a Testy · R se na mobilu vejdou nebo posouvají ve vlastním kontejneru; zvážit pro tabulku Ensemble v Pozicích.
- Kopírování pro Downtown a Otevřené pozice – jiný tvar karet (ne `accCard`); doplnit, pokud se tlačítko osvědčí.
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, výběr období, světlý režim, porovnání pro Downtown, interest invokers, deep linking, benchmark BTC, CAGR, bump chart, odznaky – důvody beze změny (viz 5.–21. 11.).

## 2026-11-23 (denní běh designéra)

**Nalezené prvky**
1. In-app changelog „Co je nového“: jedno stálé místo pro změny + jeden vstup s klidnou tečkou nepřečtených, otevírá ho uživatel (modální okno samo jen u velkých změn), záznamy s datem, skupiny Nové / Vylepšeno / Opraveno, u každé funkce cesta „Vyzkoušet“, poctivý stav přečteno/nepřečteno, který po otevření opravdu zmizí; oddělit od notifikací a logu aktivit – [SaaSUI: SaaS changelog & product updates UX patterns (10. 8. 2026)](https://www.saasui.design/blog/saas-changelog-product-updates-ux-patterns), [Carbon: Show what's new](https://preview.carbondesignsystem.com/building-experiences/onboard/tutorials/show-whats-new-to-maintain-user-engagement), [LaunchNotes: In-app What's New patterns](https://www.launchnotes.com/release-notes/in-app).
2. Přístupná řaditelná tabulka: `<button>` v `<th>`, `aria-sort` jen na řazeném sloupci, porovnání přes `Intl.Collator` / `data-value`, přesun existujících řádků (`moveBefore()`), jedno skryté `role="status"` oznámení, fokus zůstane na tlačítku – [Chrome for Developers: Sortable table](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/sortable-table.md.txt) (bez data; přehled návodů publikován 10. 11. 2026), [W3C APG: Sortable table example](https://www.w3.org/WAI/ARIA/apg/example-index/table/sortable-table.html).
3. Prázdné stavy: nahrazují celý prvek (u tabulky i záhlaví), tři typy – bez dat / po akci uživatele / chyba, kladný nadpis, jedna hlavní akce, bez slepých uliček a žargonu, u více prázdných stavů na obrazovce jen terciární tlačítka – [Carbon Design System: Empty states (akt. 11. 8. 2026)](https://carbondesignsystem.com/patterns/empty-states-pattern/).
4. Nové návody Modern Web Guidance (hovercard, stack drill-down, navigation drawer, component-specific light/dark theme) – [Chrome for Developers: Modern web guidance – guides (10. 11. 2026)](https://developer.chrome.com/docs/modern-web-guidance/guides.md.txt).

**Zapojeno – ✨ Co je nového** (bod 1)
- Nové tlačítko ✨ v horní liště (jen ikona, vlevo od Prohlídky) s fialovou tečkou, když od poslední návštěvy přibyla změna; popisek pro čtečky „– N nepřečtené“. Nic samo nevyskakuje.
- Dialog ve stylu Zkratek: záznamy po dnech (15.–23. 11.) s datem, štítkem Nové / Vylepšeno / Opraveno, jednou větou a tlačítkem „Vyzkoušet: Laboratoř / Žebříček / Pozice / Zkratky →“ (klikne na původní tlačítko čtvrti, takže všechny funkce a id zůstávají). U dnů od minulé návštěvy štítek „nové“, nahoře „Od tvé poslední návštěvy: N dny se změnami“. Otevřením se vše označí za přečtené (`localStorage` klíč `agentown-news-seen-v1`, jen tento prohlížeč; bez úložiště se stránka chová, jako by bylo vše nové, nic nespadne).
- Položka „Co je nového“ v paletě Ctrl K (skupina Nápověda). Esc zavře a vrátí fokus na tlačítko.
- Obsah jsou jen popisy změn stránky z tohoto logu – žádná čísla ani výsledky strategií. Poznámka v dialogu odkazuje na úplný log v repozitáři.
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu, bez vodorovného posunu stránky, lišty ani dialogu; tečka při první návštěvě → po otevření a i po obnovení stránky zmizí; „Vyzkoušet: Pozice“ otevře Otevřené pozice, „Vyzkoušet: Laboratoř“ otevře Laboratoř; paleta „novinky“ → dialog. Mobilní lišta stejně vysoká jako dřív (137 px). Daň: na 1000 a 1280 px jde do „Více ▾“ o jednu čtvrť víc (7 a 4 místo 6 a 3), na 1600/1920 beze změny. Publikováno jako „Design 23. 11.“ (verze 42).

**Odloženo**
- Řaditelné tabulky (bod 2) – vhodné pro tabulku Ensemble v Pozicích a „Rok po roku“; ve snímku publikace nejsou pozice (plní je hodinová úloha), takže by se nedalo ověřit s daty. Příště s ukázkovým exportem `research/positions.json`.
- Revize prázdných stavů podle Carbonu (bod 3) – stávající prázdné stavy už vysvětlují, kdy data dorazí; projít je všechny najednou jako samostatný běh.
- Hovercard / drill-down / světlý režim komponent (bod 4) – hovercard je podobný odloženým interest invokers; světlý režim důvody beze změny.
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, výběr období, porovnání pro Downtown, deep linking, benchmark BTC, CAGR, bump chart, odznaky, toasty – důvody beze změny (viz 5.–22. 11.).

## 2026-11-23 – nové město Degentown (na přání uživatele)

**Zadání**: meme coinové město jako další „bublina“ v Agentownu, jiné vzhledem, s pobíhajícími postavičkami, ale nespojené s ostatními čtvrtěmi.

**Změněno**
- Plovoucí kulatý ostrov Degentown (střed x 0, z 340, kupole r 58) **bez mostu**: tráva, fialová bonbónová skála s krystaly, lízátkové stromy, pěšiny, raketa na rampě (každých 24 s odstartuje), Měsíc, orb posledních 400 coinů z dat, nápis DEGENTOWN pixelovým písmem (Press Start 2P).
- Pět budov = pět papírových účtů Degen City (Laboratoř skóre, Velrybí věž, Univerzita, Radnice, Klec opice), výška podle stavu účtu, cedulky s % a počtem obchodů.
- 18 vlastních jednoduchých zvířátek (žabák, kočka, pejsek, křeček, tučňák; brýle, čepice, řetěz) chodí po ostrově; žádné známé meme postavy ani loga.
- Záložka Degentown v horní liště a v paletě (Ctrl K), tabule s účty, rozhodovacím stackem, páskou obchodů, novými coiny, chytrými peněženkami, kalibrací a pravidly. Data z nové kolekce `degen` (dokument `state` = degen/city.json).

**Ověření**: Playwright s Three.js r160 (z GitHubu) a SwiftShader, 1280 a 375 px: bez chyb konzole, tabule bez vodorovného posunu, „Ukázat ve městě“ přeletí na ostrov. Ostatní čtvrti, kolekce a capabilities beze změny. Publikováno jako „Degentown 23. 11.“ (verze 43).

## 2026-11-26 – 🔧 Opravna AI Labu a ⏳ Test v čase (na přání uživatele)

**Zadání**: AI má vzít strategie, které neprošly testem, a zkusit je upravit tak, aby prošly; strategie se mají testovat na různých datech z různých období, ne jen na jednom rozdělení a jednom timeframu. Rozhodnutí uživatele: nový test platí jen pro nové a opravené strategie, jako neviděná data se přidají další mince z OKX.

**Změněno**
- `research/ai_repair.py` (pravidla stanovená předem v hlavičce, testy `tests/test_ai_repair.py`): **Test v čase** = roky 2019 → dnes, režimy BTC (býčí/medvědí/boční/panika), stejné pravidlo na 2H a 4H a 16 nových mincí (LTC, BCH, DOT, TRX, ATOM, ETC, UNI, FIL, NEAR, AAVE, XLM, ALGO, SAND, MANA, CRV, EOS; jen s historií ≥ 3 roky). **Opravna** = každá neprošlá strategie (Ozvěna BTC, Tichý průraz, Hodiny trhu, Rotace síly a od kola 18 nejlepší pravidlo neúspěšného kola) dostane jeden pokus: předem dané varianty, výběr jen podle let 2019–2023, rozhoduje ověření, závěrečný test a Test v čase (na nových mincích t ≥ 2,5). Výsledky `research/ai_repair.json`, `reports/ai_repair.md`, Telegram.
- `research/ai_lab.py`: od kola 18 musí nová strategie z kola projít i Testem v čase; kolo ukládá `repair_genome` (nejlepší podle učení); prošlé opravy se přidají jako „🔧 … (oprava)“ s papírem od data opravy; `ai_lab.json` má nový seznam `repairs`. Stávající strategie beze změny.
- Workflow „AI Lab“: krok Opravna před kolem, cache nových mincí `/tmp/extra` (klíč `ai-extra-`), časový limit 210 min.

**Ověření**: pytest (204 testů) na syntetických datech; původní nastavení v Opravně dává přesně stejné obchody jako AI Lab. Na skutečných datech poběží poprvé v nočním běhu Actions (tady chybí přístup k datům burzy).

## 2026-11-26 (denní běh designéra)

**Nalezené prvky**
1. Řaditelná tabulka: `<button>` v záhlaví sloupce, `aria-sort` jen na řazeném sloupci, jedno skryté `role="status"` oznámení, fokus zůstane na tlačítku – [Chrome for Developers: Sortable table](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/sortable-table.md.txt) (přehled návodů publikován 10. 11. 2026), [Chrome: Handling dynamic user-triggered changes to sort order](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/dynamic-sort.md.txt), [W3C APG: Sortable table example](https://www.w3.org/WAI/ARIA/apg/example-index/table/sortable-table.html).
2. Prázdné stavy: tři typy (bez dat / po akci uživatele / chyba), kladný nadpis, krátké vysvětlení, jedna hlavní akce bez slepé uličky, při více prázdných stavech na obrazovce jen terciární tlačítka, prázdný stav nahrazuje celý prvek – [Carbon Design System: Empty states (akt. 11. 8. 2026)](https://carbondesignsystem.com/patterns/empty-states-pattern/).
3. „Zero results“ vs. „empty“: nadpis „No matches“, vysvětlení filtru, vedlejší tlačítko „Clear filter“, vždy počet položek – [Cloudscape: Empty states](https://cloudscape.design/patterns/general/empty-states/) (publikováno 2020, stále platný vzor).
4. Varianty prázdného stavu (no-results, blank slate, error), hledaný výraz v uvozovkách, akce jako skutečné tlačítko, nejvýš jedna hlavní + jedna vedlejší, po asynchronní změně filtru `aria-live="polite"` – [Vercel Design: Empty state](https://vercel.com/design/empty-state) (bez data).
5. Nápovědy, že jde obsah posouvat (měkký přechod na okraji) – [Chrome: Scrollability affordance hints](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-atoms/scrollability-affordance-hints.md.txt), [Soft edge content fade](https://developer.chrome.com/docs/modern-web-guidance/guides/visual-design/soft-edge-content-fade.md.txt).
6. Trendové shrnutí 2026: agentní panely, multimodální vyhledávání, hlas, přístupnost jako výchozí – [DEV: Five UI/UX patterns quietly defining 2026 (5. 5. 2026)](https://dev.to/teriann_boisvert_5a7ad677/five-uiux-patterns-quietly-defining-2026-and-the-products-already-shipping-them-1mal) (názorový článek jednotlivce).

**Zapojeno – ↕ řazení „Rok po roku“ podle roku** (bod 1; splněno odložené „řaditelné tabulky“ z 23. 11. – Rok po roku má data ve snímku publikace)
- V Laboratoři je každý rok v záhlaví tabulky tlačítko: 1. klepnutí seřadí účty od nejlepšího výnosu v tom roce, 2. od nejhoršího, 3. vrátí řazení podle celkového výsledku testu (výchozí). Šipka ↕ / ▼ / ▲ a podtržení sloupce (ne jen barva), buňky řazeného roku mají obrys. `aria-sort` jen na řazeném sloupci, popisek tlačítka říká, co klepnutí udělá, skryté `role="status"` oznámí nové pořadí, fokus zůstane na tlačítku.
- Pod legendou věta „Seřazeno podle roku X · od nejlepšího · účty, které ten rok neběžely, jsou na konci“ a tlačítko „Zpět na celkový výsledek“ (na mobilu je sloupec názvů skrytý, proto návrat i tady). Bez řazení nápověda „Klepnutím na rok seřadíš…“. „Zobrazit všech N účtů“ funguje dál (při řazení „prvních 12“).
- Řadí se jen hodnoty z pole `backtest.years` kolekce účtů, nic se nedopočítává.

**Zapojeno – 🫙 prázdné stavy** (body 2–4)
- Nová společná komponenta: ikona (hledání / čekání / chyba), nadpis, jedna věta, nejvýš jedno terciární tlačítko, `role="status"`.
- Žebříček: „Hledání nic nenašlo“ s hledaným výrazem v uvozovkách a počtem strategií + tlačítko „Zrušit hledání a filtry“; „Filtrům nic neodpovídá – zapnuté čipy vyřadily všech N strategií“ + „Zrušit filtry“ (vynuluje hledání, timeframe, směr, papír, sledované; fokus do hledání). Kronika: „Filtrům nic neodpovídá“ + „Zrušit filtry“ (fokus na první čip).
- Stavy načítání s nadpisem: Žebříček, Downtown, účty Laboratoře, Mozek, AI Lab; porovnání strategií „Žádný rozdíl“.
- Záznam 26. 11. v okně ✨ Co je nového.
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu, bez vodorovného posunu stránky ani Laboratoře; klepnutí na ’22 → `aria-sort="descending"`, pořadí podle roku 2022 (+148, +57, +52…), oznámení i fokus sedí; druhé klepnutí → vzestupně; „Zpět na celkový výsledek“ vrátí výchozí řazení; Žebříček – hledání „zzqxw“ → nový prázdný stav, tlačítko vynuluje hledání a seznam se vrátí. Publikováno jako „Design 26. 11.“ (verze 46).

**Odloženo**
- Nápovědy posouvání / měkký okraj (bod 5) – pás sekcí v liště už přechod na okraji má; tabulky se na mobilu vejdou bez posunu.
- Řazení tabulky Ensemble v Pozicích – ve snímku publikace stále nejsou pozice (plní je hodinová úloha), nedá se ověřit s daty.
- Trendy z bodu 6 (hlas, kamera, prostorové UI) – pro Agentown bez přínosu.
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, výběr období, světlý režim, porovnání pro Downtown, deep linking, benchmark BTC, CAGR, bump chart, odznaky, toasty, hovercard – důvody beze změny (viz 5.–23. 11.).

## 2026-11-27 (denní běh designéra)

**Nalezené prvky**
1. Komponenta „Trace“: seznam kroků agenta, každý řádek s ikonou stavu (běží / chyba / čeká), nadpisem, volitelným popisem a rozbalením do detailu – [shadcn/ui changelog: Trace, Code Block a AI Elements (10/2026)](https://ui.shadcn.com/docs/changelog/2026-10-ai-elements).
2. Stagger animace (postupný nástup položek) a „Search hidden content“ (`hidden="until-found"`) v katalogu návodů – [Chrome for Developers: Modern Web Guidance guides (akt. 10. 11. 2026)](https://developer.chrome.com/docs/modern-web-guidance/guides).
3. Animace řízené posunem jsou Baseline (Firefox 159), `margin-trim`, typovaná aritmetika v `calc()` – [web.dev: New to the web platform in October 2026 (akt. 2. 11. 2026)](https://web.dev/blog/web-platform-10-2026).
4. Dashboard: jedna hlavní otázka, 3–5 hlavních čísel, akce u metriky, graf podle otázky („když je nutné najet myší, graf selhal“) – [SaaSFrame: SaaS dashboard design (akt. 12. 11. 2026)](https://www.saasframe.io/blog/saas-dashboard-design-examples).
5. Důvěryhodný track record: propad stejně viditelně jako zisk, ztrátová období se neschovávají, ověřitelný zdroj – [MQL5 blog: Why I finally published every trading account (8/2026)](https://www.mql5.com/en/blogs/post/773638).

**Zapojeno – 🧬 Stopa kol výzkumu v AI Labu** (bod 1 + 2; splněno odložené „stopa akcí AI“ ze 17. 11. – kola výzkumu jsou proběhlé kroky AI)
- Sekce „Průběžný výzkum“: místo prostého číslovaného seznamu časová osa kol (nejnovější nahoře) se svislou linkou a ikonou stavu tvarem i barvou: ✓ přidáno do AI Labu, ◐ kandidát bez přidání, ○ nic neprošlo; nahoře čárkovaný řádek „Kolo N+1 · zaměření · čeká na noc“ (z `next_focus`).
- Na řádku: kolo + zaměření, štítek stavu, datum, důvod z databáze, odkaz „→ název strategie“ (nebo „už v AI Labu není“, když ji později nahradilo novější kolo) a dvě krátké lišty „vyšlechtěná X/30 prošlo ověřením“ × „náhodná Y/30 (kontrola)“.
- Rozbalovací „Detail kola“: vyzkoušená pravidla, počet kandidátů, seed, nejlepší pravidlo a tabulka učení / ověření / závěr (Ø R, t, počet obchodů z `best_splits`).
- Filtrovací čipy Vše / Přidáno / Kandidát / Nic neprošlo s počty, zobrazeno posledních 8 kol + „Ukázat všech N kol“ (`aria-expanded`), fokus zůstává na ovládacím prvku.
- Postupný nástup řádků (stagger přes `sibling-index()`), jen v prohlížečích, které ho umí, a bez omezeného pohybu; bez podpory se řádky prostě zobrazí.
- Záznam 27. 11. v okně ✨ Co je nového (tlačítko „Vyzkoušet: AI Lab“).
- Všechno jen z polí `research.rounds` kolekce `ailab` (`n`, `date`, `focus`, `reason`, `added`, `candidates`, `tested`, `top_oos_ok`, `random_oos_ok`, `best`, `best_splits`, `seed`), nic se nedopočítává. Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, data AI Labu z databáze (18 kol, 15 v historii), 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu, bez vodorovného posunu stránky ani čtvrti; 8 kol + čekající, filtr „Nic neprošlo“ → 4 kola, „Ukázat všech“ → 15 + čekající, detail kola s tabulkou se na mobilu vejde. Publikováno jako „Design 27. 11.“ (verze 47).

**Odloženo**
- `hidden="until-found"` (bod 2) – rozbalovací části jsou `<details>`, které prohlížeče při hledání na stránce už otevírají; přínos malý.
- `margin-trim`, typovaná aritmetika (bod 3) – nejsou ve všech prohlížečích / přínos jen v kódu.
- Stopa kol pro $1M Future – má vlastní řadu čtverečků kol; sjednotit, pokud se stopa v AI Labu osvědčí.
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, výběr období, světlý režim, porovnání pro Downtown, deep linking, benchmark BTC, CAGR, bump chart, odznaky, toasty, hovercard – důvody beze změny (viz 5.–23. 11.).

## 2026-11-28 (denní běh designéra)

**Nalezené prvky**
1. Nastavení hustoty obsahu Pohodlná / Kompaktní: jedno nastavení pro celou službu, uložené pro uživatele, výchozí pohodlná (kompaktní může zhoršit čitelnost a trefování blízkých cílů), kompaktní jen zmenšuje mezery uvnitř a mezi komponentami – [Cloudscape: Density settings (publ. 3. 6. 2022)](https://cloudscape.design/patterns/general/density-settings/), [Cloudscape: Content density (publ. 1. 6. 2022)](https://cloudscape.design/foundation/visual-foundation/content-density/).
2. `corner-shape` (squircle / superellipse, bevel, notch, scoop) – rohy, které následuje i rámeček a stín; experimentální, jen Chromium – [Chrome for Developers: What's new in web UI (I/O 2026, 1. 7. 2026)](https://developer.chrome.com/blog/new-in-web-ui-io26).
3. Ze stejného přehledu: `dialog closedby="any"` (zavření klepnutím mimo bez JS), `contrast-color()`, `<meta name="text-scale">` (kořenové písmo podle nastavení OS), view transitions omezené na prvek, animace spouštěné posunem (jen Chrome/Edge 146) – tamtéž.
4. „Data-dense utilitarian UI“ – kompaktní obrazovky pro expertní práci – [daisyUI: 18 UI design trends for 2026](https://trends.daisyui.com/ui-design-trends-2026/) (bez data, katalog stylů).
5. Mobil 2026: tmavý režim jako primární paleta s vrstvami povrchu, spodní listy v dosahu palce, sklo jen pro překryvy – [Muzli: Mobile app design trends 2026 (6. 4. 2026)](https://muz.li/blog/whats-changing-in-mobile-app-design-ui-patterns-that-matter-in-2026/) (názorový článek).
6. Rozložení R-násobků obchodů (histogram) v deníku obchodů – [TradesViz: Returns distribution](https://www.tradesviz.com/glossary/returns-distribution/), [Tradezella: R Multiple report](https://intercom.help/tradezella-4066d388d93c/en/articles/6509413-reports-risk-section) (dokumentace prodejců).

**Zapojeno – 📐 Kompaktní zobrazení** (bod 1 + 4)
- V hlavičce všech 9 celostránkových čtvrtí (Žebříček, Downtown, Laboratoř, Mozek, AI Lab, Kronika, $1M Future, Likvidita, Degentown) tlačítko s proužky vedle „Zavřít“ (`aria-pressed`, ikona 3 → 5 proužků a obrys, ne jen barva; funguje i v přilepené hlavičce). Jedno nastavení pro celé město, výchozí pohodlné; volba se pamatuje jen v tomto prohlížeči (`localStorage` klíč `agentown-density-v1`, bez úložiště prostě pohodlné). Skryté `role="status"` oznámí přepnutí.
- Kompaktní režim zmenší mezery a výšky: řádky žebříčku, karty účtů (výnos × riziko, křivka, Pod vodou, Forma), dlaždice souhrnu, Kronika, stopa AI Labu, Pozice, Rok po roku, Likvidita, $1M Future, Mozek; vysvětlivka pod pásem Formy se skryje (zůstává řádek s detailem obchodu). Tlačítka a ovládací prvky si nechávají velikost pro dotyk. Na desktopu karty od 270 px.
- Položka v paletě Ctrl K (skupina Nápověda) „Kompaktní zobrazení“ / „Pohodlné zobrazení“ podle stavu. Záznam 28. 11. v okně ✨ Co je nového.

**Zapojeno – rohy „squircle“** (bod 2)
- Karty, dlaždice, řádky žebříčku, Forma, pozice, tabulky a na desktopu i okna (paleta, porovnání, Co je nového, Pozice) mají plynulé zaoblení `corner-shape: squircle` – jen pod `@supports`, ostatní prohlížeče beze změny. Mobilní okna přes celou obrazovku a spodní panel beze změny.
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny; žádná nová čísla.

**Ověření**: Playwright (Chromium 158) se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, data ze snímku databáze (strategies, accounts, downtown, ailab, positions, degen), 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (jen zablokovaná písma z Google Fonts v sandboxu), bez vodorovného posunu stránky, Laboratoře, Žebříčku ani okna Co je nového; 9 tlačítek hustoty; první karta Laboratoře 1081 → 973 px (mobil 1056 → 919 px); volba platí v Žebříčku a přežije obnovení stránky; paleta „hustota“ ukáže „Pohodlné zobrazení“ a Enter přepne zpět; `corner-shape` se použije (superellipse(2)). Opraveno při kontrole: na mobilu se tlačítko hustoty a „Zavřít“ skládaly pod sebe – teď v jednom řádku. Publikováno jako „Design 28. 11.“ (verze 48).

**Odloženo**
- `dialog closedby="any"` (bod 3) – všechna okna už zavírá klepnutí mimo přes skript; přínos jen v kódu.
- `<meta name="text-scale">` (bod 3) – stránka má velikosti písma v px, takže by nic neudělal; vyžadoval by převod celé typografie na rem.
- `contrast-color()`, view transitions omezené na prvek, animace spouštěné posunem (bod 3) – bez viditelného přínosu / jen Chromium.
- Histogram R-násobků (bod 6) – karty mají jen posledních 12 obchodů (`last_trades`); rozložení by potřebovalo nové pole v exportu `research/city_accounts.py`.
- Trendy z bodu 5 – tmavý vzhled, spodní panel a sklo už stránka má.
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, výběr období, světlý režim, porovnání pro Downtown, deep linking, benchmark BTC, CAGR, bump chart, odznaky, toasty, hovercard – důvody beze změny (viz 5.–27. 11.).

## 2026-11-29 (denní běh designéra)

**Nalezené prvky**
1. Žebříček copy-tradingu: max. propad vedle výnosu ve stejné velikosti, srovnatelná období, ověřovací odznak jen u ověřených záznamů, upozornění přímo na kartě, žádné FOMO prvky – [VP0 Journal: Copy Trading Leaderboard UI (5. 6. 2026)](https://vp0.com/blogs/copy-trading-leaderboard-ui-react-native) (stránka propaguje vlastní knihovnu prodejce).
2. Investiční dashboard: přilepené souhrnné záhlaví při posouvání, sparkline u každé položky, výkon vedle benchmarku, při propadu méně křiklavá červená a vysvětlující věta – [Lollypop: Investment dashboard UX (29. 5. 2026, akt. 3. 11. 2026)](https://lollypop.design/blog/2026/may/investment-dashboard-ux-design-guide/).
3. Tabulky s přilepeným záhlavím, overflow lišty akcí na mobilu, single-expand skupiny bloků – [Esri: Calcite Design System 5.2 (29. 10. 2026)](https://www.esri.com/arcgis-blog/products/developers/announcements/calcite-design-system-whats-new-in-5-2).
4. Escape zavírá jen nejvyšší vrstvu, rail navigace do ikon, pod 768 px boční panel jako spodní lišta, `aria-disabled` + vysvětlení u nedostupné položky – [Nord Design System: changelog (5.6.0, 5. 11. 2026)](https://nordhealth.design/new).
5. Žebříček: vlastní pořadí se sousedy, časová období s výchozím týdnem, „latest movers“ – [UI Patterns: Leaderboard](https://ui-patterns.com/patterns/leaderboard) (bez data).
6. Scroll-driven animace Baseline, `margin-trim`, `:navigation-source`, `random()` – [web.dev: New to the web platform in October (akt. 2. 11. 2026)](https://web.dev/blog/web-platform-10-2026).

**Zapojeno – ⚖️ výnos a propad stejně velké v Žebříčku** (bod 1 + 2)
- Ve sloupci výsledku má každý řádek vedle hlavního čísla (R na obchod / součet papíru podle řazení) stejně velké číslo „max. propad testu“ v R s oddělovačem; propad tlumeně růžový, ne křiklavě červený. Popisek „max. propad“ je klikací vysvětlivka ze slovníku. Dřív byl propad jen drobným textem ve sloupci Backtest (odtud odstraněn, zůstává obch./měs.). Záhlaví sloupce „… · R × propad“.
- Hodnota jen z pole `backtest.maxdd_r` kolekce `strategies`; když chybí, ukáže „—“. Nic se nedopočítává.
- Na desktopu širší sloupec výsledku (min. 220 px), aby se obě čísla vešla vedle sebe; na mobilu jsou vedle sebe ve sloupci karty.

**Zapojeno – 📌 přilepené záhlaví sloupců Žebříčku** (bod 3)
- Na desktopu zůstává řádek se jmény sloupců (#, Strategie, výsledek × propad, Backtest, Papírově) při posouvání přilepený těsně pod přilepenou hlavičkou čtvrti (výška se měří, `--bhh`). Na mobilu je záhlaví skryté jako dřív.
- Záznam 29. 11. v okně ✨ Co je nového (tlačítko „Vyzkoušet: Žebříček“).
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, data ze snímku publikace, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu, bez vodorovného posunu stránky, Žebříčku ani řádků (25 řádků, 25 propadů); po posunu záhlaví sloupců 6 px pod hlavičkou čtvrti; řazení „Papírově“ → „součet papíru“ + propad testu; vysvětlivka propadu se otevře. Opraveno při kontrole: ve 150px sloupci se propad zalamoval pod výsledek – sloupec rozšířen. Publikováno jako „Design 29. 11.“ (verze 49).

**Odloženo**
- Sparkline u každé strategie (bod 2) – registr strategií nemá časovou řadu papíru ani testu; potřeboval by nové pole v exportu.
- Benchmark vedle výkonu (bod 2) – stále odložený benchmark BTC (chybí data v kolekci).
- Srovnatelná období 30/90/365 dní (bod 1) a časová období žebříčku (bod 5) – papír má jen součty bez dat obchodů v registru; souvisí s odloženým výběrem období.
- Escape jen pro nejvyšší vrstvu (bod 4) – už funguje (čtvrti ignorují Esc, když je otevřené okno).
- Rail navigace / spodní lišta (bod 4) – souvisí s odloženou spodní navigací na mobilu.
- Novinky webové platformy (bod 6) – bez viditelného přínosu.
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, výběr období, světlý režim, porovnání pro Downtown, deep linking, benchmark BTC, CAGR, bump chart, odznaky, toasty, hovercard, histogram R-násobků – důvody beze změny (viz 5.–28. 11.).

## 2026-11-30 (denní běh designéra)

**Nalezené prvky**
1. „Smart Comparison“: vedle sebe jen řádky, kde se hodnoty liší (shodné sbalit), vítěz řádku u objektivního kritéria, 3–4 položky na desktopu / 2 na mobilu, u údajů datum poslední aktualizace, výběr se nesmí ztratit při návratu, nepoužívat u neúplných dat – [AI UX Playground: Smart Comparison (akt. 28. 7. 2026)](https://aiuxplayground.com/pattern/comparison).
2. Plynulé přeskládání karet a seznamů při přidání, odebrání nebo změně pořadí – [Chrome for Developers: Modern Web Guidance – guides (10. 11. 2026), sekce UI Behaviors](https://developer.chrome.com/docs/modern-web-guidance/guides).
3. Ze stejného katalogu: indikátor průběhu posunu, tlačítko nahoru podle pozice posunu, dropdowny, které se u okraje obrátí, přepínač tmavého režimu – tamtéž.
4. Dashboard: jedna hlavní otázka, akce u metriky nebo záznamu, kterého se týká, 3–5 hlavních čísel, výchozí nastavení dřív než přizpůsobení – [SaaSFrame: SaaS dashboard design (publ. 15. 9. 2026, akt. 12. 11. 2026)](https://www.saasframe.io/blog/the-anatomy-of-high-performance-saas-dashboard-design-2026-trends-patterns).
5. Karta agenta: stav (nečinný / přemýšlí / běží / pozastaven / chyba / hotovo), jméno, popis, schopnosti, akce na kartě – [Agents Kit: Agent Card (v0.1, bez data)](https://agents-ui.github.io/agents-kit/docs/agent-card).
6. Vzor srovnávací tabulky pro výběr mezi nástroji „bez schovávání stavu a pravidel“ (stručné) – [skills.sh: ux-patterns-for-developers / comparison-table (v indexu od 2. 4. 2026)](https://skills.sh/thedaviddias/ux-patterns-for-developers/comparison-table).

**Zapojeno – ⚖️ Porovnání účtů Downtownu** (bod 1 + 4; splněno odložené „porovnání i pro Downtown“ ze 7. 11.)
- Na každé kartě v Downtownu „+ Porovnat“ (max. 3, plné pole tlačítka vypne s vysvětlením); vybraná karta má obrys a text „✓ V porovnání“ (ne jen barvu). Dole přichycený pruh s výběrem, odebráním ✕, „Zrušit výběr“ a „Porovnat vedle sebe“.
- Okno (stejné jako u strategií, titulek „Porovnání Downtownu“): Pravidla (páka, TF, mince, styl, test od) · Výsledek (čistě USDT a %, účet teď, vloženo, max. účet) · Riziko (max. propad, bankroty, likvidace, nejhorší měsíc a obchod) · Obchody (počet, za měsíc, výhry, nejlepší měsíc a obchod) · Rok po roku. ★ u nejlepší hodnoty v řádku, „Jen rozdíly“, znaménko i barva u zisku/ztráty. Platí zvolené období (Zpětný test / Živě) a poznámka pod tabulkou uvádí datum dat (pole `updated`).
- Výběr zůstává při přepnutí období i při novém snímku databáze (účty, které zmizí, se z výběru vyřadí). Fokus se po zavření okna vrací na „Porovnat vedle sebe“.
- Jen pole kolekce `downtown` (`lev`, `tf`, `coins`, `tag`, `bt_start`, `backtest|live.net/net_pct/equity/deposited/peak_equity/max_dd_pct/wipes/liquidations/worst_month_pct/worst_trade/n_trades/trades_per_month/win_pct/best_month_pct/best_trade/years`, `updated`), nic se nedopočítává.

**Zapojeno – plynulé přeskládání karet Downtownu** (bod 2)
- Přepnutí období Zpětný test ↔ Živě přeřadí karty přes View Transitions (každá karta má vlastní `view-transition-name`); bez podpory nebo s omezeným pohybem se jen překreslí. Pozice posunu zůstane.
- Záznam 30. 11. v okně ✨ Co je nového (tlačítko „Vyzkoušet: Downtown“).
- Porovnání strategií v Žebříčku beze změny (titulek a poznámka se při otevření vrací na původní). Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, data přes zástupnou databázi z `research/downtown.json` (11 účtů) a `research/registry.json` (39 strategií), 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu, bez vodorovného posunu stránky, Downtownu, okna ani tabulky; 3 vybrané účty → 8 zbylých tlačítek vypnutých, tabulka 24 řádků s 15 ★, „Jen rozdíly“ 23; Esc zavře jen okno a fokus jde na „Porovnat vedle sebe“; po přepnutí na Živě výběr zůstává (3) a tabulka má skupinu „Výsledek · živě od 7. 11.“; porovnání v Žebříčku dál funguje (18 řádků, původní poznámka). Publikováno jako „Design 30. 11.“ (verze 52).

**Odloženo**
- Indikátor průběhu posunu a tlačítko nahoru (bod 3) – přilepená hlavička čtvrti už má pruh průběhu i „↑ Nahoru“ (20. 11.).
- Stav agenta na kartě (bod 5) – kolekce nemají živý stav běhu agentů (běží / chyba); jen popis z dat by byl vymyšlený. Zvážit, až export přidá čas a výsledek posledního běhu.
- Dropdowny u okraje, přepínač tmavého režimu (bod 3) – nabídka „Více ▾“ se vejde; světlý režim důvody beze změny.
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, výběr období, světlý režim, deep linking, benchmark BTC, CAGR, bump chart, odznaky, toasty, hovercard, histogram R-násobků, sparkline strategií – důvody beze změny (viz 5.–29. 11.).

## 2026-12-01 (denní běh designéra)

**Nalezené prvky**
1. Widget „Data Freshness“: čas posledního indexu pro každý zdroj zvlášť, do 24 h relativně („před 2 hodinami“), nad 24 h absolutně; má odhalit nečekané zastarání přímo v aplikaci – [Palantir Foundry Workshop: Data Freshness](https://palantir.com/docs/foundry/workshop/widgets-data-freshness/) (bez data, © 2026).
2. „Data refresh indicator“: kdy se obsah naposledy obnovil a za jak dlouho se obnoví znovu; varianty relativní čas, časové razítko, odpočet / interval a jejich kombinace – [City of Calgary Summit: Data refresh indicator](https://summit.calgary.ca/components/text-and-data-overview/data-refresh-indicator.html) (bez data).
3. Stavový řádek čerstvosti s hranicí zastarání nastavenou volajícím a akcí obnovy – [21st.dev / klyv-ui: Data Freshness](https://21st.dev/@klyv-ui/components/data-freshness.md) (bez data).
4. Žebříček s váhami podle uživatele: levý panel vybírá a váží kategorie, pravý ukazuje pořadí, heatmapa po kategoriích, upozornění na malý vzorek – [Jung a kol.: Who Defines „Best“? (FAccT ’26, arXiv 2604.21769, 23. 4. 2026)](https://www.alphaxiv.org/abs/2604.21769.md).
5. Katalog návodů (nově mj. Persistent App Tours, Stack Drill Down, Swipe to reveal, Pull to Reveal, Physics Based Easing, Respect Operating System Text Scale) – [Chrome for Developers: Modern Web Guidance guides (publ. 10. 11. 2026)](https://developer.chrome.com/docs/modern-web-guidance/guides.md.txt).
6. Přehled stálých vzorů 2026 (přilepená navigace, mřížka karet, plovoucí akční tlačítko, hledání při psaní, přepínač tmavého režimu…) – [Design Shack: 10 UI Patterns That Users Still Love in 2026](https://designshack.net/articles/ux-design/best-ui-patterns/) (bez data, obecné).

**Zapojeno – 🩺 Stav dat** (bod 1 + 2 + 3; splněn odložený „semafor čerstvosti pro všechny kolekce“ z 19. 11. – kolekce `strategies` se ukáže poctivě jako „bez času“)
- V horní liště v „Stavu města“ tlačítko „Data“ (na mobilu do 420 px jen ikona) se stavem tvarem i barvou: ● vše čerstvé, ▲ + počet zpožděných zdrojů, točící se kroužek při načítání. Popisek pro čtečky říká počet.
- Okno „Jak čerstvá jsou čísla“: souhrn (čerstvé / zpožděné / bez rytmu, bez času nebo prázdné), legenda a řádek pro každou z 10 kolekcí (`accounts`, `brain`, `ailab`, `strategies`, `downtown`, `positions`, `degen`, `scout`, `future`, `liquidity`): co kolekce plní, počet dokumentů, čas posledních dat (do 24 h relativně + přesný čas, nad 24 h přesný čas + relativně), obvyklý rytmus, pruh stáří s ryskou hranice zpoždění, „Příště čekáno: za ~X“ / „Měla dorazit před X“ a tlačítko „Otevřít →“ do čtvrti. Zpožděné nahoře.
- Čas = nejnovější pole `updated` v dokumentech kolekce (stejná funkce jako štítky v Downtownu a Laboratoři), ne čas načtení; přepočet každou minutu. Zpožděno = starší než 1,5× rytmus + 1 h. Rytmus jen tam, kde je doložený: `city-accounts.yml` denně (accounts, brain), `ai-lab.yml` denně, `downtown.yml` každé 4 h, přenos pozic a Degentownu jednou za hodinu, registr denní úlohou; Draft City, $1M Future a Likvidita „rytmus neuveden“ (jen stáří).
- Položka „Stav dat“ v paletě Ctrl K (Nápověda) a záznam 1. 12. v okně ✨ Co je nového.
- Nové jsou jen čtecí odběry `onSnapshot` stejných kolekcí; existující čtení, kolekce, pole, capabilities, čtvrti, odkazy i 3D město beze změny. Nic se nedopočítává.

**Zjištěno při kontrole**: kolekce `downtown` v databázi Agentownu má 8 dokumentů s posledním `updated` 6. 11. 2026 23:55 UTC (rytmus 4 h) – Downtown v Agentownu je ~25 dní pozadu. Nové okno to ukazuje jako jediný zpožděný zdroj.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, data přes zástupnou databázi ze snímku všech 10 kolekcí, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu, bez vodorovného posunu stránky ani okna; 10 řádků, 1 zpožděný (Downtown), souhrn 5 / 1 / 4; Esc zavře okno a fokus se vrátí na „Data“; „Otevřít →“ u Downtownu otevře Downtown; paleta „stav dat“ + Enter otevře okno. Opraveno při kontrole: na mobilu se tlačítko a dvě čísla v liště překrývala – pod 420 px jen ikona; zavírací tlačítko a „Otevřít →“ v řádku na mobilu přesunuty vpravo nahoru. Publikováno jako „Design 1. 12.“ (verze 53).

**Odloženo**
- Žebříček s vlastními vahami (bod 4) – zajímavé, ale složené skóre by bylo nové dopočítané číslo; zvážit jako „ukázaný výpočet“ z polí registru, až bude jasné, které váhy dávají smysl.
- Persistent App Tours, Stack Drill Down, Swipe / Pull to Reveal (bod 5) – prohlídka města už existuje; gesta bez přínosu pro tabulky.
- Obecné vzory z bodu 6 – stránka je už má (přilepená hlavička, karty, hledání, paleta).
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, výběr období, světlý režim, deep linking, benchmark BTC, CAGR, bump chart, odznaky, toasty, hovercard, histogram R-násobků, sparkline strategií, stav agenta na kartě – důvody beze změny (viz 5.–30. 11.).

## 2026-12-02 (denní běh designéra)

**Nalezené prvky**
1. Nápovědy posunu: u vodorovných pásů (taby, čipy) maska na okraji řízená posunem (scroll-driven animace s registrovanými `@property`), u tabulek a obsahu, který musí zůstat čitelný, stín na straně se skrytým obsahem (scroll-state dotazy, záložně vrstvené pozadí `local`/`scroll`); nápověda je nutná, když je posuvník skrytý – [Chrome for Developers: Modern Web Guidance – Scrollability affordance hints](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-atoms/scrollability-affordance-hints.md.txt) (bez data).
2. Taby: přetékající pás posouvat (výchozí), okraje s obsahem rozplynout, `scroll-padding` podle velikosti masky, vybraný tab při každé změně posunout do pohledu jen uvnitř pásu – [Chrome for Developers: Modern Web Guidance – Tabs](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/tabs.md.txt) (bez data).
3. Utilita „scroll-fade“ (maska místo překryvu, statický okraj bez podpory) – [shadcn/ui: scroll-fade](https://ui.shadcn.com/docs/utils/scroll-fade) (bez data).
4. DevTools: návrhy kontrastu APCA pro světlý text na tmavém, editor `position-area` pro anchor positioning – [Chrome for Developers: New in DevTools – November 2026 (20. 10. 2026)](https://developer.chrome.com/blog/new-in-devtools-november-2026/).
5. Rozhraní pro sledování dlouho běžících agentů: kancelář s „pracovišti“ agentů, časová osa po úkolech, avatary sub-agentů – [Zhao a kol.: AgentGUI (arXiv 2607.26300v2, 4. 8. 2026)](https://www.alphaxiv.org/abs/2607.26300.md); čtyři vzory ukazování práce agenta (časová osa, sbalení do souhrnu, jednořádkový stav) – [LukeW: Showing the Work of Agents in UI (17. 2. 2026)](https://www.lukew.com/ff/entry.asp?2142) přes [Samsen knowledge (ověř. 22. 3. 2026)](https://samsen-knowledge.pages.dev/external/ai-assisted-design/agent-ui-progressive-disclosure-patterns).
6. Rozložení výsledků obchodů (distribution curves v2) – [TradesViz blog: Distribution curves (18. 11. 2026)](https://www.tradesviz.com/blog/?tag=ui); dot-grid ilustrace laděné k motivu – [Microsoft Core AI Design System: changelog (Illicon, 1. 12. 2026)](https://microsoft.github.io/coreai-design-system/overview/Changelog.md).

**Zapojeno – ↔ nápovědy posunu** (bod 1 + 2 + 3)
- Pás sekcí v přilepené hlavičce čtvrti (`.bh-nav`, všechny čtvrti): místo stálého pravého ztmavení se okraj rozplyne jen na straně, kam se dá posunout (levý se objeví po posunu, pravý zmizí na konci), na mobilu i na desktopu (Degentown a Draft City se při 1280 px nevejdou a dřív neměly žádnou nápovědu). Čistě CSS (`animation-timeline: scroll(self inline)` + `@property`), funguje i s omezeným pohybem; bez podpory zůstává původní statický okraj. `scroll-padding-inline` 28 px.
- Aktivní sekce v pásu dojede do pohledu plynule (dřív skok) a s rezervou, aby nezůstala pod maskou; s omezeným pohybem bez animace.
- Tabulkové boxy Degentownu (`.dg-box`, zelená záře), Draft City (`.sc-box`, jantarová) a tabulka porovnání (`.cmp-wrap`, azurová): jemná záře na straně se skrytými sloupci nebo řádky, na konci posunu zmizí. Vrstvené pozadí `local`/`scroll` (bez JS, všechny prohlížeče); boxy mají místo průhledného pozadí stejnou neprůhlednou barvu.
- Záznam 2. 12. v okně ✨ Co je nového (tlačítko „Vyzkoušet: Draft City“).
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny; žádná nová čísla.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, data ze snímku publikace, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu, bez vodorovného posunu stránky (šířka 375 / 1280; přetékající taby jen uvnitř posuvného pásu jako dřív); maska pásu sekcí na začátku 0 / 28 px, po posunu obě strany; tabulka Draft City 341/770 px na mobilu ukazuje záři vpravo, po posunu na obou stranách; okno porovnání strategií (3 strategie) na mobilu beze změny rozložení; stejné kolekce databáze jako původní verze. Publikováno jako „Design 2. 12.“ (verze 54).

**Odloženo**
- Kontrast APCA (bod 4) – tlumené popisky mají na tmavém pozadí dostatečný kontrast; samostatná revize typografie spolu s odloženým `text-scale`.
- Kancelář agentů / časová osa úkolů (bod 5) – kolekce nemají živý stav běhů agentů (stejný důvod jako „stav agenta na kartě“ 30. 11.); AI Lab už má stopu kol výzkumu.
- Rozložení výsledků obchodů (bod 6) – stále jen posledních 12 obchodů (`last_trades`), viz histogram R-násobků 28. 11.
- Dot-grid ilustrace (bod 6) – dekorace bez informace; město má 3D scénu.
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, výběr období, světlý režim, deep linking, benchmark BTC, CAGR, bump chart, odznaky, toasty, hovercard, histogram R-násobků, sparkline strategií, stav agenta na kartě, žebříček s vlastními vahami – důvody beze změny (viz 5. 11.–1. 12.).

## 2026-12-03 (denní běh designéra)

**Nalezené prvky**
1. Progresivní rozostření pod pevnou hlavičkou (vrstvené rozostření s maskami místo jedné ostré hrany), ovládací vrstvy oddělené od obsahu, pružinová odezva jen jako potvrzení vstupu (150–250 ms u stavů, s omezeným pohybem bez animace), view transitions, paleta příkazů, tmavý vzhled jako výchozí sada tokenů – [Gleam Studio: UI Design Trends 2026 (6. 10. 2026)](https://www.gleamstudio.design/blog-post/ui-design-trends-2026).
2. Technika vrstveného „gradient blur“ (několik vrstev, každá pro jedno pásmo síly, maska řídí přechod; víc vrstev = vyšší cena) – [DEV: Recreating iOS-style gradient blur on the web (únor 2026)](https://dev.to/xujunhao/recreating-ios-style-gradient-blur-on-the-web-4d45).
3. Pružinové křivky v CSS přes `linear()` na `scale`/`transform`, ne na `opacity`; vypnout při `prefers-reduced-motion` – [Chrome for Developers: Modern Web Guidance – Physics Based Easing](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/physics-based-easing.md.txt) (bez data; index návodů publ. 1. 12. 2026).
4. Zmenšující se hlavička při posunu (scroll-driven animace, `scroll-padding-top` kvůli WCAG 2.4.11) – [Chrome for Developers: Shrinking header on scroll](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-atoms/shrinking-header-on-scroll.md.txt) (bez data).
5. Progress ring z nativního `<progress>` s `conic-gradient` a `@property` – [Chrome for Developers: Progress ring](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/progress-ring.md.txt) (bez data).
6. Týdenní přehled deníku obchodů: dlaždice ziskové týdny / medián týdne / nejhorší týden, P&L a propad po týdnech na společné ose, srovnávací tabulka proti minulému období – [TradesViz: Weekly View (23. 9. 2026)](https://www.tradesviz.com/blog/weekly-view/).
7. Designové trendy na prosinec: card-based sekce, základy přístupnosti, zakázané vzory (falešné odpočty, drobný šedý text) – [Mean CEO: Design Trends December 2026 (1. 12. 2026)](https://blog.mean.ceo/design-trends-december-2026/).

**Zapojeno – 🌫️ postupné rozostření pod přilepenou hlavičkou čtvrti** (bod 1 + 2)
- Ve všech celostránkových čtvrtích (`section.board`: Žebříček, Downtown, Laboratoř, Mozek, AI Lab, Kronika, $1M Future, Likvidita, Draft City, Degentown): když je hlavička přilepená, obsah, který pod ni zajíždí, se v pásu od horního okraje po ~30 px pod hlavičkou postupně rozmaže (4 vrstvy 1 / 2,5 / 5 / 10 px s maskami) a ztmaví. Dřív byl nad i kolem hlavičky ostře vidět text a grafy pod ní. Výška pásu se měří z hlavičky (na mobilu dvouřádková). Přilepené záhlaví sloupců Žebříčku a tabulek zůstává nad pásem ostré. Bez podpory `backdrop-filter` jen tmavý přechod. Pás nepřijímá klepnutí.

**Zapojeno – 🌀 pružinová odezva přepínačů** (bod 1 + 3)
- Hvězdička, „+ Porovnat“, filtrovací čipy, segmenty (řazení, období, zobrazení, Pozice), tlačítko hustoty, „Jen rozdíly“, taby horní lišty, sekce a „↑ Nahoru“ v hlavičce, „Profil strategie“: při stisku se lehce zmenší a vrátí s malým přešvihem (křivka `linear()` tlumené pružiny na vlastnosti `scale`, 0,5 s); zapnutá hvězdička, porovnání a čip krátce „cvaknou“. Jen při `prefers-reduced-motion: no-preference`, na vypnutá tlačítka nepůsobí.
- Záznam 3. 12. v okně ✨ Co je nového (tlačítko „Vyzkoušet: Laboratoř“).
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny; žádná nová čísla.

**Ověření**: Playwright (Chromium) se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, data ze snímku publikace, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (jen zablokovaná písma z Google Fonts v sandboxu, stejně jako původní verze), bez vodorovného posunu stránky ani čtvrtí; pás rozostření v Laboratoři, Žebříčku, Kronice a Degentownu přes celou šířku od horního okraje, výška 100 px (desktop) / 142 px (mobil s dvouřádkovou hlavičkou); záhlaví sloupců Žebříčku zůstává ostré nad pásem. Publikováno jako „Design 3. 12.“ (verze 55).

**Odloženo**
- Zmenšující se hlavička (bod 4) – přilepená hlavička čtvrti se už zužuje na lištu (20. 11.).
- Progress ring (bod 5) – ukazatel vzorku n/30 už má dílky; kroužek by stejné číslo jen kreslil jinak.
- Týdenní přehled (bod 6) – účty mají jen roky (`years`) a posledních 12 obchodů, ne týdny; souvisí s odloženou měsíční mapou výnosů a výběrem období.
- Obecné trendy z bodu 7 – stránka je má (karty, přístupné stavy, bez falešných odpočtů).
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, výběr období, světlý režim, deep linking, benchmark BTC, CAGR, bump chart, odznaky, toasty, hovercard, histogram R-násobků, sparkline strategií, stav agenta na kartě, žebříček s vlastními vahami, kontrast APCA, kancelář agentů – důvody beze změny (viz 5. 11.–2. 12.).
## 2026-12-04 (denní běh designéra)

**Nalezené prvky**
1. Tlačítko kopírovat: jedno tlačítko u každého obsahu, `aria-label` pojmenuje, co se kopíruje (stejná tlačítka „Kopírovat“ jsou pro čtečky nerozlišitelná), zpětná vazba pro úspěch i chybu v `role="status"`, tlačítko se během potvrzení nevypíná, opakované tlačítko viditelné i na dotyku – [Chrome for Developers: Modern Web Guidance – Copy button](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/copy-button) (index návodů publ. 1. 12. 2026).
2. Vyrovnané řádky textu: `text-wrap: balance` pro víceřádkové nadpisy, `pretty` proti osamoceným slovům, `text-fit` pro „lockupy“ s řádky přes celou šířku – [Chrome for Developers: Equal-Width Text Lines](https://developer.chrome.com/docs/modern-web-guidance/guides/visual-design/equal-width-text-lines) (bez data).
3. Teaser: konec ořezaného obsahu rozplynout maskou (ne poloprůhledným překryvem), délka přechodu v `lh`, ovládací prvky mimo rozplynutou část – [Chrome for Developers: Teaser](https://developer.chrome.com/docs/modern-web-guidance/guides/visual-design/teaser) (bez data).
4. Drobečková navigace: `<nav>` + `<ol>`, aktuální stránka `aria-current="page"` a odlišená i jinak než barvou, oddělovače v CSS, na úzkém displeji sbalit prostředek – [Chrome for Developers: Breadcrumbs](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/breadcrumbs) (bez data).
5. Katalog vzorů dashboardů: meta informace (zdroj dat, upozornění, čas aktualizace, **anotace** – autorské značky u bodů změny), prahové štítky, „detail on demand“ – [Dashboard Design Patterns (Bach a kol.)](https://dashboarddesignpatterns.github.io/patterns.html) (bez data).
6. Trendy dashboardů 2026: personalizace, datový storytelling, krátké mikrointerakce, container queries – [The Weekly Signal: Dashboard Futures 2026 (24. 2. 2026)](https://buttondown.com/designSignalAI/archive/dashboard-futures-2026-design-patterns/) (obecné).

**Zapojeno – 📋 Kopírovat shrnutí i v Downtownu** (bod 1; splněno odložené „kopírování pro Downtown“ z 22. 11.)
- Každá karta divoké strategie má pod pravidly tlačítko „Kopírovat shrnutí účtu“ (stejná sdílená funkce jako u účtů Laboratoře: zápis do schránky v kliknutí, ✓ „Zkopírováno“ až po úspěchu, hláška v `role="status"`, náhradní označený text, když rámec schránku odmítne). Popisek pro čtečky nese jméno účtu. Oranžový akcent Downtownu.
- Text jen z polí kolekce `downtown` pro zvolené období (Zpětný test / Živě): jméno, styl, TF, mince, páka, čistě USDT a %, vloženo, účet teď a max., max. propad, bankroty, likvidace, obchody, výhry, nejlepší/nejhorší měsíc a obchod, roky, otevřená pozice, poslední 3 obchody, pravidla, datum dat (`updated`) a věta „jen papír, pozorování, ne signál ani doporučení“. Nic se nedopočítává.
- Otevřená pozice na kartě i ve shrnutí: vstup a likvidace zaokrouhlené a s českým formátem (dřív syrové „16551.06383“), u data zahájení i rok.

**Zapojeno – ✍️ vyrovnané nadpisy a odstavce** (bod 2)
- Nadpisy čtvrtí, karet, oken a dlaždice „nejlepší“ mají `text-wrap: balance` (víceřádkový nadpis bez jednoho slova na druhém řádku); odstavce, pravidla, poznámky, historie obchodů a prázdné stavy `text-wrap: pretty`. Bez podpory se text zalamuje jako dřív.
- Záznam 4. 12. v okně ✨ Co je nového (tlačítko „Vyzkoušet: Downtown“).
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright (Chromium) se skutečnou Three.js r160 (sparse klon z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, data ze snímku publikace, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (původní verze stejně), bez vodorovného posunu stránky ani Downtownu; 8 karet, 8 tlačítek; klik → stav „ok“ a ve schránce shrnutí (13 řádků, čísla shodná s kartou); stejné kolekce databáze jako původní verze. Opraveno při kontrole: datum otevřené pozice bez roku a nezaokrouhlené ceny. Publikováno jako „Design 4. 12.“ (verze 57).

**Odloženo**
- Teaser (bod 3) – stránka nemá obsah ořezaný u zdroje; dlouhé texty jsou v rozbalovacích `<details>`.
- Drobečková navigace (bod 4) – čtvrti jsou ploché (jedna úroveň pod městem), cestu ukazuje hlavička čtvrti a „Zavřít“; přínos až při vnořených detailech.
- Anotace v křivkách (bod 5) – zajímavé (např. značka začátku živého papíru), ale kolekce nemá seznam událostí; jen pevně zapsaná data by mohla zastarat. Zvážit, až export přidá pole s událostmi účtu.
- `text-fit` (bod 2) – nadpisy čtvrtí jsou jednořádkové a experimentální vlastnost by nic nepřinesla.
- Obecné trendy z bodu 6 – personalizace (hustota, hvězdičky) a mikrointerakce už stránka má.
- Kopírování pro Otevřené pozice – jiný tvar řádků; doplnit, pokud bude zájem.
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, výběr období, světlý režim, deep linking, benchmark BTC, CAGR, bump chart, odznaky, toasty, hovercard, histogram R-násobků, sparkline strategií, stav agenta na kartě, žebříček s vlastními vahami, kontrast APCA, kancelář agentů – důvody beze změny (viz 5. 11.–3. 12.).
## 2026-12-05 (denní běh designéra)

**Nalezené prvky**
1. Klouzající podtržení / zvýraznění aktivního tabu přes CSS anchor positioning (`anchor-name` na aktivní položce, pseudo-prvek s `position-anchor`, přechod `inset` jen bez omezeného pohybu, `forced-colors` se systémovou barvou, stav dál v `aria-current` / `aria-selected`, bez podpory statický okraj) – [Chrome for Developers: Modern Web Guidance – Anchor Positioning Tab Underline](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/anchor-positioning-tab-underline) (index návodů publ. 1. 12. 2026).
2. Barva a tloušťka posuvníku: `scrollbar-color` + `scrollbar-width: thin`, barvy v custom properties, palec ≥ 3 : 1 proti stopě i pozadí (WCAG 1.4.11), záloha `::-webkit-scrollbar` jen pro starší cíle – [Chrome for Developers: Customize the color or thickness of a scrollbar](https://developer.chrome.com/docs/modern-web-guidance/guides/visual-design/customize-scrollbar-color-and-thickness) (bez data).
3. Posuvník při vysokém kontrastu: `@media (prefers-contrast: more)` přepne na černou/bílou, barvu posuvníku neanimovat – [Chrome for Developers: Adapt scrollbar to high-contrast preferences](https://developer.chrome.com/docs/modern-web-guidance/guides/visual-design/adapt-scrollbar-to-contrast-preferences) (bez data).
4. Info tipy jen pro doplňkový kontext, podstatné pravidlo patří viditelně do rozhraní, krátké a u prvku, který vysvětlují – [NN/g: Why So Many Info Tips Are Bad (K. Kaplan, 23. 1. 2026)](https://www.nngroup.com/articles/info-tips-bad/).
5. Žebříček s ikonou trendu (nahoru / dolů / beze změny + volitelná změna) – [shadcnblocks: Leaderboard with Trends (27. 1. 2026)](https://www.shadcnblocks.com/block/leaderboard3).
6. Katalog Modern Web Guidance (publ. 1. 12. 2026) – mj. Visually Stable Font Fallbacks, Interactive content in 3D scenes, Scroll Position Aware Elements – [Chrome for Developers: guides](https://developer.chrome.com/docs/modern-web-guidance/guides).

**Zapojeno – 🛷 klouzající výběr v přepínačích a v pásu sekcí** (bod 1)
- Přepínače `.seg` (Řadit podle, Seznam / Karty, Účet, Období v Downtownu, Laboratoři, Mozku, AI Labu, Simulace v $1M Future) a `.posd-seg` (Otevřené pozice): zvýraznění vybrané volby je jedna „pilulka“ ukotvená k zapnutému tlačítku a při změně plynule (pružinová křivka `--spring`) přejede na novou volbu. Barvy beze změny (chrom, červený Downtown, zlatá $1M Future).
- Pás sekcí v přilepené hlavičce čtvrti (`.bh-nav`, scrollspy): azurový rámeček aktivní sekce klouže za posunem stránky.
- `anchor-scope` drží každou skupinu zvlášť; celé jen v `@supports` (anchor-scope + position-anchor + anchor()), jinde beze změny. Omezený pohyb = skok bez animace; `forced-colors` = obrys `Highlight`. Stav dál nese `aria-pressed` / `aria-current`.

**Zapojeno – 🎚️ posuvník v barvě čtvrti** (bod 2 + 3)
- Posuvníky čtvrtí (`section.board`), oken (paleta, porovnání, pozice, zkratky, Co je nového, Stav dat), panelu budovy, tabulek Degentownu / Draft City / porovnání, prohlídky a pásu dnů: palec v barvě čtvrti smíchaný s pozadím (Žebříček magenta, Downtown červená, Laboratoř azurová, Mozek mátová, AI Lab limetková, Kronika oranžová, $1M Future zlatá, Likvidita oranžová, Draft City jantarová, Degentown zelená, Pozice zlatá), stopa téměř černá; vnitřní boxy tenké. Dřív světle šedé systémové.
- `prefers-contrast: more` → bílý palec na černé, plná šířka; `forced-colors` → systémový posuvník. Barva se neanimuje.
- Záznam 5. 12. v okně ✨ Co je nového (tlačítko „Vyzkoušet: Downtown“).
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny; žádná nová čísla.

**Ověření**: Playwright (Chromium 158) se skutečnou Three.js r160 (sparse klon z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, data ze snímku publikace, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (jen zablokovaná písma, stejně jako původní verze), bez vodorovného posunu stránky ani 10 čtvrtí; pilulka sedí na zapnutém tlačítku ve všech přepínačích Žebříčku, Downtownu, Laboratoře, Mozku, AI Labu a $1M Future i po přepnutí; v Laboratoři po posunu klouže v pásu sekcí; posuvník Downtownu červený (se zapnutými posuvníky v Chromiu). Publikováno jako „Design 5. 12.“ (verze 58).

**Odloženo**
- Info tipy (bod 4) – vysvětlivky pojmů už jsou krátké a u pojmu (16. 11.); bez nového nálezu ke změně.
- Ikona trendu v žebříčku (bod 5) – šipky ▲N / ▼N od minulé návštěvy už jsou (10. 11.).
- Stabilní záložní písma (`size-adjust`, bod 6) – metriky písem z Google Fonts nejdou v sandboxu změřit (písma blokovaná); zvážit, až půjde ověřit posun rozložení.
- Klouzající výběr v horní liště – aktivní čtvrť může být schovaná v „Více ▾“, kotva by chyběla; zvážit s `position-visibility` po testu.
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, výběr období, světlý režim, deep linking, benchmark BTC, CAGR, bump chart, odznaky, toasty, hovercard, histogram R-násobků, sparkline strategií, stav agenta na kartě, žebříček s vlastními vahami, kontrast APCA, kancelář agentů, teaser, drobečková navigace, anotace – důvody beze změny (viz 5. 11.–4. 12.).

## 2026-12-06 (denní běh designéra)

**Nalezené prvky**
1. Animace do vlastní velikosti obsahu: `interpolate-size: allow-keywords` a přechod `block-size` z 0 na `auto` (bez JS a bez triku s `max-height`), `calc-size()` pro výpočty s `auto`, vypnout při omezeném pohybu, bez podpory skok – [Chrome for Developers: Modern Web Guidance – Animate to Intrinsic Sizes](https://developer.chrome.com/docs/modern-web-guidance/guides/css/animate-to-intrinsic-sizes) (index návodů publ. 1. 12. 2026), [MDN: interpolate-size](https://developer.mozilla.org/docs/Web/CSS/Reference/Properties/interpolate-size).
2. Směrové přechody mezi pohledy v jednostránkové aplikaci: typ přechodu `forward` / `backward` v `startViewTransition({ types })`, výběr animace přes `:active-view-transition-type()`, posun jen přes `transform`, ne `linear`, s omezeným pohybem bez animace – [Chrome for Developers: Directional Navigation Transitions](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/directional-navigation-transitions) (bez data).
3. Vzor žebříčku: karta s řádky pořadí · avatar · jméno · změna se šipkou a barvou podle znaménka · hodnota zarovnaná vpravo, na telefonu užší avatar a širší jméno – [Appian: Leaderboard Pattern (doc. 26.10)](https://docs.appian.com/suite/help/26.10/leaderboard-pattern.html).
4. Opakující se vzory dashboardů: tmavý režim s neonovými akcenty, modulární mřížka karet, souhrnné KPI nahoře, „pulz“ živých panelů, barevné stavové štítky, 3D/prostorový kontext vedle dat, filtry a hledání nad tabulkami – [Muzli: 50 Best Dashboard Design Examples for 2026 (1. 11. 2025)](https://www.muz.li/blog/best-dashboard-design-examples-inspirations-for-2026).
5. Katalog Modern Web Guidance (publ. 1. 12. 2026) – mj. Viewport-Aware Dropdowns, Interest Triggered Action Previews, Respect Operating System Text Scale, Context Menu – [Chrome for Developers: guides](https://developer.chrome.com/docs/modern-web-guidance/guides.md.txt).

**Zapojeno – 🪗 plynulé rozbalování** (bod 1)
- Všechny rozbalovací části (`<details>`): Profil strategie v Žebříčku (exkluzivní akordeon), Kontrola účtu a Poslední obchody na kartách účtů (Laboratoř, Mozek, AI Lab, $1M Future…), Poslední obchody v Downtownu, Detail kola v AI Labu, Rozpis obchodů v Kronice. Obsah se při otevření rozroste z nuly do své výšky (`::details-content` + `block-size: auto`, 0,38 s) a zároveň se objeví; při zavření se plynule stáhne. Dřív naráz poskočil a posunul vše pod ním.
- Jen CSS v `@supports (interpolate-size) and selector(::details-content)` a `prefers-reduced-motion: no-preference`; jinde se otevírá naráz jako dřív. `overflow-clip-margin` drží rámečky fokusu uvnitř viditelné. Hledání na stránce (Ctrl F) dál rozbalí shodu.
- Záznam 6. 12. v okně ✨ Co je nového (tlačítko „Vyzkoušet: Žebříček“).
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny; žádná nová čísla.

**Ověření**: Playwright (Chromium) se skutečnou Three.js r160 (sparse klon z GitHubu, CDN v sandboxu blokované) a WebGL SwiftShader, data ze snímku publikace, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb konzole (původní verze stejně), bez vodorovného posunu stránky ani Žebříčku; Profil strategie po kliknutí začíná na výšce shrnutí (39 px) a dorůstá na plnou výšku (240 px desktop, 455 px mobil), obsah neoříznutý; v samostatném testu otevření 18 → 218 px a zavření zpět v ~0,4 s, s omezeným pohybem okamžitě. Publikováno jako „Design 6. 12.“ (verze 59).

**Odloženo**
- Směrové přechody mezi čtvrtěmi (bod 2) – čtvrti jsou překryvy nad 3D městem s vlastním přeletem kamery a otevíráním z palety, „Více ▾“ i odkazů; směr podle pořadí v liště by se s přeletem kamery mohl tlouct. Zvážit po samostatném testu přepínání čtvrť → čtvrť.
- Vzor žebříčku s avatarem a šipkou změny (bod 3) – Žebříček už má pořadí, šipky ▲/▼ od minulé návštěvy a hodnotu se znaménkem; avatary odloženy dříve.
- Obecné vzory dashboardů (bod 4) – stránka je má (neon na tmavé, bento souhrn, stavové štítky, 3D město, filtry a hledání).
- Viewport-Aware Dropdowns, náhledy na najetí, text scale OS, kontextové menu (bod 5) – nabídka „Více ▾“ se vejde; náhledy jsou obdobou odložených interest invokers; ostatní bez zjevného přínosu.
- Spodní navigace na mobilu, avatary, měsíční mapa výnosů, výběr období, světlý režim, deep linking, benchmark BTC, CAGR, bump chart, odznaky, toasty, hovercard, histogram R-násobků, sparkline strategií, stav agenta na kartě, žebříček s vlastními vahami, kontrast APCA, kancelář agentů, teaser, drobečková navigace, anotace, stabilní záložní písma – důvody beze změny (viz 5. 11.–5. 12.).

## 2026-12-07 (denní běh designéra)

**Nalezené prvky**
1. Štítky blízkosti u otevřených pozic: červený do 5 % od stopu (nebo za ním), zelený do 5 % od cíle – [TradesViz: Open Trades Summary (15. 7. 2026)](https://www.tradesviz.com/blog/open-trades-summary/).
2. Krátký seznam výjimek před stejně těžkými dlaždicemi, význam nejen barvou, živá obnova bez ztráty posunu a fokusu – [UXMagic: Dashboard UI design trends 2026 (17. 11. 2026)](https://uxmagic.ai/blog/dashboard-ui-trends-2026).
3. Řazení na přání: jedna hláška v `role="status"`, stav v `aria-pressed`, fokus zůstává na tlačítku – [Chrome for Developers: dynamic sort (akt. 10. 11. 2026)](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/dynamic-sort).
4. Vzdálenost ke stopu / cíli v detailu pozice, řazení sloupců – [cTrader: Trade Watch](https://help.ctrader.com/ctrader/interface/trade-watch).
5. Zavření okna kliknutím mimo (`closedby="any"`) – [Chrome for Developers: light-dismiss (akt. 4. 11. 2026)](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/light-dismiss-a-dialog).
6. Vzory žebříčků (klouzavá okna, normalizace, zveřejněná pravidla) – [Upscend (5. 2. 2026)](https://upscend.com/blogs/9-leaderboard-design-patterns-to-reduce-burnout-ux).

**Zapojeno – ⏱ Otevřené pozice: Co hlídat** (bod 1 + 2 + 3 + 4)
- Nahoře v okně Pozice výpis pozic do 5 % od stopu, likvidace nebo cíle (nejvýš 3 + 3, symbol ⚠ / ◎ i text), počet bez pevného stopu a bez ceny; klik skočí na kartu.
- Na každé kartě pod cenovým žebříkem „ke stopu X % · k cíli Y %“ = o kolik se musí pohnout cena teď. Jen z polí `now`, `stop`, `liq`, `targets`. U trailing stopů „nejvýš X %“ (data mají jen uvedený stop). Po T1 se počítá k T2. Downtown starší než 24 h se s novou cenou nesrovnává.
- Řazení: Podle části (výchozí, jako dřív) / Nejblíž stopu / Nejblíž cíli / Pohyb od vstupu; bez hodnoty na konci.
- Obnova dat už neshodí fokus ani posun okna.
- Záznam 7. 12. v okně ✨ Co je nového. Kolekce, pole, capabilities, čtvrti, odkazy a 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160, kolekce `positions` a `downtown` ze živé databáze (ostatní ze snímku), 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (jen zablokovaná písma, původní verze stejně), bez vodorovného posunu okna, Downtownu, Laboratoře a Likvidity; 10 karet jako v původní verzi, řazení, skok na kartu i zachování fokusu fungují. Publikováno jako „Design 7. 12.“ (verze 60).

**Zjištěno (mimo design)**: kolekce `downtown` v databázi Agentownu má poslední `updated` 6. 11. 2026 – přenos Downtownu do Agentownu zřejmě neběží.

**Odloženo**
- `closedby="any"` (bod 5) – okno Pozice a další už zavírá klik mimo vlastním kódem.
- Klouzavá okna v žebříčku (bod 6) – data nemají výsledky po týdnech; pravidla a vzorek už zobrazené jsou.
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–6. 12.).

## 2026-12-08 (denní běh designéra)

**Nalezené prvky**
1. Vlastní adresa pro každou záložku dashboardu: odkaz otevře rovnou danou záložku, přejmenování odkaz nerozbije – [SmartSuite: Deep links for dashboard tabs (24. 2. 2026)](https://www.smartsuite.com/whats-new/dashboards-deep-links-for-tabs).
2. Adresa a obrazovka se drží v souladu oběma směry; do adresy patří aktivní pohled, ne přechodný stav ani citlivá data; větší změna = nový krok historie – [Dynatrace: URL sharing](https://developer.dynatrace.com/develop/guides/navigation/url-sharing/) (bez data).
3. Čitelné názvy v adrese, funkční Zpět, žádný složitý stav – [A. Alfy: Your URL is your state (31. 10. 2025)](https://alfy.blog/2025/10/31/your-url-is-your-state.html).
4. Aréna obchodních agentů: pořadí podle dolní meze 95% Wilsonova intervalu, málo obchodů = za kvalifikované, oddělené ověřené a samohlášené údaje – [CoinRithm](https://www.coinrithm.com/en/crypto-trading-agent-arena).
5. Samostatná stránka propadů s dobou zotavení, kontrola limitů účtu – [TradesViz: updates 1–4/2026](https://www.tradesviz.com/blog/apr-2026-updates/).
6. Vodopád příčin změny, výsledek proti plánu – [925 Studios: SaaS dashboards (2026)](https://www.925studios.co/blog/saas-dashboard-design-examples-2026).
7. `random()`, `margin-trim`, `position-visibility`; scroll-driven animace jsou Baseline – [web.dev: New to the web platform in October (29. 10. 2026)](https://web.dev/blog/web-platform-10-2026?hl=en).

**Zapojeno – 🔗 odkaz přímo do čtvrti** (bod 1 + 2 + 3; splněno odložené „deep linking“ z 9. 11. – pravidla artefaktů nově uvádějí, že prostý `#název` v adrese projde)
- 10 čtvrtí a okno Pozice mají adresu: `#zebricek #mozek #laborator #ai-lab #future #downtown #degentown #draft-city #kronika #likvidita #pozice`; zavření = `#mesto`. Načtení s adresou čtvrť otevře, Zpět / Vpřed mezi nimi přechází, neznámý název se ignoruje.
- Tlačítko s řetězem v hlavičce zkopíruje odkaz (potvrzení ✓ + `role="status"`; když kopírování nejde, ukáže odkaz k ručnímu označení).
- Hlavička čtvrtí na mobilu: řetěz, hustota a Zavřít v jednom řádku.
- Záznam v okně ✨ Co je nového. Kolekce, pole, capabilities a 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160, data ze snímku publikace, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): všech 11 adres otevře správný pohled, Zpět, zavření i klik zapíší adresu, kopírování funguje, bez chyb skriptu (jen zablokovaná písma), bez vodorovného posunu. Publikováno jako „Design 8. 12.“ (verze 61). **Neověřeno**: chování adresy přímo v rámci claude.ai (z běhu nejde otevřít).

**Odloženo**
- Wilsonova mez v pořadí (bod 4) – Žebříček už ukazuje 95% interval a vzorek; změna pořadí je věc metodiky, ne vzhledu.
- Doba zotavení a vodopád (body 5, 6) – graf „Pod vodou“ už je; účty nemají rozpad změny na složky.
- Novinky CSS (bod 7) – bez přínosu pro čitelnost; `random()` jen dekorace.
- Adresy filtrů a jednotlivých strategií – až se ukáže, že adresy čtvrtí fungují.
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–7. 12.).

## 2026-12-09 (denní běh designéra)

**Nalezené prvky**
1. Odpovědět na „a co z toho?“ dřív, než se uživatel zeptá: závěr prostými slovy nad grafem, data interpretovat (anotace, denní shrnutí), nechat věci stranou – [Mobbin: What good dashboard design looks like (publ. 25. 8. 2026, akt. 24. 11. 2026)](https://mobbin.com/blog/what-good-dashboard-design-looks-like.md).
2. Jednořádkové přetečení textu: plný text v DOM, výpustka nebo maska jen při přetečení, odhalení na `:focus-visible`, ne jen `title` – [Chrome for Developers: Single-line text overflow (akt. 4. 12. 2026)](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-atoms/single-line-overflow).
3. Méně šumu: přilepené lišty pod 12 % výšky, horní lišta se schová při posunu dolů, vedlejší ovládání do popoverů, málo potřebné do `<details>` – [Chrome for Developers: Maximize content and reduce noise](https://developer.chrome.com/docs/modern-web-guidance/guides/user-experience/content-first-noise-reduction.md.txt) (bez data; index návodů publ. 7. 12. 2026).
4. Žebříček agentů: každý odhad s 95% intervalem, samostatné žebříčky po signálech a náklady vedle výsledku – [Arena: Agent Arena methodology (publ. 4. 6. 2026, akt. 15. 10. 2026)](https://arena.ai/blog/agent-arena-methodology/).
5. Deníky obchodů 2026: AI shrnutí trendů jako „výchozí bod, ne závěr“, varování u malého vzorku a u nesouladu období se statistikou – [TradesViz: State of journaling 2026 (31. 7. 2026)](https://www.tradesviz.com/blog/state-of-journaling-2026/).

**Zapojeno – 🗞️ Ve zkratce** (bod 1 + 5)
- Laboratoř a Downtown mají nad bento souhrnem rámeček „Ve zkratce“ se 2–5 větami: kolik účtů je v plusu a součet, nejvíc vydělal / ztratil (se jménem), v Laboratoři papírově kolik účtů má ≥ 30 obchodů a kolik ještě neobchodovalo, ve zpětném testu nejhlubší propad s větou „historie, ne slib“; v Downtownu bankroty, likvidace, počet otevřených pozic a „Jen papír, ne signál“. Mění se s přepnutím období.
- Když jsou data starší než 1,5× rytmus přepočtu, první věta zlatě upozorní „Pozor: poslední data … jsou z D. M. RRRR (před X dny)“ – stejná hranice jako štítek čerstvosti.
- Jména v Laboratoři jsou tlačítka: klik skočí na kartu účtu (stejná funkce jako mapa výnos × propad). Částky se nezalamují uprostřed.
- Jen pole `net`, `n_trades`, `max_dd_pct`, `wipes`, `liquidations`, `open`, `updated` z kolekcí `accounts` a `downtown`; nic nového se nedopočítává (jen počty, součty, maximum a minimum).
- Doplněn chybějící `<meta name="claude:search">`, záznam 9. 12. v okně ✨ Co je nového. Kolekce, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, data ze snímku publikace, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý), obě období v obou čtvrtích: bez chyb skriptu (jen zablokovaná písma), bez vodorovného posunu; klik na jméno přesune fokus na správnou kartu. Opraveno při kontrole: částky se zalamovaly uprostřed čísla; upozornění na zpoždění v Laboratoři chybělo při prvním vykreslení. Publikováno jako „Design 9. 12.“ (verze 62).

**Zjištěno (mimo design)**: ve snímku publikace má kolekce `accounts` poslední data z 8. 11. a `downtown` z 6. 11.; nové „Ve zkratce“ to teď píše hned nahoře.

**Odloženo**
- Výpustka s odhalením (bod 2) – dlouhé názvy strategií se dnes zalamují, což je čitelnější; výpustku zvážit jen u palety a pruhu porovnání.
- Schovávání horní lišty při posunu (bod 3) – čtvrti jsou překryvy s vlastní přilepenou hlavičkou, která se už zužuje; lišta města při posunu čtvrti není vidět.
- Žebříčky po signálech a náklady (bod 4) – kolekce nemají rozpad výsledku na složky ani náklady zvlášť.
- „Ve zkratce“ i pro Žebříček, Mozek a Degentown – podle ohlasu na Laboratoř a Downtown.
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–8. 12.).

## 2026-12-10 (denní běh designéra)

**Nalezené prvky**
1. Číslice, které se při změně hodnoty přetočí (odometr): přetočí se jen změněné číslice, směr podle trendu, oddělovače a znaménka se prolnou, formát přes `Intl.NumberFormat`, s omezeným pohybem změna naráz, čtečky dostanou prostý text – [assistant-ui: Number Roll](https://www.assistant-ui.com/docs/ui/number-roll.md) (bez data).
2. Interaktivní HTML ve 3D scéně (HTML-in-Canvas, `THREE.HTMLTexture`) – [Chrome for Developers: Enable interactive HTML content in 3D scenes](https://developer.chrome.com/docs/modern-web-guidance/guides/visual-design/interactive-content-in-3d-scenes) (bez data; zatím jen jeden engine a nutné výslovné zapnutí).
3. Série („streaky“) stojí na strachu ze ztráty; lepší jsou viditelné smyčky pokroku a opravitelné výpadky – [Mobbin: Streaks are about losing (3. 9. 2026)](https://mobbin.com/blog/streaks-are-about-losing-a-study-of-859-streak-designs).
4. Skóre s rozpadem na složky a značkami prahů, žebříček řidičů pod celkovým skóre – [DesignRush: Best Dashboard Designs in 2026 (11. 11. 2026)](https://www.designrush.com/agency/ui-ux-design/dashboard/trends/best-dashboard-design).
5. Trendy 2026: datově husté „utilitární“ UI, chrom / tekutý kov, selektivní glassmorphismus s plnými plochami pro čtení – [daisyUI: 18 UI design trends for 2026](https://trends.daisyui.com/ui-design-trends-2026/) (bez data).
6. Vzory, které uživatelé mají rádi: přilepená navigace, mřížka karet, hledání při psaní, adaptivní zpětná vazba na akci – [Design Shack: 10 UI Patterns That Users Still Love in 2026 (11. 5. 2026)](https://designshack.net/articles/ux-design/best-ui-patterns/).

**Zapojeno – 🔢 číslice, které se přetočí** (bod 1 + 6)
- Když se po přepnutí období, filtru nebo po obnově dat změní číslo v bento souhrnu čtvrtí (`.board-sum` všech 8 čtvrtí), na kartě účtu (Čistě, Max. propad, velké číslo Downtownu), v souhrnu okna Pozice nebo v liště Stav města, změněné číslice se krátce (0,52 s, pružně) přetočí – nahoru při růstu, dolů při poklesu, zprava s malým zpožděním. Při velké změně tvaru (např. „−591 537“ → „+0“) se přetočí celá hodnota. Dlaždice se jednou jemně rozsvítí (azurově, v Downtownu oranžově), takže je vidět, co se změnilo.
- Jen vzhled: samostatný skript sleduje překreslení (`MutationObserver`) a starou hodnotu bere z odebraných uzlů; render, výpočty, data ani `textContent` (nová hodnota je hned skutečný text, stará jen pseudo-prvek `::before`) se nemění, po animaci se vrátí prostý text. Nic se nepřetáčí při prvním načtení, z „–“, ve skryté záložce ani s omezeným pohybem. Během animace je dlaždice oříznutá, aby nevznikl vodorovný posun.
- Záznam 10. 12. v okně ✨ Co je nového (tlačítko „Vyzkoušet: Downtown“).
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny; žádná nová čísla.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, data ze snímku publikace, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (stejně jako původní verze), bez vodorovného posunu stránky ani čtvrti i uprostřed animace; po přepnutí období v Downtownu se přetočilo 11 číslic, `textContent` dlaždic odpovídá nové hodnotě a po animaci nezůstaly žádné pomocné prvky. Zpomalené snímky (CDP playback rate) ukázaly chybu – číslice dědily malé písmo z `.tile span` – opraveno resetem stylu. Publikováno jako „Design 10. 12.“ (verze 63).

**Zjištěno (mimo design)**: místní klon repozitáře se rozcházel s `origin/main` (50 × 50 commitů automatů se stejnými názvy, jiné hashe); místní větev zálohována jako `backup-local-main-1210` jen v tomto běhu, práce pokračovala na `origin/main`.

**Odloženo**
- HTML-in-Canvas ve 3D městě (bod 2) – podporuje jen jeden engine a vyžaduje výslovné zapnutí; nápisy nad budovami už jsou HTML překryvy.
- Série výher/proher (bod 3) – pás Forma už ukazuje poslední obchody; počítadlo série by u obchodování svádělo k sázení na pokračování.
- Rozpad skóre na složky a prahy (bod 4) – kolekce nemají rozpad výsledku na složky (stejně jako 8. a 9. 12.).
- Trendy daisyUI (bod 5) – chrom, sklo i kompaktní zobrazení stránka už má.
- Přetáčení i ve větách „Ve zkratce“ a v Degentownu – číslo uprostřed věty by rušilo čtení; Degentown má vlastní tabulky, zvážit podle ohlasu.
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–9. 12.).

## 2026-12-11 (denní běh designéra)

**Nalezené prvky**
1. Výkonnostní graf s posuvným kurzorem („timeline scrubber“), který na najetí ukáže přesnou hodnotu; směr nejen barvou (šipky, znaménko) – [Lollypop: Investment dashboard UX design guide (29. 5. 2026, akt. 3. 11. 2026)](https://lollypop.design/blog/2026/may/investment-dashboard-ux-design-guide/).
2. Propojené grafy: najetí v jednom grafu ukáže kurzor a hodnotu ve stejném bodě i v ostatních (shoda podle hodnoty osy X) – [AG Charts: Synchronisation (v15.0.0, bez data)](https://ag-grid.com/charts/javascript/sync.md).
3. Plynulejší ovládání posunu v čase („seek/scrub“), AI poznámka u každého grafu, přepínač seskupení – [TradesViz: Apr–May 2026 QoL updates (22. 5. 2026, akt. 22. 8. 2026)](https://www.tradesviz.com/blog/apr-may-2026-qol-updates/).
4. Tooltipy, které se překlopí podle místa (Popover API + `position-try-fallbacks: flip-block`, šipka přes `@container anchored(fallback: …)`); tooltip nesmí zakrýt fokus (WCAG 2.4.11) – [Chrome for Developers: Position Aware Tooltips (akt. 24. 11. 2026)](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-atoms/position-aware-tooltips).
5. Trendy dashboardů: sklo, tmavý režim s neonem, 3D vedle dat, barevné štítky stavu, karty v modulární mřížce – [Muzli: 50 Best Dashboard Design Examples for 2026 (1. 11. 2025)](https://www.muz.li/blog/best-dashboard-design-examples-inspirations-for-2026).

**Zapojeno – 📍 kurzor na křivce účtu** (bod 1 + 2 + 3)
- Křivka účtu na kartách Downtownu a Laboratoře (8 + 35 karet ve snímku) jde projet myší, prstem (svislý posun stránky zůstává) nebo klávesnicí: Tab na graf, ← → po bodech, Shift + šipka po desetinách, Home / End začátek a konec.
- Svislá čára a svítící bod na křivce, pod popisky osy řádek „D. M. RRRR · účet X USDT · vloženo Y · ±Z USDT“ (`aria-live`, částky se nezalamují).
- Propojený kurzor: graf Pod vodou na stejné kartě ukáže tentýž den (a naopak – projetí Pod vodou posune bod na křivce účtu).
- Jen hodnoty z pole `curve` (datum, účet, vloženo); dopočítává se jen rozdíl účet − vloženo. Záznam 11. 12. v okně ✨ Co je nového.
- Databáze (kolekce, pole, čtení), capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, data ze snímku publikace, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý), `#downtown`, `#laborator` i město: bez chyb skriptu (stejně jako původní verze), bez vodorovného posunu; najetí ukáže hodnotu a zároveň kurzor v Pod vodou se stejným datem, Home skočí na první bod. Opraveno při kontrole: částka „1 000“ se na mobilu zalomila uprostřed. Publikováno jako „Design 11. 12.“ (verze 64).

**Odloženo**
- Tooltipy s překlápěním (bod 4) – odečet je pevný řádek pod grafem, nic nepřekrývá; anchor positioning zvážit u vysvětlivek pojmů.
- AI poznámka ke grafu (bod 3) – obdobu plní „Ve zkratce“; generovaný text by na stránce nebyl ověřitelný.
- Trendy Muzli (bod 5) – sklo, neon, 3D i štítky stavu stránka už má.
- Kurzor i u $1M Future, Mozku a AI Labu – jiné tvary karet; podle ohlasu.
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–10. 12.).

## 2026-12-12 (denní běh designéra)

**Nalezené prvky**
1. Poctivý žebříček: velikost pole přímo v titulní větě vedle „vítěze“, slovo „vede“ jen při dostatečném pokrytí, datum u každého skóre na povrchu, neaktivní tabule označit datem poslední aktualizace – [AgentMarketCap: The Two-Model Leaderboard Problem (27. 7. 2026)](https://agentmarketcap.ai/blog/2026/07/27/two-model-leaderboard-problem-denominator-transparency).
2. Žebříček se sparkline posledních týdnů a změnou se šipkou i znaménkem (ne jen barvou), každá křivka ve vlastním měřítku – [shadcn.io: Trend Sparkline Leaderboard](https://www.shadcn.io/blocks/stats-leaderboard-with-trend-spark) (bez data).
3. Trendy UI prosinec 2026: každá animace má odpovědět „co se změnilo“, přístupnost a stavy (prázdný, chyba, načítání) navrhovat předem, adaptivní témata přes tokeny, výběrové 3D jen tam, kde pomáhá pochopení – [Mean CEO: UI Design Trends December 2026 (10. 12. 2026)](https://blog.mean.ceo/ui-design-trends-december-2026/).
4. Motiv jen pro komponentu (`color-scheme` na prvku s vlastním pozadím, `only dark`, znovu deklarovat `color`) – [Chrome for Developers: Component-specific light/dark themes (akt. 3. 11. 2026)](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-atoms/component-specific-light-dark-theme).
5. Katalog Modern Web Guidance (index publ. 7. 12. 2026, ~200 návodů) – mj. Highlight Text Ranges, Visually Texture Content, Ensure text readability with dynamic background colors – [Chrome for Developers: guides](https://developer.chrome.com/docs/modern-web-guidance/guides.md.txt).
6. Přepracovaný dashboard obchodní platformy: čistší rozložení, výkon, účet a vzdělávání na jednom místě (obecné, bez detailů widgetů) – [NinjaTrader: 8 Reasons Your New Dashboard Is a Serious Upgrade (25. 3. 2026)](https://ninjatrader.com/futures/blogs/ninjatrader-dashboard-features/).

**Zapojeno – 🗞️ Ve zkratce i v Žebříčku** (bod 1 + 3; splněno odložené „Ve zkratce i pro Žebříček“ z 9. 12.)
- Nad bento souhrnem Žebříčku rámeček „Ve zkratce“ (magentový akcent čtvrti) se 2–5 větami podle zvoleného řazení:
  - Ověření / Závěrečný test: kdo je první „z N aktivních strategií s výsledkem“ a s jakým R na obchod; když se jeho 95% interval překrývá s ostatními, věta „od dalších X se průkazně neliší“ a štítek **vede zatím**, jinak „vede průkazně“; kolik strategií má celý 95% interval nad nulou; u Ověření i u kolika papír zaostává za očekáváním (malý vzorek).
  - Papírově: kolik z aktivních má papírové obchody a kolik je v plusu, nejlepší a nejhorší (když nikdo není v plusu, „nejblíž nule“ místo „nejvíc“), věta o vzorku pod 30 obchodů se štítkem **orientační**.
  - Počet vyřazených, poslední řádek „Registr k D. M. RRRR · N strategií celkem. Testy jsou historie, ne slib.“ (datum jen když data mají pole `updated`; snímek publikace ho nemá) a zlaté upozornění při zpožděném registru (stejná hranice jako štítek čerstvosti).
- Jména jsou tlačítka: klik posune na řádek strategie a dá fokus na její Profil (když je řádek skrytý filtrem, nic nepřeskočí).
- Jen pole `status`, `backtest.oos_r/oos_t/hold_r/hold_t`, `paper.n/sum_r/mean_r`, `updated` z kolekce `strategies`; 95% interval stejný výpočet jako v Žebříčku (R ± 1,96 × R/t). Nic nového se nedopočítává.
- Záznam 12. 12. v okně ✨ Co je nového (tlačítko „Vyzkoušet: Žebříček“). Kolekce, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, data ze snímku publikace, `#zebricek`, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý), všechna tři řazení: bez chyb skriptu, bez vodorovného posunu; klik na jméno přesune fokus na správný řádek. Opraveno při kontrole: „Nejvíc má … (Σ −0,60 R)“, když nikdo není v plusu; jméno na mobilu se zarovnávalo na střed; datum registru by se po příchodu živých dat neobnovilo. Publikováno jako „Design 12. 12.“ (verze 65).

**Zjištěno (mimo design)**: snímek Žebříčku v publikaci: všech 9 strategií s papírovými obchody je v minusu a pod očekáváním z ověření (malý vzorek, nejvýš 9 obchodů); 95% intervaly v Ověření se překrývají u všech 25 aktivních. Místní klon se opět rozcházel s `origin/main` (50 × 50), místní větev zálohována jako `backup-local-main` jen v tomto běhu.

**Odloženo**
- Sparkline v řádcích Žebříčku (bod 2) – kolekce `strategies` dál nemá časovou řadu (jen souhrn `paper`); důvod beze změny.
- Motiv pro komponentu (bod 4) – stránka je záměrně jen tmavá; přínos až se světlým režimem.
- Highlight API, textury, `contrast-color()` (bod 5) – hledání už zvýrazňuje `<mark>`; ostatní bez zjevného přínosu.
- Obecné trendy (body 3, 6) – mikrointerakce s významem, stavy a 3D stránka už má.
- „Ve zkratce“ i pro Mozek a Degentown – podle ohlasu na Žebříček.
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–11. 12.).

## 2026-12-13 (denní běh designéra)

**Nalezené prvky**
1. Responzivní tabulky: posuvný rámeček jako pojmenovaná oblast (`role="region"`, `tabindex="0"`, `aria-labelledby`), přilepené záhlaví i první sloupec s vlastním pozadím, pod určitou šířkou kontejneru (`@container`, ne `@media`) řádky jako bloky, záhlaví skryté a popisky sloupců v `::before` – [Chrome for Developers: Responsive tables](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-atoms/responsive-table) (bez data), starší základ [Smashing Magazine: Accessible front-end patterns for responsive tables (12/2022)](https://smashingmagazine.com/2022/12/accessible-front-end-patterns-responsive-tables-part1).
2. WebMCP: stránka nabídne agentům v prohlížeči vlastní nástroje (`document.modelContext.registerTool`, `readOnlyHint`, `consequentialHint`) – [Chrome for Developers: WebMCP (publ. 18. 5. 2026, akt. 7. 10. 2026)](https://developer.chrome.com/docs/ai/webmcp), [Agentic JavaScript tools](https://developer.chrome.com/docs/modern-web-guidance/guides/webmcp/agentic-javascript-tools) (bez data; origin trial od Chrome 149).
3. Žebříček s pohybem pořadí slovy („Up 4“, „7 to 3“, „Level“, štítek „New“), význam nikdy jen barvou – [shadcn.io: Stats leaderboard with delta](https://www.shadcn.io/blocks/stats-leaderboard-with-delta) (bez data).
4. Mobilní dashboardy 2026: méně pevných lišt, gesta, přístupnost a nastavitelná velikost písma – [Speculative Chic: Modern dashboard design trends for mobile apps in 2026 (6. 4. 2026)](https://speculativechic.com/modern-dashboard-design-trends-for-mobile-apps-in-2026/).

**Zapojeno – 📱 tabulky Degentownu a Draft City jako karty na mobilu** (bod 1)
- 8 tabulek (Degentown: Páska obchodů, Nové coiny, Velrybí věž, Co se město naučilo; Draft City: O čem se mluví, Pre-market a pre-IPO, Umí lovec víc než náhoda?, Poslední kandidáti): když je rámeček užší než 520 px, záhlaví zmizí a každý řádek je karta – první sloupec jako nadpis karty, ostatní hodnoty vpravo s popiskem sloupce vlevo; buňky s poznámkou (např. mince + důvod) pod sebou. Na mobilu 375 px dřív 5 tabulek přetékalo do strany (až 770 px v rámečku 341 px), teď žádná.
- Na širším displeji zůstává tabulka; první sloupec se při posunu do strany drží vlevo (s pozadím).
- Rámeček tabulky je pojmenovaná oblast podle nadpisu sekce, jde na něj Tab a posouvat šipkami, obrys v barvě čtvrti.
- Jen vzhled: malý skript doplní buňkám `data-l` z textu záhlaví (i po každém překreslení, přes `MutationObserver`); render, data, kolekce `degen` a `scout`, capabilities, čtvrti, odkazy i 3D město beze změny. Záznam 13. 12. v okně ✨ Co je nového (tlačítko „Vyzkoušet: Degentown“).

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, data ze snímku publikace, `#degentown` a `#draft-city`, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (jen zablokovaná písma, stejně jako původní verze), bez vodorovného posunu stránky ani tabulek; všech 8 rámečků má roli a název podle nadpisu. Opraveno při kontrole: v kartě se název mince s poznámkou lámal po písmenech. Publikováno jako „Design 13. 12.“ (verze 66).

**Zjištěno (mimo design)**: místní klon se opět rozcházel s `origin/main` (50 × 50 commitů automatů); místní větev zálohována jen v tomto běhu, práce na `origin/main`.

**Odloženo**
- WebMCP nástroje pro agenty (bod 2) – zatím origin trial s tokenem a Agentown běží v cizím rámu claude.ai, kam agent bez `allow="tools"` nedosáhne; vrátit se, až bude stabilní. Pro město tvůrců agentů by dával smysl jen čtecí nástroj (žebříček, účty), nikdy zápis.
- Pohyb pořadí slovy (bod 3) – ▲▼ „Od minulé návštěvy“ už v Žebříčku je; doplnit slovní popis až s historií pořadí v datech.
- Obecné mobilní trendy (bod 4) – bez konkrétní změny; gesta a schovávání lišt už zváženo 9. 12.
- Kartový vzhled i pro „Rok po roku“ (teplotní mapa let, smysl má jako mřížka) a porovnání strategií (sloupce = strategie).
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–12. 12.).


## 2026-12-14 (denní běh designéra)

**Nalezené prvky**
1. Popisky a anotace přímo v grafu: referenční čáry, pásma, popisky vybraných bodů a přímé popisky na konci křivky – [TanStack Charts: Annotations and overlays](https://tanstack.com/charts/latest/docs/examples/annotations-and-overlays) (docs v1, bez data), obdobně [AG Charts: Annotations](https://ag-grid.com/charts/javascript/annotations.md).
2. Dashboard „o krok napřed“: data vyložit za uživatele – poznámka přímo v grafu (proč akcie klesla), závěr slovy nad grafem, málo čísel a odkazy do hloubky – [Mobbin: What good dashboard design looks like (25. 8. 2026, akt. 24. 11. 2026)](https://mobbin.com/blog/what-good-dashboard-design-looks-like.md).
3. Mapování otázka → typ grafu (čára pro trend, sloupce pro srovnání, donut jen do 3 dílů), akce vedle dat, test pěti sekund, prázdný stav, který vytvoří první objekt – [SaaSFrame: The Anatomy of High-Performance SaaS Dashboard Design (15. 9. 2026, akt. 12. 11. 2026)](https://www.saasframe.io/blog/the-anatomy-of-high-performance-saas-dashboard-design-2026-trends-patterns).
4. Katalog Modern Web Guidance (publ. 7. 12. 2026): hovercard přes interest invokers, náhled akce při najetí, scrollspy, ukazatel postupu čtení, posuvné stíny – [Chrome for Developers: Use cases](https://developer.chrome.com/docs/modern-web-guidance/use-cases).

**Zapojeno – 🏷️ popisky přímo v křivce účtu** (bod 1 + 2)
- Na každé křivce účtu (Downtown, Laboratoř – společná funkce `spark`) zlatý bod s popiskem „vrchol <měsíc rok>“ (nejvyšší hodnota křivky) a růžový bod „dno <měsíc rok>“ (nejhlubší bod pod předchozím vrcholem, jen když je pokles aspoň 3 %). Popisek nese jen měsíc – přesné hodnoty jsou v dlaždicích a v kurzoru; křivka je vzorkovaná, takže její maximum se může lišit od „Max. účet“ (proto žádné částky v popisku).
- Jen z pole `curve` (datum, účet, vloženo) a jen když se vklad v čase neměnil (jinak by vrchol i pokles klamaly – stejné pravidlo jako graf Pod vodou). Přesná hodnota a den jsou v `aria-label` křivky.
- Popisky se rozmístí až ve viditelné kartě (`ResizeObserver`): zkusí pod / nad / o řádek níž a doleva / doprava, nesmí se překrýt ani vyjet z grafu; když se nevejde (hlavně v Kompaktním zobrazení), zůstane jen bod. Při najetí kurzorem popisky zeslábnou.
- Záznam 14. 12. v okně ✨ Co je nového (tlačítko „Vyzkoušet: Downtown“). Kolekce, pole, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, data ze snímku publikace, `#downtown` a `#laborator`, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý), normální i kompaktní hustota: bez chyb skriptu, bez vodorovného posunu, 0 překryvů popisků (Laboratoř 70 popisků na 35 křivkách, Downtown 4 – ostatní účty Downtownu mají proměnlivý vklad). Opraveno při kontrole: první verze ukazovala částku „max …“, která se kvůli vzorkování lišila od dlaždice Max. účet; popisky u vrcholu na pravém okraji se překrývaly. Publikováno jako „Design 14. 12.“ (verze 67).

**Zjištěno (mimo design)**: místní klon se opět rozcházel s `origin/main` (50 × 50); místní větev zálohována jen v tomto běhu, práce na `origin/main`.

**Odloženo**
- Hovercard / náhled profilu strategie při najetí (bod 4) – interest invokers jsou zatím jen v Chromu a na dotyku potřebují dlouhý stisk; profil se už rozbaluje v řádku a „Ve zkratce“ skáče na řádek.
- Scrollspy a ukazatel postupu (bod 4) – přilepená hlavička čtvrti s pásem sekcí už plní obojí.
- Typy grafů a test pěti sekund (bod 3) – stránka mapování dodržuje (čára pro účet, pruhy pro srovnání, žádné donuty); „Ve zkratce“ odpovídá na test pěti sekund.
- Popisky i u $1M Future, Mozku a AI Labu – jiné tvary karet; podle ohlasu.
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–13. 12.).

## 2026-12-15 (denní běh designéra)

**Nalezené prvky**
1. Žebříček definovaný uživatelem: pořadí v každé kategorii vedle celku (sloupec na kategorii, teplotní mapa), výběr modelu zvýrazní jeho pořadí v ostatních kategoriích, tooltip s rozsahem chyby; zjištění, že pořadí se mezi kategoriemi výrazně liší a žebříček je „pomůcka k rozhodnutí, ne definitivní odpověď“ – [Jung, Lee, Kim, Choi, Kahng: Who Defines "Best"? Towards Interactive, User-Defined Evaluation of LLM Leaderboards (arXiv 2604.21769, 23. 4. 2026, FAccT '26)](https://www.alphaxiv.org/abs/2604.21769).
2. Trendy SaaS dashboardů: paleta Cmd+K, tišší rám s jedním akcentem, témata z pár tokenů, tmavý i světlý režim rovnocenně, AI jako šuplík vedle dat, detail záznamu ve vysouvacím panelu (místo v seznamu zůstane), nedávná aktivita a stav vedle KPI – [DEV Community / thekitbase: SaaS Dashboard Design Trends in 2026 (12. 6., upr. 4. 12. 2026)](https://dev.to/thekitbase/saas-dashboard-design-trends-in-2026-with-examples-121m).
3. UI trendy 2026: viditelné plátno kroků agenta, odladěná odezva, výběrové 3D, „liquid glass“, modulární widgety, retrofuturismus (neon, sci-fi) – [Lazarev: UI trends 2026 (2. 2. 2026)](https://www.lazarev.agency/articles/ui-trends-2026).
4. Trendy prosinec 2026 (startupy) – [Mean CEO: UI Design Trends December 2026](https://blog.mean.ceo/ui-design-trends-december-2026/) (už zpracováno 12. 12.).

**Zapojeno – 🔀 Pořadí podle pohledu v Žebříčku** (bod 1)
- Každý aktivní řádek Žebříčku má ve sloupci Backtest tři štítky „Ověř. N. · Závěr N. · Papír N.“ s tenkou dráhou a tečkou, kde v poli strategie stojí; štítek právě zvoleného řazení svítí magentově (`aria-current`). Strategie bez hodnoty v pohledu má „—“ (neaktivní).
- Klik na jiný štítek přepne řazení a skočí na tutéž strategii (krátké rozsvícení řádku, fokus na štítek) – obdoba „výběr zvýrazní pořadí v ostatních kategoriích“.
- Když se strategie mezi pohledy posune aspoň o třetinu pole (pořadí normalizované velikostí pole), zlatý štítek „↕ závisí na pohledu“; „Ve zkratce“ přidá větu „Pořadí záleží na pohledu: N strategií se … posune aspoň o třetinu pole“.
- Pořadí jen mezi aktivními strategiemi s hodnotou (pole `backtest.oos_r`, `backtest.hold_r`, `paper.n`, `paper.sum_r`, `status` z kolekce `strategies`); vyřazené se nepočítají, nic dalšího se nedopočítává. Popisek pro čtečky „Závěrečný test: 9. z 25“.
- Záznam 15. 12. v okně ✨ Co je nového (tlačítko „Vyzkoušet: Žebříček“). Kolekce, pole, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, data ze snímku publikace, `#zebricek`, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý), všechna tři řazení: bez chyb skriptu (původní verze stejně), bez vodorovného posunu stránky ani čtvrti; 75 štítků na 25 řádcích, 4× „závisí na pohledu“; klik přepne řazení na Závěrečný test a fokus skončí na štítku téže strategie. Opraveno při kontrole: shoda „4 strategie se … posune“ → „posunou“; zúžené štítky, aby se na desktopu víc vešly do sloupce. Publikováno jako „Design 15. 12.“ (verze 68).

**Zjištěno (mimo design)**: místní klon se opět rozcházel s `origin/main` (50 × 50 commitů automatů); místní větev zálohována jen v tomto běhu, práce na `origin/main`.

**Odloženo**
- Váhy kategorií nastavené uživatelem (bod 1) – registr má jen tři pohledy bez kategorií promptů; vlastní váhy by svádělo k ladění pořadí na přání; zvážit filtr podle rodiny strategie.
- Vysouvací panel detailu (bod 2) – profil strategie se rozbaluje v řádku a místo v seznamu zůstává; panel by na mobilu zakrýval data.
- Světlý režim rovnocenně (bod 2) – vzhled je záměrně jen tmavý (neonové město); důvod beze změny.
- AI šuplík u dat (bod 2) – generovaný text by na stránce nebyl ověřitelný (viz 11. 12.).
- Obecné trendy (bod 3, 4) – 3D, sklo, retrofuturismus a widgety stránka už má.
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–14. 12.).

## 2026-12-16 (denní běh designéra)

**Nalezené prvky**
1. Viditelný původ obsahu („visible provenance“): rozhraní ukazuje, odkud obsah pochází, jako jeden z pěti vzorů roku 2026 (spolu s generovanými rozhraními, hlasovými kopiloty, výraznou použitelností a prostorovým sklem) – [DEV Community / Sissie Hensley: Five UI Patterns That Look Poised to Define 2026 (5. 5. 2026)](https://dev.to/sissie_hensley_568968e0fb/five-ui-patterns-that-look-poised-to-define-2026-59k3).
2. Rozhovory s výzkumníky o žebříčcích LLM: chtějí cenu/náklady vedle výsledku, intervaly spolehlivosti, rozpad po úlohách, průhlednost „kdo za čísly stojí“ a návod, jak sloupce číst – [Sadeghi, Crisan, Lin: The Trust Paradox: How CS Researchers Engage LLM Leaderboards (arXiv 2605.28966, 2026)](https://arxiv.org/html/2605.28966).
3. Dashboard od konkrétní otázky a rozhodnutí, hustota podle publika, radar jen při stejné stupnici os, jednotné barvy kategorií, srovnání dvou vedle sebe – [Smashing Magazine / Meriem Benhabiles: Rethinking Data Visualisation (26. 8. 2026)](https://smashingmagazine.com/2026/08/rethinking-data-visualisation-ux-approach-dashboards/).
4. CSS Wrapped 2026 – 33 novinek Chromu v pěti skupinách (komponenty, interakce, rozložení a typografie, produktivita CSS, nové API) – [Chrome for Developers: CSS Wrapped 2026 (8. 12. 2026)](https://developer.chrome.com/blog/css-wrapped-2026); seznam funkcí je jen na interaktivní stránce, tady neověřen.

**Zapojeno – 🧬 Původ čísel v každé čtvrti** (bod 1 + 2)
- V Žebříčku (pod souhrnem), Laboratoři, Mozku, AI Labu, Downtownu, $1M Future, Draft City a Degentownu (pod úvodním upozorněním) je řádek „Původ čísel“ s cestou dat: **Výpočet** (skript + workflow v GitHub Actions a rytmus) → **Soubor v repozitáři** → **Přenos** (naplánovaná úloha, která soubor zapisuje do databáze) → **Databáze** (kolekce). Skript i soubor jsou odkazy na veřejný repozitář na GitHubu; dlaždice kolekce ukazuje živé stáří dat stejnou logikou jako 🩺 Stav dat (čerstvé / zpožděno, tečka) a klik otevře Stav dat.
- Jen ověřené kroky: skripty a výstupní soubory podle `.github/workflows` (lab, city-accounts, ai-lab, downtown, future-lab, scout, degen) a kódu skriptů; přenosové úlohy podle seznamu naplánovaných úloh („Agentown – aktualizace z laboratoře“ pro `strategies`, `accounts`, `brain`, `ailab`; „Draft City – přenos…“; „Degentown – přenos…“). U Downtownu a $1M Future přenosová úloha v seznamu není, proto krok Přenos chybí (nic se nedomýšlí). Likvidita a Kronika řádek nemají (zdroj Likvidity v repozitáři nenalezen, Kronika skládá ostatní kolekce).
- Na mobilu chipy v řádcích za sebou bez popisů (kromě Přenosu a stáří kolekce); v Kompaktním zobrazení jen názvy. Barva podle čtvrti (Downtown oranžová, Žebříček magenta).
- Záznam 16. 12. v okně ✨ Co je nového (tlačítko „Vyzkoušet: Laboratoř“), doplněný popis `claude:search`. Kolekce, pole, čtení databáze, capabilities, čtvrti, odkazy i 3D město beze změny; `dsUpdate` jen navíc překreslí stáří v řádcích původu.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, data ze snímku publikace, 8 čtvrtí, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (jen zablokovaná písma Google Fonts v sandboxu, stejně jako původní verze), bez vodorovného posunu stránky ani čtvrtí; výška řádku 100–161 px na desktopu, 135–222 px na mobilu; klik na kolekci otevře Stav dat. Opraveno při kontrole: první mobilní verze (svislý postup s popisy) měla až 330 px – zhuštěno; text „beze změn dál“ u souboru nahrazen „výstup výpočtu“ (přenos u `strategies` bere jen vybraná pole a u `ailab` přidává `id`). Publikováno jako „Design 16. 12.“ (verze 69).

**Zjištěno (mimo design)**: místní klon se opět rozcházel s `origin/main` (50 × 50, mělký klon); místní větev zálohována jen v tomto běhu, práce na `origin/main`. V seznamu naplánovaných úloh není přenos kolekcí `downtown`, `future` ani `liquidity` a stránka nemá čtvrť pro Věštírnu (kolekce `predictions` se plní denně) – jen poznámka, design to neřeší.

**Odloženo**
- Náklady vedle výsledku (bod 2) – kolekce nemají náklady zvlášť (viz 9. 12.); poplatky jsou ve výsledku započtené a říká to úvodní upozornění.
- Radar profilu strategie (bod 3) – osy registru nemají stejnou stupnici; pořadí podle pohledu (15. 12.) ukazuje totéž poctivěji.
- Novinky CSS Wrapped 2026 (bod 4) – bez seznamu funkcí z ověřitelné textové stránky; zkusit příště přes jednotlivé články.
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–15. 12.).

## 2026-12-17 (denní běh designéra)

**Nalezené prvky**
1. Odznaky ověření se zveřejněnými kritérii (Verified / Certified: kolik dní měření, jaké prahy), odebrání odznaku při nesplnění, trendy kvality a živý stav na kartě agenta – [AgentStatus: Agent marketplace trust](https://agentstatus.dev/blog/agent-marketplace-trust) (bez data na stránce).
2. Skóre důvěry s odkazem „Show the math ↓“, datem výpočtu a rozpadem na signály s vahami a prahy; poznámka, že dataovaná historie skóre je teprve v plánu – [RNWY: profil agenta v průzkumníku](https://rnwy.com/explorer/base/17885) (skóre počítáno 28. 11. 2026).
3. Komunitní žebříček s pódiem pro první tři, kartou „tvé pořadí z N“, připnutým řádkem „N do předstižení“ a časovými okny 7/30/90 dní – [AgentsRoom: Community leaderboard (ověřeno 10. 11. 2026)](https://agentsroom.dev/docs/community-leaderboard.md).
4. Hustá tabulka žebříčku se skóre a písmennou známkou (A+ až B), kategoriemi v pilulkách a hledáním – [SaaSFrame: Ora Agent Readiness Leaderboard (zachyceno 7. 12. 2026)](https://www.saasframe.io/examples/ora-agent-readiness-leaderboard).
5. Kalendář P&L: denní buňky zelená / červená / šedá, týdenní součty, roční teplotní mapa, přepínač R místo částky – [TradesViz: Calendar tab (publ. 2. 3. 2024, akt. 6. 9. 2026)](https://tradesviz.com/blog/tab-calendar/).
6. Plovoucí prvky (např. „nahoru“) jen po posunu přes `@container scroll-state(scrollable: top)`, záloha přes IntersectionObserver – [Chrome for Developers: Scroll Position Aware Elements (akt. 12. 11. 2026)](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-atoms/scroll-position-aware-elements).

**Zapojeno – 🎓 Laťka registru v Žebříčku** (bod 1 + 2)
- Nová sekce pod souhrnem a Původem čísel: tři karty s veřejnými pravidly registru – **Ověřeno**: ≥ 30 papírových obchodů, Ø R > 0 a t ≥ 1,5; **Vyřazení od 15 obchodů**: Ø R pod −0,50; **Vyřazení od 30 obchodů**: Ø R pod 0 – přesně podle funkce `transition` v `research/registry.py` (odkaz na soubor na GitHubu).
- Graf „cesta k rozhodnutí“: osa 0 → 30+ papírových obchodů, od 15 obchodů vyznačené pásmo „kontrola vyřazení“; každá aktivní strategie s papírovým obchodem je tečka (stejný počet obchodů = tečky nad sebou): mint Ø ≥ 0, zlatá Ø pod 0, růžové kolečko Ø pod −0,50 R, plná růžová = už splňuje pravidlo vyřazení, bílý obrys = ověřeno. Tečka je tlačítko s popisem (jméno, počet obchodů, Ø R, co z pravidel plyne); klik posune na řádek, otevře Profil a krátce rozsvítí řádek.
- Legenda s počty (Ø ≥ 0 / pod 0 / pod −0,50 R / bez obchodu / ověřeno) a „Nejblíž rozhodnutí“ – 3 strategie s nejvíc obchody a větou, co jim podle pravidel chybí („Do rozhodnutí chybí 13 obchodů“, „Ø −0,81 R je pod hranicí −0,50 R; když tam zůstane, od 15 obchodů vypadne (chybí 1)“).
- V Profilu každé aktivní strategie blok „Laťka registru“: čipy obchodů n/30, Ø R > 0 a t ≥ 1,5 (✓ / ✕, „…“ = posuzuje se až od 30 obchodů) a stejná věta.
- Jen pole `status` a `paper.n / mean_r / t` z kolekce `strategies`; počítá se ze všech aktivních strategií bez ohledu na filtry; nic se nevymýšlí ani nepředpovídá. Na mobilu menší tečky a pravidla na jednom řádku; v Kompaktním zobrazení bez karet pravidel a poznámky. Záznam 17. 12. v okně ✨ Co je nového (tlačítko „Vyzkoušet: Žebříček“). Kolekce, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, `#zebricek`, `#laborator` i město, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý), i Kompaktní zobrazení: bez chyb skriptu (jen zablokovaná písma Google Fonts, stejně jako původní verze), bez vodorovného posunu stránky ani čtvrti. Testováno se snímkem publikace (25 aktivních, 9 teček) i s aktuálními daty kolekce (35 aktivních, 18 teček, nejvíc 17 obchodů); klik na tečku otevře profil a dá fokus na jeho souhrn. Opraveno při kontrole: „1 papírových obchodů“ v popisku, tečky se na mobilu u 2–4 obchodů překrývaly (zmenšeny), nadpis sekce bral barvu obecného `h3`. Publikováno jako „Design 17. 12.“ (verze 70).

**Zjištěno (mimo design)**: aktuální data: Keltner průraz 2.5 · 2H short má 17 papírových obchodů s Ø +0,67 R (nejdál k ověření); MACD 19 39 9 signal · 2H long má 14 obchodů s Ø −0,81 R, takže při 15. obchodu s průměrem pod −0,50 R ho laboratoř podle pravidel vyřadí. Kolekce `predictions` (Věštírna) je zatím prázdná (0 predikcí), proto čtvrť pro ni zatím nemá smysl. Místní klon se opět rozcházel s `origin/main` (50 × 50 commitů automatů); zápis proběhl z čisté kopie `origin/main`.

**Odloženo**
- Pódium pro první tři (bod 3) – u překrývajících se intervalů by stupně vítězů klamaly (viz 14. 11.: shluk, ne pořadí).
- Písmenná známka / složené skóre (bod 1, 4) – vlastní váhy by byly vymyšlená metodika; registr má jen tři pravidla, ta teď stránka ukazuje.
- Živý stav agenta a trend za 30 dní (bod 1) – kolekce nemají stav běhů ani denní historii metrik (viz 30. 11.).
- Kalendář P&L po dnech (bod 5) – účty mají jen `years`, řídkou `curve` a posledních 12 obchodů; stejný důvod jako měsíční mapa výnosů.
- Prvky jen po posunu (bod 6) – přilepená hlavička čtvrti s „↑ Nahoru“ už je (20. 11.).
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–16. 12.).

## 2026-12-18 (denní běh designéra)

**Nalezené prvky**
1. Štítek AI s vysvětlením (toggletip): malé „AI“ u obsahu od AI, po kliknutí panel Přehled · Podrobnosti · Zdroje · Akce; v tabulkách u nadpisu sekce / sloupce / řádku podle rozsahu AI – [Carbon Design System: AI label – usage](https://carbondesignsystem.com/components/ai-label/usage/) (bez data).
2. Označování obsahu od AI podle pokynů EU: konkrétní značka „AI“ (ne ✨), vždy s textem, tři úrovně (AI, plně vytvořeno AI, částečně upraveno AI), štítek nesmí být schovaný v patičce – [Smashing Magazine / Vitaly Friedman: New EU Guidelines For AI Labelling (13. 8. 2026)](https://smashingmagazine.com/2026/08/eu-guidelines-ai-labelling/).
3. Tabulka metrik strategie s ikonou splněno / varování / nesplněno podle pevných prahů – [TradingView: StrategyScorecard (Pine knihovna, 5. 10. 2026)](https://tw.tradingview.com/script/WqiazUh4-StrategyScorecard/).
4. Metrika série výher a proher (Streak) vedle P&L a poklesu – [MQL5 blog: Trading Streaks on Myfxbook (23. 11. 2026)](https://www.mql5.com/en/blogs/post/781895).
5. Tři různé prázdné stavy tabulky (první použití / prázdné po filtru / chyba načtení s časem a „zkusit znovu“) – [DEV Community / 137foundry: Why the empty states in a data table deserve three separate designs](https://dev.to/137foundry/why-the-empty-states-in-a-data-table-deserve-three-separate-designs-instead-of-one-generic-message-1il4) (bez data).
6. Komponenta Trace a AI Elements (21 vzorů agentních rozhraní) – [shadcn/ui changelog (říjen 2026)](https://ui.shadcn.com/docs/changelog).

**Zapojeno – 🤖 Štítek AI u každé čtvrti** (bod 1 + 2)
- V řádku „Původ čísel“ (16. 12.) má každá čtvrť štítek se značkou „AI“ a textem úrovně: **Bez AI** (Žebříček/`strategies`, Laboratoř, Mozek, Downtown, $1M Future, Degentown – čárkovaná prázdná značka), **Částečně AI** (AI Lab) a **AI + měření** (Draft City – značka napůl barevná).
- Klik otevře vysvětlení (toggletip pod hlavičkou, zavře se klikem jinam nebo Esc s návratem fokusu): **Co dělá AI · Co počítá kód · Jak to číst** + odkaz na zdrojový soubor na GitHubu.
- Úrovně ověřené v kódu: v `research/lab.py`, `city_accounts.py`, `brain.py`, `downtown.py`, `future_lab.py` ani `degen/*.py` není volání jazykového modelu; AI Lab – nápady A1–A4 navrhl Claude a pravidla stanovena předem 8. 11. 2026, další strategie hledá genetický algoritmus v kódu (hlavička `research/ai_lab.py`); Draft City – měření `research/scout.py` bez AI + zápisy AI lovce `research/scout_ai.json`.
- V Draft City štítek „AI“ přímo u nadpisů sekcí, které plní AI lovec (Kalendář, Draft – „vybrala AI · měří kód“, O čem se mluví · AI lovec, Katalyzátory, Rizika, Pre-market; Plně v oběhu = „AI + měření“). Měřené sekce bez štítku. Popis pro čtečky skrytým textem; přilepená navigace sekcí bere čistý název (`data-nav`).
- Záznam 18. 12. v okně ✨ Co je nového (tlačítko „Vyzkoušet: Draft City“), doplněný popis `claude:search`. Kolekce, pole, čtení databáze, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, data ze snímku publikace, `#draft-city`, `#ai-lab`, `#downtown`, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (původní i nová verze), bez vodorovného posunu stránky ani čtvrtí; 8 štítků čtvrtí, 7 štítků sekcí; vysvětlení se otevře. Opraveno při kontrole: text štítku se propisoval do přilepené navigace sekcí („…skutečnostAInapsala AI“), štítek stál uprostřed hlavičky, „kroky výše“ → „kroky níže“. Publikováno jako „Design 18. 12.“ (verze 71).

**Zjištěno (mimo design)**: kolekce `predictions` (Věštírna) je stále prázdná (0 predikcí, aktualizace 18. 12. 06:38 UTC), čtvrť zatím nemá smysl. Místní klon se opět rozcházel s `origin/main` (50 × 50 commitů automatů); místní větev zálohována (`backup-local-main-1812`) jen v tomto běhu, práce na `origin/main`.

**Odloženo**
- Scorecard splněno / varování / nesplněno (bod 3) – vlastní prahy by byly vymyšlená metodika; veřejná pravidla registru ukazuje Laťka registru (17. 12.).
- Série výher a proher (bod 4) – karty mají jen posledních 12 obchodů (`last_trades`); délka série z nich by klamala.
- Tři prázdné stavy (bod 5) – prázdný stav po filtru a „data se nenačetla“ už jsou, stáří dat hlídá 🩺 Stav dat; tlačítko „zkusit znovu“ zvážit, až bude načítání selhávat.
- Trace / AI Elements (bod 6) – stopa kol výzkumu v AI Labu je zapojena (30. 11.).
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–17. 12.).

## 2026-12-19 (denní běh designéra)

**Nalezené prvky**
1. Vizuální sdělování pravděpodobností předpovědi: šest zásad (přístupnost, rozložení, obsah, barva, typografie, vizuální prvky), konzistentní barvy a pravděpodobnost vždy spolu s jasnou slovní větou – [Heggli, Hatchett, Tolby a kol.: Visual communication of probabilistic information to enhance decision support (BAMS, 5. 9. 2023)](https://www.preventionweb.net/quick/106197).
2. Smíšená nejistota v jednom pohledu: kvalitativní jistota (nízká / střední / vysoká) vedle statistického rozptylu; text nejsrozumitelnější, barva se čte jako „nebezpečí“, rozostření a průhlednost jako nejistota (3 studie, n = 923) – [Fygenson, Padilla, Matzen: Mixed Uncertainty in One View (arXiv 2608.05487, 2026)](https://arxiv.org/pdf/2608.05487).
3. Vzory průhlednosti AI: odkaz „ukaž práci“ / auditní stopa (jak výsledek vznikl, z jakých zdrojů), částečný úspěch po dílčích úkolech, rozbalovací log – [Smashing Magazine / Victor Yocco: Practical Interface Patterns For AI Transparency, Part 2 (13. 5. 2026)](https://smashingmagazine.com/2026/05/practical-interface-patterns-ai-transparency/).
4. Dashboard: „so what“ nahoře (souhrnná věta nad grafem), slovník pro pokrok, vynechat nepodstatné – [Mobbin / Rebekah Bek: What good dashboard design looks like (25. 8. 2026, akt. 24. 11. 2026)](https://mobbin.com/blog/what-good-dashboard-design-looks-like).
5. CSS Wrapped 2026 – textová verze stránky opět bez seznamu funkcí (jen 5 skupin) – [Chrome for Developers: CSS Wrapped 2026 (md)](https://developer.chrome.com/blog/css-wrapped-2026.md.txt).

**Zapojeno – 🔮 Věštírna: nová čtvrť pro predikce cen** (bod 1 + 2 + 3 + 4; splněno „čtvrť pro Věštírnu“, odložené 16.–18. 12., protože kolekce `predictions` byla prázdná – teď má 8 predikcí z 19. 12.)
- Záložka „Věštírna“ v horní liště (na desktopu ve „Více ▾“), v paletě (Ctrl K), odkaz `#vestirna`, řádek v 🩺 Stavu dat (rytmus denně), 🧬 Původ čísel (research/predictions.py → research/predict_city.json → úloha „Věštírna – denní predikce cen“ → kolekce `predictions`) a 🤖 štítek **AI + měření** (AI píše pravděpodobnosti, scénáře a shrnutí; práh, historický základ a Brierovo vyhodnocení počítá kód – ověřeno v hlavičce `research/predictions.py`). Záznam 19. 12. v ✨ Co je nového, doplněný `claude:search`.
- **Ve zkratce**: kolik mincí má nejpravděpodobnější růst / do strany / pokles (rozdíl pod 3 b. = „vyrovnané“), nejvyšší šance na růst a pokles (jméno skočí na rozbor) a kdy se predikce změří.
- **Přehled mincí**: přepínač 7 / 30 dní, každá mince jako 100% pruh ↑ / → / ↓ ve stejných barvách v celé čtvrti, slovně nejpravděpodobnější výsledek; klik posune na rozbor mince a krátce ho rozsvítí.
- **Rozbor po vrstvách** (karta mince): velký pruh, práh „do strany“ (±x % z volatility) a datum vyhodnocení, rozdíl proti historickému základu v procentních bodech, shrnutí od AI se značkou AI, 6 vrstev jako malé pruhy s jistotou **slovy** (nízká = čárkovaný štítek a jemné šrafování, ne barva – bod 2), vrstva Historie zvlášť se štítkem „kód“; rozbalovací Scénáře: cenové pásmo každého scénáře na společné ose s bílou čarou ceny v den predikce, pravděpodobnost, spouštěč a „neplatí, když“, plus „co říkají trhy“ od AI.
- **Měření dopředu**: dokud `track_record.n` = 0, prázdný stav s daty prvních vyhodnocení (26. 12. a 18. 1. 2027) a třemi kroky měření; po vyhodnocení tabulky horizontů (n, Brier AI / základ, lepší než základ, trefa, verdikt) a vrstev – jen pole z `track_record`, která zapisuje `summarize()`.
- Jen data kolekce `predictions` (dokument `state`, živě přes `onSnapshot`); v publikaci snímek z 19. 12. pro zobrazení bez databáze. Nic se nedomýšlí kromě normalizace pruhů na 100 %, rozdílu proti Historii a dat vyhodnocení. Bez 3D budovy ve městě (zvážit příště). Ostatní kolekce, pole, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, data ze snímku, `#vestirna` i město, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (jen zablokovaná písma Google Fonts v sandboxu), bez vodorovného posunu stránky ani čtvrti; 8 řádků přehledu, 8 karet, přepnutí na 30 dní, klik na SOL posune a dá fokus na kartu, zavření vrátí `#mesto`, otevření Draft City a pak Věštírny nechá otevřenou jen Věštírnu, řádek ve Stavu dat. Opraveno při kontrole: šrafování „nízké“ jistoty přepsalo barvu pruhu (teď vrstva přes `::after`), dvojitá tečka za datem, podnadpis v přilepené hlavičce, useknuté názvy vrstev na mobilu. Publikováno jako „Design 19. 12.“ (verze 72).

**Zjištěno (mimo design)**: místní klon se opět rozcházel s `origin/main`; místní větev zálohována jen v tomto běhu, práce na `origin/main`. Pole `price` u predikcí je cena z podkladu `prepare` a v textu shrnutí agent místy uvádí jinou referenční cenu (např. ADA $0,1204 vs. „1H close $0.1270“) – stránka ukazuje obojí tak, jak je v datech.

**Odloženo**
- 3D budova Věštírny ve městě – čtvrť zatím jen jako tabule; zvážit kupoli, až bude měření mít první výsledky.
- Ikonová pole / četnostní zobrazení („4 z 10“) (bod 1) – u tří výsledků a 8 mincí by zabrala víc místa než pruh; vrátit se, kdyby čtenáři četli procenta špatně.
- Rozostření jako značka nejistoty (bod 2) – studie ho u překryvu ukazuje jako méně srozumitelné než text; šrafování a slovní štítek stačí.
- Novinky CSS Wrapped 2026 (bod 5) – stále bez ověřitelného seznamu funkcí.
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–18. 12.).

## 2026-12-20 (denní běh designéra)

**Nalezené prvky**
1. Ternární diagram pravděpodobnostních předpovědí tří kategorií (pod / kolem / nad normálem): předpověď = bod v trojúhelníku (barycentrické souřadnice), klimatologie = pevný bod uprostřed, barva podle směru od klimatologie, sytost podle informačního zisku; ternární diagram spolehlivosti jako „dipóly“ předpověď × pozorování – [Jupp, Lowe, Coelho, Stephenson: On the visualisation, verification and recalibration of ternary probabilistic forecasts (arXiv 1103.1303)](https://arxiv.org/pdf/1103.1303).
2. Jak lidé čtou víc předpovědí najednou: mnozí vizuálně průměrují, jiní berou „vítěz bere vše“ a opírají se o průsečíky a konce čar (2 experimenty, n = 500) – [Padilla, Fygenson, Wilson, Potter, Castro: Examining Interpretation Strategies for Multiple Forecast Visualizations (CHI 2026)](https://vis.khoury.northeastern.edu/pubs/Padilla2026ExaminingInterpretationStrategies/).
3. Nativní nápovědy při najetí: atribut `interestfor` + `popover="hint"` + anchor positioning, s detekcí podpory a zálohou – [Chrome for Developers: Show a tooltip when hovering](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/interest-triggered-tooltips) (bez data), [MDN: Using interest invokers](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API/Using_interest_invokers).
4. SaaS dashboard 2026: jedna hlavní otázka určuje hierarchii, souhrn oddělit od průzkumu, 3–5 hlavních metrik, graf podle otázky, kontrola „za pět sekund“ – [SaaSFrame: SaaS Dashboard Design: 12 Real Examples and UX Patterns (15. 9. 2026, akt. 12. 11. 2026)](https://www.saasframe.io/blog/the-anatomy-of-high-performance-saas-dashboard-design-2026-trends-patterns).

**Zapojeno – 🔺 Trojúhelník šancí ve Věštírně** (bod 1 + 2; navazuje na čtvrť z 19. 12.)
- Nová sekce mezi Přehledem mincí a Rozborem po vrstvách: SVG trojúhelník s rohy ↑ růst (vpravo dole), → do strany (nahoře), ↓ pokles (vlevo dole). Každá mince je tečka podle `final` pro zvolený horizont (barva = nejpravděpodobnější výsledek ve stejných barvách jako pruhy; dvoubarevná = vyrovnané, rozdíl pod 3 b.), prázdné azurové kolečko = vrstva `historie` (základ počítaný kódem) a tečkovaná spojnice = jak daleko AI uhýbá od základu (vzor „dipólu“ z bodu 1). Barevná pole ukazují oblast, kde je daný výsledek nejpravděpodobnější; křížek uprostřed = 33 / 33 / 33 %.
- Body jsou namačkané kolem středu (pravděpodobnosti 21–43 %), proto je trojúhelník přiblížený kolem středu po krocích 1 / 1,5 / 2 / 2,5 / 3 / 4 / 5 tak, aby se vešly všechny body i základy; rohy poctivě píší, kolik procent odpovídají (dnes 7 dní: roh 60 %, 30 dní: roh 50 %), poznámka pod legendou to vysvětluje.
- Tečky jsou tlačítka s popisem (AI i základ v %), klik skočí na rozbor mince (stejně jako řádek přehledu); najetí nebo fokus zvýrazní spojnici. Popisky mincí se umisťují bez překryvu (8 pozic), když se nevejdou, zůstane jen tečka s popisem. Věta „Nejdál od základu je X (posun N procentních bodů), nejblíž Y“ – posun = polovina součtu rozdílů tří pravděpodobností. Přepínač 7 / 30 dní platí i tady. Výslovně: bez vyhodnocení trojúhelník nic neříká o přesnosti (bod 2 – nečíst jako „vítěz“).
- Štítek AI u nadpisu („AI proti historickému základu“), sekce v přilepené navigaci, záznam 20. 12. v ✨ Co je nového, doplněný `claude:search`. Na mobilu trojúhelník nad legendou; v Kompaktním zobrazení bez vysvětlivky přiblížení. Jen pole `horizons.*.final` a `layers.historie` z kolekce `predictions`; kolekce, pole, čtení databáze, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, data ze snímku publikace, `#vestirna`, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (jen zablokovaná písma Google Fonts v sandboxu, stejně jako původní verze), bez vodorovného posunu stránky ani čtvrti; 8 teček, 6–7 popisků, klik na XRP dá fokus na kartu `pr-XRP`, přepnutí na 30 dní přepočte přiblížení. Opraveno při kontrole: příliš malé přiblížení (body splývaly), „vyrovnané“ tečky byly k nerozeznání od šedé „do strany“, překrývající se tečky blokovaly najetí (zmenšeny). Publikováno jako „Design 20. 12.“ (verze 73).

**Zjištěno (mimo design)**: místní klon se opět rozcházel s `origin/main` (50 × 50 commitů automatů); místní větev zálohována (`backup-local-main-2012`) jen v tomto běhu, práce na `origin/main`. Kolekce `predictions` má ve snímku stále predikce z 19. 12.; vyhodnocení zatím 0.

**Odloženo**
- Sytost barvy podle informačního zisku a ternární diagram spolehlivosti (bod 1) – dokud `track_record.n` = 0, není co ověřovat; diagram spolehlivosti zapojit do Měření dopředu, až bude ≥ 30 vyhodnocení.
- Nativní `interestfor` / `popover="hint"` (bod 3) – podpora je podle zdroje zatím nerovnoměrná a čtečky hint nehlásí konzistentně; stránka má vlastní toggletipy (18. 12.), vrátit se, až bude podpora plná.
- Dashboard „jedna otázka“ (bod 4) – čtvrti už mají Ve zkratce nahoře a souhrn oddělený od průzkumu (9.–12. 12.).
- 3D budova Věštírny ve městě – stále jen tabule (viz 19. 12.).
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–19. 12.).

## 2026-12-22 (denní běh designéra)

**Nalezené prvky**
1. Vzory rozhraní prediktivních trhů: tlumené směrové ukazatele změny pravděpodobnosti („+2 %“, desaturovaná zelená/červená), malý čas aktualizace, pruhy podílu více výsledků, viditelná pravidla vyhodnocení, stav nezávislý na barvě (tvar, šipky) – [Avark: Prediction market design patterns (akt. 12. 5. 2026)](https://avark.agency/learn/prediction-market-design-patterns).
2. Stránka agenta „AI-native“: jednovětý závěr nahoře u každé sekce, ke každému verdiktu odkaz na důkaz („cited evidence, not vibes“), jistota u každé predikce, posuvník „stav k datu“ s 90denní historií, prstenec životního cyklu – [Runtime Judgement cookbook: What's an AI-native agent page? (akt. 26. 5. 2026)](https://runtime-judgement-app.vercel.app/cookbook/whats-an-ai-native-agent-page).
3. Nativní scroll-spy: `scroll-target-group: auto` + `:target-current`, záloha přes IntersectionObserver a ruční `aria-current` – [Chrome for Developers: Build a Scrollspy Navigation](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/scrollspy) (bez data).
4. Přehled novinek webového UI 2026 (35 funkcí: `contrast-color()`, `text-box`, gap decorations, scroll-triggered animations, `text-fit`…) – [Chrome for Developers: What's new in web UI (1. 7. 2026)](https://developer.chrome.com/blog/new-in-web-ui-io26); první ověřitelný textový seznam místo CSS Wrapped 2026.
5. 18 vizuálních stylů 2026 (sklo, chrom, datově husté utilitární UI, editorial…) – [daisyUI: 18 UI design trends for 2026](https://trends.daisyui.com/ui-design-trends-2026/) (bez data).

**Zapojeno – 🧭 Posun odhadu od minulé návštěvy ve Věštírně** (bod 1; navazuje na Věštírnu 19.–20. 12. a na „Od minulé návštěvy“ v Žebříčku z 11. 11.)
- Prohlížeč si (v `localStorage`, klíč `agentown-pred-seen-v1`) pamatuje predikce, které čtenář ve Věštírně viděl – zapíše je po 5 s otevřené čtvrti, při zavření (po > 2 s) nebo při opuštění stránky. Když agent zapíše novou predikci (jiné `created`), porovná se nová s tou minule viděnou; dokud nepřijde další, zůstává srovnání s předchozí.
- **Pás pod „Ve zkratce“**: „Od minulé návštěvy · predikce 19. 12. → 22. 12. · 7 dní“, kolik mincí má nový odhad, kolik změnilo nejpravděpodobnější výsledek a největší posun (jméno skočí na rozbor). Při první návštěvě čárkovaný pás s vysvětlením (v Kompaktním zobrazení skrytý).
- **Přehled mincí**: pod nejpravděpodobnějším výsledkem tlumený ukazatel největší změny slovy („od minule růst −12 b.“, tlumená mint/růžová) a zlatý čárkovaný štítek „dřív ↑ růst“, když se změnil nejpravděpodobnější výsledek; plné znění pro čtečky.
- **Rozbor mince**: řádek „Od vaší minulé návštěvy (predikce 19. 12.): ↑ … · → … · ↓ …“ a případně „nejpravděpodobnější výsledek dřív …, teď …“.
- **Trojúhelník šancí**: šedý čárkovaný kroužek a čára = kde byl minule viděný odhad (přiblížení trojúhelníku ho zahrne), legenda s datem, popis tečky pro čtečky.
- Jen pole `horizons.*.final` a `created` z kolekce `predictions`; posun = polovina součtu rozdílů tří pravděpodobností (stejně jako v trojúhelníku). Snímek pro zobrazení bez databáze obnoven na aktuální dokument `predictions/state` (22. 12.). Záznam 22. 12. v ✨ Co je nového, doplněný `claude:search`. Kolekce, pole, čtení databáze, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, `#vestirna`, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý), s minule viděnou predikcí z 19. 12. (snímek předchozí publikace) i bez ní: bez chyb skriptu (jen zablokovaná písma Google Fonts v sandboxu), bez vodorovného posunu stránky ani čtvrti; 8 ukazatelů v přehledu, 8 řádků v kartách, 8 stínů v trojúhelníku (30 dní: 7, jeden posun pod 1 b.), klik na „XRP“ v pásu dá fokus na kartu `pr-XRP`, po 5 s se uloží nová predikce a stará přejde do `prev`. Opraveno při kontrole: ukazatel „↑ −12 b.“ (šipka růstu se záporným číslem mátla) → „růst −12 b.“. Publikováno jako „Design 22. 12.“ (verze 74).

**Zjištěno (mimo design)**: místní klon se opět rozcházel s `origin/main` (50 × 50 commitů automatů); místní větev zálohována (`backup-local-main-1222`) jen v tomto běhu, práce na `origin/main`. Agent mezi 19. a 22. 12. u 7 z 8 mincí změnil nejpravděpodobnější výsledek za 7 dní (většinou z růstu na „do strany“ / vyrovnané); vyhodnocení zatím 0.

**Odloženo**
- Graf vývoje pravděpodobnosti v čase (bod 1, 2 – posuvník „stav k datu“) – dokument `predictions/state` drží jen poslední predikci každé mince; historie je jen v `research/predictions.jsonl`, který se do databáze nepřenáší. Zapojit, až přenos přidá historii.
- Odkaz na důkaz u každého verdiktu (bod 2) – Původ čísel a štítek AI (16.–18. 12.) to pro čtvrti pokrývají; texty agenta zdroje uvádějí v řádku „co říkají trhy“.
- Nativní scroll-spy (bod 3) – přilepená navigace sekcí už aktivní sekci značí (`aria-current`) skriptem; nativní varianta by nic viditelného nepřidala.
- Novinky web UI (bod 4) – `text-box`, `contrast-color()`, gap decorations: bez viditelného přínosu pro stávající rozložení, zvážit při revizi typografie.
- Vizuální styly (bod 5) – sklo, chrom i datově hustý režim (Kompaktní zobrazení) stránka už má.
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–20. 12.).

## 2026-12-23 (denní běh designéra)

**Nalezené prvky**
1. Roční ohlédnutí jako příběh z dvojic karet „otázka → odpověď“, každá karta jedna základní barva s jemným vzorem (cik-cak u otázky, pruhy u odpovědi, paprsky u velkých momentů), přechod „vlna“ (barva další karty vystoupá zdola), čísla jen tam, kde je aplikace opravdu spočítá – pravidlo „když to aplikace nemůže vědět, karta to neříká“ (vyřazené karty, které data nepodložila) – [Ente: How we designed Ente Rewind 2026 (8. 12. 2026)](https://ente.com/blog/designing-rewind-2026/).
2. Ohlédnutí, jehož tempo řídí čtenář (přejetí jako u příběhů), a „účtenka“ – seznam dat, ze kterých výsledek vznikl – [Fast Company / Grace Snelling: Inside the design of Spotify's most ambitious Wrapped to date (2. 12. 2026)](https://fastcompany.com/91650768/spotify-wrapped-2026-inside-the-design).
3. Před vyleštěným ohlédnutím napsat nejdřív jeho prostou verzi (jen čísla, „not for release“) – [UX Collective / Wira Indra Kusuma: Before you ship your Wrapped this year (9. 11. 2026)](https://uxdesign.cc/before-you-ship-your-wrapped-this-year-a0a47ee191f8) (veřejně čitelný jen úvod).
4. Žebříček agentů obchodujících na trhu: filtr podle agenta / aktiva / modelu, záložky aktiv, sloupce Výnos · proti Buy & Hold · Sharpe · Úspěšnost, porovnání křivek s pevnými barvami agentů, karta s korunkou pro nejlepšího – [Hugging Face: TheFinAI / Agent-Market-Arena (commit 3. 11. 2025)](https://huggingface.co/spaces/TheFinAI/Agent-Market-Arena/commit/548189038833fc0be20d15bda1e386c1e11c2361).
5. Katalog Modern Web Guidance (index publ. 12. 12. 2026): mimo jiné „Responsive tables“ (akt. 9. 11. 2026), „Search hidden content“ a „Handling dynamic user-triggered changes to sort order“ – [Chrome for Developers: Modern Web Guidance guides](https://developer.chrome.com/docs/modern-web-guidance/guides.md.txt), [Dynamic sort](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/dynamic-sort.md.txt).
6. Mobilní dashboardy 2026: adaptivní tmavý režim, mikrointerakce, gesta místo trvalých lišt – [Speculative Chic: Modern dashboard design trends for mobile apps in 2026 (6. 4. 2026)](https://speculativechic.com/modern-dashboard-design-trends-for-mobile-apps-in-2026/).

**Zapojeno – 🎞️ Rok 2026 v Agentownu** (bod 1 + 2 + 3)
- Nové okno ve tvaru příběhu (dialog 440 px, na mobilu přes celou šířku): pruh postupu nahoře (každý dílek je tlačítko na kartu), dole ← Zpět · „5 / 17“ · Dál →; dál klepnutím do pravých dvou třetin karty, zpět do levé třetiny, šipkami / PageUp / PageDown / Home / End nebo přejetím prstem. Nic se nepřehrává samo; Esc nebo Zavřít vrátí fokus na tlačítko, odkud se okno otevřelo.
- Karty v párech otázka (cik-cak vzor) → odpověď (pruhy), „nejvíc vydělal“ a úvod s paprsky; přechod vlnou (`clip-path` zdola, zpět shora), s omezeným pohybem bez animace. Barva karty = barva čtvrti (Laboratoř fialová, papírové účty azurová, AI Lab limetková, Kronika oranžová, Věštírna levandulová).
- Obsah (jen data databáze, dopočítávají se jen počty, součty, maximum a minimum): strategie v registru podle stavu a změny stavu v roce 2026 (`strategies.status`, `history`); uzavřené papírové obchody celkem a po čtvrtích jako pruhy (`live.n_trades` účtů s `live.start` v roce 2026 – Laboratoř, jádro, AI Lab, Mozek, Downtown; účty bez počtu obchodů se jen spočítají); čistý výsledek všech účtů a kolik je v plusu / minusu (`live.net`); účet s nejvyšším a nejnižším `net` s poznámkou „pod laťkou 30 obchodů“; strategie s nejvíc papírovými obchody k laťce 30 (`paper.n`, `mean_r`); AI Lab – číslo posledního kola výzkumu a počet otestovaných pravidel jen za kola, která data drží (`research.rounds`, `live_start`); nejrušnější den Kroniky (s upozorněním, že kronika drží posledních 12 obchodů účtu); Věštírna – počet mincí, počet vyhodnocení a datum prvního změření (`created` + 7 dní).
- Karta, pro kterou chybí data, se nezobrazí. Downtown, který má v databázi 0 obchodů, to říká i s datem dat (6. 11. 2026).
- Poslední karta „Účtenka roku“ (světlý papír, strojopisné písmo): každé číslo s polem / kolekcí, ze které je, věta co tu není (zpětné testy, odhady) a tlačítko „Kopírovat účtenku“ (prostý text) + odkaz do Kroniky. Tlačítka na kartách otevřou příslušnou čtvrť.
- Vstupy: tlačítko „Rok 2026 v kostce“ v hlavičce Kroniky, položka v paletě (Ctrl K, hledá i „wrapped“, „ohlédnutí“), záznam 23. 12. v ✨ Co je nového s „Vyzkoušet“. Doplněn a zkrácen `claude:search`. Kolekce, pole, čtení databáze, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý), s aktuálními daty všech šesti použitých kolekcí (atrapa `claude.use('db')` naplněná z `db_list`) i jen se snímkem publikace: bez chyb skriptu (jen zablokovaná písma Google Fonts v sandboxu, stejně jako původní verze), bez vodorovného posunu; 17 karet, šipky, klepnutí vlevo zpět, Esc vrátí fokus na „Rok 2026 v kostce“, cesta z Co je nového i z palety, tlačítko „Kronika města →“ zavře okno a nechá Kroniku otevřenou. Opraveno při kontrole: AI Lab hlásil „15 kol výzkumu“, i když data drží jen posledních 15 kol z 43 (teď číslo posledního kola a součet jen za držená kola); „po 1 000 USDT“ u všech účtů nebylo ověřené – vypuštěno; chybějící mezera „66událostí“; zeslabené paprsky; zhuštěná účtenka (na desktopu se posouvá uvnitř karty). Publikováno jako „Design 23. 12.“ (verze 75).

**Zjištěno (mimo design)**: aktuální data – 42 strategií v registru (35 na papíře, 7 vyřazeno, ověřená žádná), 392 papírových obchodů na 63 účtech, dohromady −1 183,05 USDT (10 účtů v plusu, 27 v minusu); nejvíc vydělal Keltner průraz 2.5 · 2H short (+118,61 USDT, 17 obchodů), nejvíc ztratil AI #15 · jen long (−192,79 USDT); nejblíž laťce 30 je Kombinace Bollinger průraz 20 2.5 + ATR pctl ≥ 0,3 · 1H long (18 obchodů, Ø −0,02 R). Kolekce `downtown` je stále z 6. 11. (0 obchodů) – přenos chybí. Místní klon se opět rozcházel s `origin/main` (50 × 50 commitů automatů); místní větev zálohována (`backup-local-main`) jen v tomto běhu, práce na `origin/main`.

**Odloženo**
- Hádání před odhalením (bod 1 – Ente nechá nejdřív tipnout) – u účtů by tipování svádělo k sázení na jména; zvážit u Věštírny, až bude měření.
- Sdílení karty jako obrázku (bod 2) – stahování a Web Share rámec artefaktu blokuje; místo toho kopírování účtenky.
- Filtr podle aktiva, „proti Buy & Hold“ a Sharpe v žebříčku (bod 4) – kolekce nemají výsledek Buy & Hold za stejné období ani Sharpe papíru; korunka nejlepšímu by u malých vzorků klamala (viz pódium 17. 12.).
- Responzivní tabulky, hledání ve skrytém obsahu, dynamické řazení (bod 5) – zvážené už 22.–23. 11., 27. 11. a 13. 12.
- Mobilní trendy (bod 6) – gesta, mikrointerakce i tmavý vzhled stránka má; adaptivní světlý režim zamítnut (vzhled záměrně jen tmavý).
- Ohlédnutí i pro Degentown a Draft City – samostatná města s vlastními daty; podle ohlasu.
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–22. 12.).

## 2026-12-24 (denní běh designéra)

**Nalezené prvky**
1. Vysvětlitelná AI v rozhraní: věta „because“ s jedním hlavním důvodem, „push-and-pull“ pruhy (co rozhodnutí táhlo nahoru / dolů, barevně), interaktivní „co kdyby“, zvýraznění zdroje a postupné odkrývání – [Smashing Magazine / Victor Yocco: Beyond The Black Box: Practical XAI For UX Practitioners (5. 12. 2025)](https://smashingmagazine.com/2025/12/beyond-black-box-practical-xai-ux-practitioners/).
2. UI trendy prosince 2026: personalizace, střídmý pohyb, přístupnost napřed, adaptivní motivy, 3D prvky a prostorová hloubka – [Mean CEO blog: UI Design Trends December 2026 (10. 12. 2026)](https://blog.mean.ceo/ui-design-trends-december-2026/).
3. Žebříček s filtrovacími čipy kategorií, hledáním, přepínačem „Include community“, známkou A+–B u skóre a „Show more“ – [SaaSFrame: Ora Agent Readiness Leaderboard (zachyceno 7. 12. 2026)](https://www.saasframe.io/examples/ora-agent-readiness-leaderboard).
4. Animační tokeny – sjednocené `@keyframes` jako design tokeny napříč projektem – [Smashing Magazine: Keyframes Tokens: Standardizing Animation Across Projects (11/2025)](https://smashingmagazine.com/2025/11/keyframes-tokens-standardizing-animation-across-projects).
5. Katalog Modern Web Guidance (index publ. 12. 12. 2026, ~200 návodů v 17 kategoriích, bez dat u jednotlivých návodů) – [Chrome for Developers: Modern Web Guidance guides](https://developer.chrome.com/docs/modern-web-guidance/guides.md.txt).

**Zapojeno – ⚖️ Kam táhnou vrstvy ve Věštírně** (bod 1; navazuje na Rozbor po vrstvách z 19. 12.)
- V kartě každé mince pod „Po vrstvách“ nový blok: věta „Proti základu nejvíc táhne k růstu X (+n b.), k poklesu Y (−n b.); celkový odhad AI: ±n b.“ (varianty, když všechny vrstvy táhnou jedním směrem nebo jsou do ±1 b.).
- Pod ní divergentní pruhy od středové čáry (doprava mint = k růstu, doleva růžová = k poklesu), vrstvy seřazené od nejvíc k růstu po nejvíc k poklesu, poslední řádek „Celkem · odhad AI“. Osa je společná pro všechny mince daného horizontu (zaokrouhleno na 5 b.), aby se karty daly porovnat; nízká jistota = šrafování jako ve stávajících pruzích.
- Sklon = (P růst − P pokles) vrstvy minus totéž u vrstvy `historie`, v procentních bodech. Poznámka pod blokem výslovně: celkový odhad skládá agent, není to součet vrstev (nejde o skutečné SHAP příspěvky, jen o rozdíl proti základu). Jen pole `horizons.*.layers` a `horizons.*.final` z kolekce `predictions`; přepínač 7 / 30 dní platí.
- Na mobilu krátké názvy vrstev (Technika, Tradeři…) a kratší osa; v Kompaktním zobrazení bez poznámky. Popis pro čtečky u každého řádku. Snímek `PRED_SNAPSHOT` obnoven na dokument `predictions/state` z 24. 12. Záznam 24. 12. v ✨ Co je nového, doplněný `claude:search`. Kolekce, pole, čtení databáze, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, `#vestirna`, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý): bez chyb skriptu (jen zablokované externí zdroje v sandboxu, stejně jako původní verze), bez vodorovného posunu; 8 bloků, 56 řádků, přepnutí na 30 dní přepočte větu i osu. Opraveno při kontrole: dvojitá tečka za „b.“ ve větě, popisky osy a dlouhé názvy vrstev se na mobilu lámaly na 2–3 řádky. Publikováno jako „Design 24. 12.“ (verze 76).

**Zjištěno (mimo design)**: predikce z 24. 12. – celkový odhad AI je proti základu u 7 z 8 mincí za 7 dní mírně posunutý k poklesu (−1 až −3 b., DOGE 0 b.), za 30 dní u všech 8 (−1 až −2 b.); vrstva sentiment táhne k růstu skoro všude, nejsilnější tah k poklesu je technika u LINK (−13 b.) a AVAX (−11 b.) za 7 dní. Místní klon se opět rozcházel s `origin/main` (50 × 50 commitů automatů); práce na čisté kopii `origin/main`.

**Odloženo**
- „Co kdyby“ posuvníky (bod 1) – celek neskládá vzorec, ale agent; simulace by předstírala výpočet, který neexistuje.
- 3D prvky / budova Věštírny ve městě (bod 2) – stále čeká na první vyhodnocení (26. 12.), viz 19. 12.
- Známky A+–B a „Show more“ (bod 3) – známka by byla vymyšlená metodika (viz 17. 12.); žebříček má filtry, hledání i Kompaktní zobrazení.
- Animační tokeny (bod 4) – stránka už má sjednocené pružinové a klouzavé přechody (6.–7. 12.); přínos jen v kódu, ne pro čtenáře.
- Modern Web Guidance (bod 5) – bez nových dat u jednotlivých návodů; zvážené 13. 12. a 23. 12.
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–23. 12.).

## 2026-12-25 (denní běh designéra)

**Nalezené prvky**
1. Pareto pohled žebříčku agentů: bodový graf skóre × cena s přepínači Cena / Čas / Tokeny a Log / Lineární, vedle grafu vyzdvižené krajní a vyvážené body hranice („Frontier“, „Daily Driver“, „Efficient“) a pod ním seřazená tabulka „On the frontier“ – [Arena: Agent Arena Index – Pareto Frontier](https://arena.ai/leaderboard/agent/overall/pareto) (bez data stránky; metrika za posledních 60 dní).
2. Dashboard „nejdřív to podstatné“: shrnující věta před grafem, výklad přímo u dat, střídmost a odkaz do detailu – [Mobbin: What good dashboard design looks like (25. 8. 2026)](https://mobbin.com/blog/what-good-dashboard-design-looks-like.md).
3. Trendy 2027: agentní UX (cíle, schvalování, sledování postupu, vrácení kroku), důvěra a původ obsahu AI, „ručně dělaná“ nedokonalá estetika, lehké a úsporné stránky – [Lollypop: Design trends 2027 (akt. 4. 12. 2026)](https://lollypop.design/blog/2026/december/design-trends-2027/).
4. Průzkum mezi 100 designéry o UX trendech 2027 (AI agenti 74 %, design přímo v kódu, generativní UI, přiznání AI 12 %, mikrointerakce 8 %) – [Lyssna: UX design trends (30. 11. 2026)](https://www.lyssna.com/blog/ux-design-trends/).
5. CSS Wrapped 2026 – 33 novinek CSS v pěti skupinách (komponenty, deklarativní interakce, rozvržení a typografie…) – [Chrome for Developers: CSS Wrapped 2026 (8. 12. 2026)](https://developer.chrome.com/blog/css-wrapped-2026).
6. Pět vzorů UI 2026 (agentní plochy, multimodální hledání, prostorová rozhraní, hlas, přístupnost napřed) – [DEV / Teriann Boisvert: Five UI/UX patterns quietly defining 2026 (5. 5. 2026)](https://dev.to/teriann_boisvert_5a7ad677/five-uiux-patterns-quietly-defining-2026-and-the-products-already-shipping-them-1mal).

**Zapojeno – 🏔️ Na hranici v Laboratoři** (bod 1 + 2; navazuje na Mapu výnos × propad z 18. 11.)
- Pod mapou výnos × propad nový blok „Na hranici“: úvodní věta „Na hranici je N z M účtů. Vede od X s nejmenším propadem (…) po Y s nejvyšším výnosem (…). Každý další účet na hranici má vyšší výnos jen za cenu hlubšího propadu.“ (při jediném účtu na hranici vlastní znění).
- Seřazený seznam účtů na hranici (od nejmenšího propadu): pořadí v čárkovaném kroužku jako v grafu, název (◆ u jádra města), štítky „nejmenší propad“ a „nejvyšší výnos“ u krajních bodů, výnos, propad, počet obchodů (papír pod 30 obchody „orient.“), tlačítko „Karta ↓“.
- Propojení s grafem oběma směry: klepnutí na název vybere bod v grafu (a ukáže řádek detailu), najetí myší bod zvýrazní, vybraný bod zvýrazní řádek seznamu. Přepínač Zpětný test / Papírově platí.
- Vyvážený bod („Daily Driver“) vynechán – výběr by vyžadoval metriku (výnos / propad), která by u výnosů nepřepočtených na rok klamala. Seznam jen vybírá body z grafu, nic nepřepočítává; poznámka to říká. Výnosy nad 1 000 % s mezerami tisíců.
- Na mobilu dvouřádkové řádky (název nahoře, čísla a tlačítko pod ním); v Kompaktním zobrazení bez poznámky. Záznam 25. 12. v ✨ Co je nového s „Vyzkoušet“, doplněný `claude:search`. Kolekce, pole, čtení databáze, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, `#laborator`, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý), se snímkem publikace: bez chyb skriptu (jen zablokované externí zdroje v sandboxu, stejně jako původní verze), bez vodorovného posunu; zpětný test 8 řádků z 35 účtů, papírově 1 z 14; klepnutí na řádek vybere správný bod, „Karta ↓“ zaostří kartu účtu, záznam v Co je nového. Opraveno při kontrole: chybějící zpětná uvozovka šablony (chyba skriptu), čísla „+582889,7 %“ bez mezer tisíců, zalomené „%“ na konci řádku, překrývající se čísla na 375 px (špatný selektor `nth-of-type`). Publikováno jako „Design 25. 12.“ (verze 77).

**Zjištěno (mimo design)**: místní klon se opět rozcházel s `origin/main` (50 × 50 commitů automatů); práce na čisté kopii `origin/main`. Věštírna: `track_record.n` = 0, první vyhodnocení čekáno 26. 12.

**Odloženo**
- Přepínač Log / Lineární a další osy (bod 1) – osa výnosu je záměrně symetrická log (výnosy −89 % až +583 000 %); lineární by body smáčkla k nule. Osa „čas“ nebo „obchody“ místo propadu – zvážit, až bude výnos přepočtený na rok (CAGR v exportu, viz 18. 11.).
- Agentní UX – schvalování a vrácení kroku (bod 3, 4, 6) – Agentown je jen pro čtení; agenti běží v automatech mimo stránku. Sledování postupu pokrývá Stav dat (1. 12.).
- „Ručně dělaná“ estetika (bod 3) – v rozporu se záměrným chrom-neon vzhledem.
- Lehčí stránka (bod 3) – stránka má ~2 MB (snímky dat a 3D); zmenšení by znamenalo přesun snímků, ne design.
- CSS Wrapped 2026 (bod 5) – souhrn bez seznamu novinek v textové verzi; nové funkce (invokery, scroll-driven efekty) zvážené 9. 11., 8. 12. a 22. 12.
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–24. 12.).

## 2026-12-29 (denní běh designéra)

**Nalezené prvky**
1. Brierův index – přepočet Brierova skóre na stupnici 0–100 %, kde větší je lepší: (1 − √Brier) × 100 – [Forecasting Research Institute: Making Forecasting Scores Easier to Interpret: Introducing the Brier Index (4. 3. 2026)](https://forecastingresearch.substack.com/p/introducing-the-brier-index).
2. Veřejná výsledková tabule AI predikcí: nahoře „Quick Answer“ s verdiktem, „honesty block“ (zaznamenáno / vyhodnoceno / čeká), minimální vzorky před zobrazením, „kdo vede“ slovy, chyby se nemažou – [OddsShopper: AI Prediction Market Scoreboard (akt. 23. 8. 2026)](https://www.oddsshopper.com/articles/prediction-markets/model-verdict-scoreboard).
3. Stránka track recordu, kde se kalibrační křivka „ukáže až po prvních 10 vyhodnoceních“ a do té doby je prázdné místo s vysvětlením – [Calibration Ledger: Track record (27.–30. 4. 2026)](https://calibrationledger-com.pages.dev/track-record/).
4. Scorecard přesnosti AI předpovědí: Brier proti podlaze „50 % na všechno“, „mladý deník, ne track record“ u malého vzorku, kalibrace jako tabulka košů – [World Monitor: AI forecast accuracy Brier scorecard (21. 7. 2026, akt. 7. 10. 2026)](https://www.worldmonitor.app/blog/posts/ai-forecast-accuracy-brier-scorecard-worldmonitor/).
5. Vzory dashboardů: srovnání s benchmarkem přímo v grafu, značka prahu přímo v rozhraní (Oura), postup jako „baterie“ (monday.com), rozpad skóre na příspěvky – [DesignRush: Best Dashboard Designs in 2026 (11. 11. 2026)](https://www.designrush.com/agency/ui-ux-design/dashboard/trends/best-dashboard-design).
6. 14 UI trendů 2026 (adaptivní dashboardy, viditelné kroky agentů, strategický minimalismus, liquid glass, retrofuturismus a neon) – [Lazarev.agency: UI trends 2026 (2. 2. 2026)](https://www.lazarev.agency/articles/ui-trends-2026).

**Zapojeno – 📏 Měření dopředu ve Věštírně jako výsledková tabule** (bod 1 + 2 + 3 + 5; navazuje na Věštírnu 19.–24. 12.; kolekce `predictions` má od 28. 12. první vyhodnocení, `track_record.n` = 8)
- Nahoře verdikt slovy pro každý horizont se štítkem „zatím nerozhodnuto“ / „přidává“ / „zatím nepřidává“ (podle `verdict` v research/predictions.py: od 30 vyhodnocení, skill > 0,02): „Za 7 dní je AI po 8 vyhodnoceních o 2 % lepší než historický základ (Brier 0,623 proti 0,635) … nejpravděpodobnější výsledek nastal v 38 % … chybí ještě 22, do té doby může jít o náhodu.“
- Karta horizontu: ukazatel vzorku 10 dílků n/30, Brierův index ve třech pruzích na společné ose 0–100 – AI (fialová), historický základ (azurový obrys), rovnoměrný odhad ⅓ · ⅓ · ⅓ (šrafa) – s Brierovým skóre pod číslem. Malé rozdíly jsou na plné ose záměrně vidět jako malé.
- Vrstvy proti základu: věta (kolik vrstev překonává základ o víc než laťku, nejlepší a nejhorší), divergentní pruhy od nulové čáry = základ, žlutá čárkovaná laťka +2 %, šrafa pod 30 vyhodnoceními, n u každé vrstvy; na mobilu krátké názvy.
- Prázdné místo pro diagram spolehlivosti „ukáže se po 30 vyhodnoceních – teď 8“. Původní tabulky čísel zůstávají v rozbalovací části „Všechna čísla v tabulce“ s vysvětlením Brieru a indexu.
- Jen pole `track_record.horizons.*` a `track_record.layers.*`; dopočítává se jen index z Brierova skóre. Prázdný stav (n = 0) beze změny. Snímek `PRED_SNAPSHOT` obnoven na dokument `predictions/state` z 28. 12. Záznam 29. 12. v ✨ Co je nového, doplněný `claude:search`. Kolekce, pole, čtení databáze, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, `#vestirna`, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý), se snímkem publikace: bez chyb skriptu, bez vodorovného posunu stránky ani čtvrti. Opraveno při kontrole: kolize s globální třídou `.bar` (laťka měla výšku 7 px), popisky os neseděly s pruhy (teď ve stejné mřížce jako řádky), neobratná věta verdiktu. Publikováno jako „Design 29. 12.“ (verze 78).

**Zjištěno (mimo design)**: první vyhodnocení Věštírny (7 dní, n = 8): Brier AI 0,623, základ 0,635, rovnoměrně 0,667, trefa nejpravděpodobnějšího výsledku 38 %; vrstvy geopolitika, on-chain, makro a sentiment +7 až +9 % proti základu, tradeři −5 %, technika −14 % – vše „málo dat (8/30)“. Místní klon se opět rozcházel s `origin/main` (mělký klon, 50 × 50 commitů automatů); místní větev zálohována (`backup-local-main`) jen v tomto běhu, práce na `origin/main`.

**Odloženo**
- Diagram spolehlivosti (bod 3, 4) – až od 30 vyhodnocení; v dokumentu zatím chybí koše pravděpodobností, přenos by je musel přidat.
- Seznam jednotlivých vyhodnocených predikcí včetně omylů (bod 2) – dokument `predictions/state` drží jen souhrn; jednotlivé řádky jsou jen v `research/predictions.jsonl`. Zapojit, až je přenos přidá.
- „Honesty block“ zaznamenáno × vyhodnoceno × čeká (bod 2) – počet čekajících predikcí v databázi není; nedopočítávat odhadem.
- Pokrytí scénářů (`scenario_coverage`) – význam pole v souhrnu není jednoznačný (podíl řádků, kde scénář existuje); nezobrazeno, dokud se neupřesní.
- UI trendy (bod 6) – sklo, neon i 3D stránka má; adaptivní rozvržení zamítnuto dřív (viz 24. 12.).
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–25. 12.).

## 2026-12-30 (denní běh designéra)

**Nalezené prvky**
1. Kalendář unlocků s přepnutím seznam ↔ kalendář (týden / měsíc / rozpis), součtem hodnoty za den a radou řadit podle hodnoty nebo podílu oběhu (podíl oběhu je pro držitele důležitější) – [Tokenomist: Unlock calendar (25. 12. 2026)](https://www.tokenomist.ai/learn/glossary-term/unlock-calendar).
2. Týdenní tabulka největších unlocků seřazená podle hodnoty v $, sloupec % oběhu, pomlčka u chybějícího údaje, lineární uvolňování odděleně od jednorázových – [DefiLlama: Biggest token unlocks in the next 7 days (okno 30. 12. 2026 – 6. 1. 2027)](https://defillama.com/unlocks/this-week).
3. Přehled trackerů unlocků 2026 („supply-event first“ rozhraní, upozornění) – [DEXTools: Top 5 token unlock trackers in 2026](https://www.dextools.io/tutorials/top-5-token-unlock-trackers-2026) (bez data, bez konkrétních prvků UI).
4. 18 UI trendů 2026 ve čtyřech skupinách, mimo jiné „Data-Dense Utilitarian UI“ (kompaktní obrazovky s hodně informacemi pro expertní práci) a chrom / liquid metal – [daisyUI: 18 UI design trends for 2026](https://trends.daisyui.com/ui-design-trends-2026/) (bez data).
5. Dashboard jako „data storytelling“ místo tradičního rozložení – [The Weekly Signal: Dashboard futures 2026 (24. 2. 2026)](https://buttondown.com/designSignalAI/archive/dashboard-futures-2026-design-patterns/) (jen upoutávka, bez konkrétních vzorů).

**Zapojeno – 🗓️ Časová osa unlocků v Draft City** (bod 1 + 2 + 4; kalendář byl dosud jen plochý seznam 35 položek)
- Nad seznamem „Kalendář · unlocky a airdropy“ nový blok: úvodní věta (kolik unlocků a airdropů je v příštích 7 dnech a kolik z nich velkých, nejrušnější den, největší podle podílu oběhu a podle hodnoty v $), pod ní sloupec pro každý den od dneška (desktop do posledního data, max. 35 dní; mobil 14 dní), každá položka jeden dílek – plný = velký (stejné pravidlo jako dosud: ≥ 2 % oběhu nebo ≥ 50 M$), růžová = tlak na cenu (`impact` bear), šedá = neutrální / nejasné (čárkovaně), azurová = airdrop. Dnešek zvýrazněný, víkendy jemně podbarvené, po stranách počet „proběhlo“ a „později“, legenda.
- Najetí / fokus na den ukáže počet položek a součet uvedených hodnot v $ (s „X z Y s hodnotou“, když některé hodnotu nemají); klepnutí na dílek posune seznam na položku a krátce ji zvýrazní (bez animace při omezeném pohybu). Každý dílek je tlačítko s popisem pro čtečky.
- Seznam rozdělený do skupin s přilepeným záhlavím a počtem (Proběhlo / Dnes a zítra / Do 7 dní / Do 30 dní / Později / Bez data) a přepínač Pořadí: Podle data · % oběhu · Hodnota $ (položky bez údaje na konci ve skupině „Bez údaje“).
- Jen pole `ai.items[].date / kind / size_pct / size_usd / impact / coin` z kolekce `scout`; dopočítává se jen počet a součet za den. Snímek `SCOUT_SNAPSHOT` obnoven na dokument `scout/state` z 30. 12. (byl z 29. 11.). Záznam 30. 12. v ✨ Co je nového, doplněný `claude:search`. Kolekce, pole, čtení databáze, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, `#draft-city`, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý), se snímkem z 30. 12.: bez chyb skriptu (jen zablokovaná písma Google Fonts v sandboxu), bez vodorovného posunu stránky ani čtvrti; 35 dílků na 29 dnech (mobil 26 na 14 dnech + 9 později), klepnutí posune a zaostří položku, řazení podle % oběhu funguje. Opraveno při kontrole: použití pomocné funkce před její definicí (blok zmizel), dílky na 375 px byly při 29 dnech příliš malé na dotyk (teď 14 dní), zalomené datum „1. / 1.“ ve větě, poslední popisek osy zasahoval do počtu „později“. Publikováno jako „Design 30. 12.“ (verze 79).

**Zjištěno (mimo design)**: v kalendáři je 35 položek (33 unlocků, 2 airdropy), 22 v příštích 7 dnech, nejvíc 1. 1. 2027 (10). Pole `size_pct` AI lovec plní různě – někdy % oběžné supply, jindy % tržní hodnoty nebo uvolněné supply (vidět v titulcích); stávající štítek ho popisuje jako „% oběhu“. Stálo by za to sjednotit v promptu talent-scout. Místní klon se opět rozcházel s `origin/main` (50 × 50 commitů automatů); práce na čisté kopii `origin/main`.

**Odloženo**
- Měsíční mřížka kalendáře (bod 1) – položky jsou do ~5 týdnů dopředu; osa po dnech ukáže víc na menší ploše, mřížka by na mobilu byla nečitelná.
- Lineární uvolňování jako samostatný tok (bod 2) – data nerozlišují cliff a lineární unlock (jen text titulku).
- Upozornění na blížící se unlock (bod 3) – stránka je jen pro čtení; silné signály jdou na Telegram mimo stránku.
- Hustší „utilitární“ vzhled (bod 4) – Kompaktní zobrazení už existuje (30. 11.); chrom-neon vzhled zůstává.
- Data storytelling (bod 5) – bez konkrétních vzorů; „Ve zkratce“ a úvodní věty už stránka má.
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–29. 12.).

## 2026-12-31 (denní běh designéra)

**Nalezené prvky**
1. Trychtýř jako obyčejný pruhový graf: podíly mezi kroky přímo u pruhů, část × celek jako skládaný pruh, ne zužující se tvar – [Atlassian: A complete guide to funnel charts](https://www.atlassian.com/data/charts/funnel-chart-complete-guide) (bez data).
2. Design ohlédnutí Ente Rewind 2026: rytmus karta otázky → karta odpovědi, jen „počitatelná fakta“, nápady vyřazené, když aplikace nezná odpověď poctivě, karty navržené i pro uživatele s málem dat – [Ente: How we designed Ente Rewind 2026 (8. 12. 2026)](https://ente.com/blog/designing-rewind-2026/).
3. Pevnější web pro datově náročné aplikace – načítání, chyby a částečná data, rychlost při opakované práci (výběr v newsletteru) – [Smashing Newsletter #590 (22. 12. 2026)](https://www.smashingmagazine.com/the-smashing-newsletter/smashing-newsletter-issue-590/).
4. Pořadí potvrzovacího tlačítka (OK první, nebo poslední) – tamtéž, [Smashing Newsletter #590](https://www.smashingmagazine.com/the-smashing-newsletter/smashing-newsletter-issue-590/).
5. Řádek žebříčku se změnou pořadí slovy a symbolem, ne jen barvou („Nahoru 4 · 7 → 3“, „Beze změny“, „Nový“) – [shadcn.io: Stats leaderboard with delta](https://www.shadcn.io/blocks/stats-leaderboard-with-delta) (bez data).
6. Screened feed – nové meme coiny se před zobrazením prosejí (bundly, clustery peněženek) a zbylé dostanou jedno skóre koncentrace – [HackerNoon: Bubblemaps rebuilds its platform… (16. 9. 2026)](https://hackernoon.com/bubblemaps-rebuilds-its-platform-to-screen-out-rug-pulls-before-traders-ever-see-the-token).

**Zapojeno – ⏳ Posledních 24 hodin v Degentownu** (bod 1 + 3 + 6; pole `hourly` kolekce `degen` se dosud nikde nezobrazovalo)
- Pod čtyřmi čísly Degentownu nový blok: úvodní věta (kolik nových coinů, kolik prošlo on-chain rozborem a s jakým podílem, kolik veto a kolik skóre 85+, kolik signálů a papírových obchodů měly všechny účty dohromady, v kolika z 24 hodin rozbory běžely a kdy naposledy). Když je denní limit RPC z ≥ 98 % vyčerpaný nebo zdroj v `sources` nehlásí „ok“, věta to řekne červeně (bez domněnky o příčině).
- Síto jako pruhy (bod 1): „Nové coiny → rozebrané“ s podílem a „Výsledek rozborů“ jako skládaný pruh veto / 85+ / ostatní.
- Hodinový pás: 24 sloupců = nové coiny za hodinu (lineárně od nuly), pod nimi řádek on-chain rozborů ve vlastním měřítku (popsáno „nejvíc N za hodinu“), šrafa = hodina bez rozborů, růžová tečka = hodina s papírovým obchodem. Každý sloupec je tlačítko s popisem pro čtečky; najetí, klepnutí nebo ← → / Home / End ukážou řádek s čísly hodiny (`aria-live`), výchozí je poslední hodina. Čas převeden z UTC na místní.
- Poznámka: signály a obchody počítají všechny účty včetně Kopírky, Graduace a opice, proto jich může být víc než coinů se skóre 85+. V Kompaktním zobrazení bez poznámky. Na mobilu se pruhy síta lámou pod popisek a osa ukazuje každou druhou hodinu.
- Jen pole `totals24`, `hourly`, `sources`; dopočítávají se jen podíly a počet hodin s rozbory. Snímek `DEG_SNAPSHOT` obnoven na dokument `degen/state` z 31. 12. (byl z 23. 11.). Záznam 31. 12. v ✨ Co je nového, doplněný `claude:search`. Kolekce, pole, čtení databáze, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, `#degentown`, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý), se snímkem z 31. 12.: bez chyb skriptu, bez vodorovného posunu stránky ani čtvrti; 24 sloupců, šipky přepínají hodinu. Opraveno při kontrole: chybějící pomocná funkce `$` v novém bloku (blok zůstal prázdný), zelené rozbory nejdřív kreslené uvnitř sloupce s matoucí legendou „podíl ze sloupce“ (teď samostatný řádek s vlastním měřítkem), věta „Účty z toho měly…“ naznačovala, že signály vznikly z rozborů. Publikováno jako „Design 31. 12.“ (verze 80).

**Zjištěno (mimo design)**: za posledních 24 h (do 31. 12. 11:46 UTC) běžely on-chain rozbory Degentownu jen 5 hodin (00–04 UTC, 298 rozborů, 180 veto, 0 se skóre 85+); od 05 UTC 0 rozborů. V `sources`: veřejné RPC 7 991 / 8 000 dnes, pump.fun „chyba HTTP 530“. Příčinu výpadku rozborů nezkoumáno. Místní klon se opět rozcházel s `origin/main` (50 × 50 commitů automatů); práce na čisté kopii `origin/main`.

**Odloženo**
- Rytmus otázka → odpověď a odznaky (bod 2) – ohlédnutí „Rok 2026“ už karty otázka → odpověď má (23. 12.); zásadu „jen počitatelná fakta“ stránka dodržuje.
- Pořadí potvrzovacích tlačítek (bod 4) – Agentown je jen pro čtení, potvrzovací dialogy nemá.
- Změna pořadí slovy (bod 5) – šipky ▲N / ▼N a „nové“ od minulé návštěvy už Žebříček má (10.–11. 11.).
- Jedno skóre koncentrace (bod 6) – Degentown má vlastní skóre 0–100 a veta; feed bez prosetých coinů by schoval data, která se tu měří.
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–30. 12.).

## 2027-01-01 (denní běh designéra)

**Nalezené prvky**
1. Nastavení průhlednosti skla od „čirého“ po „plně tónované“ a zásada kritický text a ovládání držet vizuálně stabilní nad měnícím se pozadím – [Smashing Magazine / Soumyo Chaki: The Secret Of Tomorrow: Moving Beyond Flat Design To Interactive Experiences (11. 12. 2026)](https://www.smashingmagazine.com/2026/12/moving-beyond-flat-design-interactive-experiences/).
2. Trendy 2027: průsvitné plochy jen na navigaci a klíčových akcích, ne za běžným textem; uživatelský „transparency slider“; podpora omezeného pohybu; větší dotykové cíle – [Lollypop: Design trends 2027 (akt. 4. 12. 2026)](https://lollypop.design/blog/2026/december/design-trends-2027/).
3. Systémová preference `prefers-reduced-transparency` v CSS – [Chrome for Developers: CSS prefers-reduced-transparency](https://developer.chrome.com/blog/css-prefers-reduced-transparency) (bez data v náhledu).
4. Doporučení AI, která si uživatel „vlastní“: zdroj u každého tvrzení, upravitelný předpoklad, náhled dopadu, zaznamenaný důvod, stav čerstvosti; protivzory „Confidence Theater“ a „Trace Dumping“ – [Smashing Magazine / Victor Yocco: Designing AI Recommendations Users Can Own (22. 12. 2026)](https://www.smashingmagazine.com/2026/12/designing-ai-recommendations-users-can-own/).
5. Ruční testy přístupnosti: pořadí fokusu, fokus v dialozích a menu, kvalita popisků – [Smashing Magazine / Mythili Raju: Manual Vs. Automated Accessibility Testing (29. 12. 2026)](https://www.smashingmagazine.com/2026/12/manual-vs-automated-accessibility-testing/).
6. CSS Wrapped 2026 – 33 novinek v pěti skupinách (textová verze stále bez seznamu) – [Chrome for Developers: CSS Wrapped 2026 (8. 12. 2026)](https://developer.chrome.com/blog/css-wrapped-2026).

**Zapojeno – 🪟 Vzhled skla v Přehledu města** (bod 1 + 2 + 3)
- V kartě Přehled města (tlačítko Přehled, na mobilu spodní karta) nová sekce „Vzhled · pamatuje si tento prohlížeč“: přepínač **Sklo nad městem** Čiré / Vyvážené / Tónované (skupina přepínačů s `role="radio"`, šipky, Home/End, dotykové cíle 44 px), u každé volby malý náhled skla nad barevným pruhem. Karta Přehledu sama je sklo, takže se změna ukáže hned na místě.
- Čiré = průhlednější panel (α 0,48, karta Přehledu 0,6) se silnějším rozostřením a stínem pod textem karty; Vyvážené = dosavadní vzhled (výchozí); Tónované = plné pozadí bez `backdrop-filter` (lišta, karta budovy, Přehled, prohlídka, „← Celé město“, ovládání tabule, přilepená hlavička čtvrtí; bez rozostřeného závoje pod hlavičkou).
- Když systém hlásí `prefers-reduced-transparency: reduce` a čtenář nic nezvolil, výchozí je Tónované; věta pod přepínačem říká proč („Výchozí, protože systém žádá méně průhlednosti“ / „Tvoje volba“). Volba v `localStorage` (klíč `agentown-glass-v1`).
- Pod ním přepínač **Hustota tabulí ve čtvrtích** Pohodlné / Kompaktní – stejné nastavení jako tlačítko s proužky v hlavičkách čtvrtí (28. 11.), teď i na jednom místě.
- Paleta (Ctrl K): „Sklo: čiré / vyvážené / tónované“ (hledá i „průhlednost“, „vzhled“); záznam 1. 1. 2027 v ✨ Co je nového s „Vyzkoušet“ → Přehled města; doplněn `claude:search`. Žádná data se nemění ani nepřidávají. Kolekce, pole, čtení databáze, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý), všechny tři režimy skla s otevřeným Přehledem a Laboratoř s přilepenou hlavičkou v Tónovaném: bez chyb skriptu, bez vodorovného posunu. Volba přežije obnovení stránky, šipky přepínají a drží fokus, přepínač hustoty mění `data-density`, 3 položky v paletě, „Vyzkoušet“ otevře Přehled se sekcí Vzhled; s emulovaným `prefers-reduced-transparency: reduce` je výchozí Tónované se správnou větou. Publikováno jako „Design 1. 1.“ (verze 81).

**Zjištěno (mimo design)**: místní klon se opět rozcházel s `origin/main` (50 × 50 commitů automatů); místní větev zálohována (`backup-local-main`) jen v tomto běhu, práce na `origin/main`. Kolekce `liquidity` je v databázi prázdná (čtvrť Likvidita jede jen ze snímku).

**Odloženo**
- Posuvník průhlednosti místo tří stupňů (bod 1, 2) – tři pojmenované stupně jsou srozumitelnější a dají se popsat; plynulý posuvník by u čirých hodnot dovolil nečitelný text.
- Zmenšování lišty při prohlížení (bod 1, Liquid Glass) – 3D město se neposouvá; ve čtvrtích se přilepená hlavička už zužuje (20. 11.).
- Upravitelný předpoklad, náhled dopadu, zaznamenaný důvod (bod 4) – Agentown je jen pro čtení, rozhodnutí se tu nedělají; zdroj a čerstvost pokrývají Původ čísel (16. 12.) a Stav dat (1. 12.).
- Ruční audit fokusu (bod 5) – nové ovládání prošlo klávesnicí; celkový audit dialogů zvážit samostatně.
- CSS Wrapped 2026 (bod 6) – bez seznamu novinek v textové verzi (viz 25. 12.).
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–31. 12.).

## 2027-01-02 (denní běh designéra)

**Nalezené prvky**
1. Dotazy přirozeným jazykem v dashboardu: navržené otázky pro nové uživatele, odpověď (graf, tabulka, krátké vysvětlení) spolu s tím, jak byl dotaz pochopen – [Originux: Dashboard design trends 2027 (6. 11. 2026)](https://www.originux.com/resources/blog/dashboard-design-trends-2027-what-teams-should-know/); tamtéž „honest status“ (možnost pozastavit živý tok), přepnutí systémového režimu barev a datové tabulky jako alternativa grafů.
2. Verdikty k trendům dashboardů 2027: „what-if“ posuvníky jako nejcennější vzor, progresivní odkrývání, „jedna myšlenka na posun“ – [Fuselab Creative: Dashboard design trends 2027 (akt. 18. 12. 2026)](https://fuselabcreative.com/top-dashboard-design-trends-2025/).
3. Zkosené rohy přes `corner-shape: bevel` jako postupné vylepšení; stín a obrys kopírují zkosení, oprava barev sousedních okrajů v Chrome 159 (8. 12. 2026) – [Josh W. Comeau: Creating bevelled corners (1. 12. 2026)](https://www.joshwcomeau.com/css/bevel-corners/) (přes [Waterloo Web Dev Rev Wrap 8. 12. 2026](https://uwaterloo.ca/web-resources/blog/web-dev-rev-wrap-december-8-2026)).
4. Žebříček s pilulkami kategorií, hledáním, známkami A+–B a řádkem „For agents: llms.txt“ – [SaaSFrame: Ora Agent Readiness Leaderboard (zachyceno 7. 12. 2026)](https://www.saasframe.io/examples/ora-agent-readiness-leaderboard).
5. Modální okno v design systému: první Esc zavře jen vnořený výběr / popout, další Esc okno; fokus cyklí uvnitř – [Nord Design System: changelog 5.5.1 (4. 11. 2026)](https://nordhealth.design/changelogs).
6. Metodika žebříčku agentů: 95% interval u každého odhadu, dílčí žebříčky podle signálů – [Arena: Agent Arena methodology (4. 6. 2026, akt. 15. 10. 2026)](https://arena.ai/blog/agent-arena-methodology/).

**Zapojeno – 💬 Otázky v paletě hledání** (bod 1)
- Paleta (Ctrl K / lupa) začíná skupinou „Otázky · odpověď hned z dat města“: šest otázek, u každé odpověď přímo v řádku a pod ní drobně „z dat: …“ (jaká pole odpověď používá – obdoba „jak byl dotaz pochopen“). Enter / klepnutí otevře čtvrť s podrobnostmi.
  1. Kolik strategií je aktivních? – `strategies.status`, `paper.n` (stejné počítání jako číslo v horní liště).
  2. Která strategie vede v ověření? – `backtest.oos_r` a 95% interval z `oos_t` stejně jako Ve zkratce Žebříčku („od dalších N strategií se ale průkazně neliší“ / „vede průkazně“). → Žebříček.
  3. Kolik papírových účtů je v plusu? – `accounts.live.net`, `live.n_trades`, upozornění na vzorek pod 30 obchodů. → Laboratoř.
  4. Jsou teď otevřené pozice? – počet po částech (Jádro, Pyramida, Laboratoř, Downtown); bez přehledu skeneru to řekne („zatím nedorazil, takže to teď nevím“). → Otevřené pozice.
  5. Přidává Věštírna něco proti historickému základu? – `track_record.horizons.7d` (Brier AI × základ, verdikt s laťkou 30 vyhodnocení a +0,02 jako ve Věštírně). → Věštírna.
  6. Jsou čísla čerstvá? – stejný výpočet jako Stav dat, vyjmenuje zpožděné zdroje. → Stav dat.
- Otázka bez dat se neukáže; dotaz hledá i v otázkách (např. „kdo vede“, „pozice“, „čerstvá“). Na mobilu a v Kompaktním zobrazení bez řádku „z dat“. Počet v patičce „N výsledků“ (dřív „míst“). Záznam 2. 1. v ✨ Co je nového s „Vyzkoušet“ → paleta; doplněn `claude:search`. Nic se nedopočítává navíc, nic se nepředpovídá. Kolekce, pole, čtení databáze, capabilities, čtvrti, odkazy i 3D město beze změny.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a WebGL SwiftShader, 1280 a 375 px, tmavý i světlý systémový režim (vzhled záměrně jen tmavý), se snímkem publikace: bez chyb skriptu, bez vodorovného posunu; všech šest otázek otevře správnou čtvrť, hledání „kdo vede“ najde otázku, „Vyzkoušet“ v Co je nového otevře paletu. Opraveno při kontrole: podtržítka v názvech polí ořezaná výškou řádku, „od dalších 24 se…“ bez podstatného jména, „25 aktivních z 25“ → „všech 25 … je aktivních“. Publikováno jako „Design 2. 1.“ (verze 83; stavělo na verzi se záznamem Noční osádky z téhož dne).

**Zjištěno (mimo design)**: místní klon se opět rozcházel s `origin/main` (50 × 50 commitů automatů); práce na čisté kopii `origin/main`, místní `main` nedotčen.

**Odloženo**
- Zkosené rohy `corner-shape: bevel` (bod 3) – stránka má rohy squircle (28. 11.); míchat dva tvary rohů bez celkového záměru by vzhled rozbilo; zvážit jako jednotný „HUD“ styl štítků najednou.
- Volné psaní otázek s odpovědí AI (bod 1) – odpověď by nebyla ověřitelná a stránka nemá AI capability pro čtenáře; proto jen pevné otázky nad daty.
- „What-if“ posuvníky (bod 2) – zamítnuto dřív (24. 12.), simulace by předstírala výpočet.
- Známky A+–B (bod 4) – zamítnuto dřív (17. 12.); „For agents“ strojově čitelný souhrn – WebMCP odložen 13. 12., Kopírovat shrnutí existuje.
- Vrstvené Esc a audit fokusu dialogů (bod 5) – nativní `<dialog>` fokus drží; samostatný audit zůstává otevřený (viz 1. 1.).
- Dílčí žebříčky podle signálů (bod 6) – Žebříček už má pořadí podle pohledu (16. 12.).
- Ostatní odložené prvky – důvody beze změny (viz 5. 11.–1. 1.).

## 2026-11-29 – 🔭 Draft City: Lovec talentů (na přání uživatele)

**Zadání**: nová kupole, kde agent pravidelně prochází web (sociální sítě, Reddit, finanční weby, fóra) a hledá mince, o kterých se mluví, partnerství a další katalyzátory, velké airdropy a unlocky (možný short) a mince s celou supply v oběhu (menší volatilita).

**Změněno**
- Kupole **Draft City** (střed x −175, z 190, chromová plošina 76 × 76, kupole r 56, jantarová a azurová) s mostem z Downtownu. Uprostřed se otáčí radioteleskop s vlnami, kolem stojí věže kandidátů AI lovce (barva podle teze: zelená long-watch, korálová short-watch, ledová low-vol, výška podle změřeného výsledku). Nad kupolí nápis DRAFT CITY s počtem kandidátů a unlocků.
- Záložka Draft City v horní liště (na desktopu v „Více ▾“) a v paletě (Ctrl K). Tabule: souhrn, 📅 kalendář unlocků a airdropů s odpočtem dní, velikostí a zdroji, 🎯 draft (karty kandidátů s tezí, potvrzením, vyvrácením a výsledkem měření), 📣 o čem se mluví (měřeno × AI), 🤝 katalyzátory, ⚠️ rizika a podvody, 🧊 plně v oběhu, 💧 nejvíc tokenů teprve přijde, 📊 úspěšnost podle druhu proti 🐒 náhodné minci, poslední kandidáti, stav zdrojů.
- Data z nové kolekce `scout` (dokument `state` = research/scout.json); v publikaci je snímek z 29. 11.

**Ověření**: Playwright se skutečnou Three.js r160 (sparse klon z GitHubu) a SwiftShader, 1280 a 375 px: bez chyb konzole, tabule bez vodorovného posunu (6 karet, 7 položek kalendáře), „Ukázat ve městě“ přeletí na kupoli, záložka je v „Více ▾“. Ostatní čtvrti, kolekce a capabilities beze změny. Publikováno jako „Draft City 29. 11.“ (verze 50).
