# Audit: Pyramida (P2) a jednotnost účetnictví účtů – 25. 12. 2026

> Poznámka (25. 12. 2026): detailní záznam auditu, souhrn je v `reports/agentown_audit.md`. Opravy označené „OPRAVENO A OTESTOVÁNO“ jsou zapsané ve větvi `claude/agentown-audit-2026-12-25` (do `main` až po schválení). Cesty do `/tmp/…/scratchpad` odkazují na ověřovací skripty dočasného prostředí auditu – v repozitáři nejsou.


Repo: `/home/claude/trading-team`, větev `claude/agentown-audit-2026-12-25`, HEAD `22fd4a56`. Auditor repo jen četl.
Skripty a výstupy jsou v této složce (`indep.py`, `repo_on_approx.py`, `variants.py`, `decompose_repo.py`, `t1_error.py`,
`repo_copy/` = kopie repa s opravou a testy, `equity_fix.diff`, `equity_test.diff`).

**Omezení dat:** offline nejsou žádné OHLC svíčky. `scanner/cache/` v repu není (gitignore) a v historii gitu se nikdy
neobjevila. Jiná OHLC cache v repu není, `tests/fixtures` mají jen pár krátkých akciových a 1H oken. K dispozici jsou jen denní
závěry `research/predict_input/candles/*.csv`; BTC začíná 28. 12. 2016, stejně jako okno yfinance 3650 d. Nezávislá
rekonstrukce proto běží na **aproximovaných svíčkách**: Open = předchozí Close, High = max(O, C), Low = min(O, C), tedy bez
knotů. Absolutní čísla z ní **nejsou** odhadem skutečného výsledku. Slouží jen k porovnání implementace a k relativním
citlivostem. Čísla, která skutečně platí pro +8 631 %, jsou odvozená z `research/city_accounts.json` (viz P2).

---

## Přehled

| # | Oblast | Stav | Závažnost |
|---|---|---|---|
| P1 | Simulace pyramidy, limity a účet odpovídají psaným pravidlům (nezávislá reimplementace) | OVĚŘENO – BEZ CHYBY | – |
| P2 | Původ +8 631 %: skládání 1 % + býčí roky. Při pevném riziku ≈ +527 % | METODICKÁ SLABINA | vysoká |
| P3 | Propad −23,1 % je jen z uzavřeného účtu, otevřené pozice nejsou přeceněné | METODICKÁ SLABINA | střední |
| P4 | Signál na uzavřené svíčce a vstup na jejím zavření (test i papír stejně) | OVĚŘENO – BEZ CHYBY | – |
| P5 | Pořadí ve svíčce: po přidání se nový stop v téže svíčce nekontroluje | METODICKÁ SLABINA / VYŽADUJE DALŠÍ DATA | vysoká (citlivost) |
| P6 | Mezera za stopem se plní na stopu, ne na otevření (laboratoř to řeší správně) | METODICKÁ SLABINA | střední |
| P7 | Riziko otevřené pozice po přidání > 1 R (AVAX −1,421 R je spočítané správně) | OVĚŘENO – BEZ CHYBY (výpočet) + METODICKÁ SLABINA (riziko) | střední |
| P8 | Účet „bez páky“ se nevynucuje, expozice může přesáhnout kapitál | METODICKÁ SLABINA / VYŽADUJE DALŠÍ DATA | střední |
| P9 | Zahřátí EMA 200 a filtr paniky neaktivní v prvních 200 svíčkách testu | NÍZKÁ PRIORITA – PONECHÁNO | nízká |
| P10 | Klouzavé okno yfinance 3650 d, jiný zdroj dat než papír (Kraken) | METODICKÁ SLABINA | střední |
| P11 | Papír a zpětný test berou ve stejném období jiné obchody | VYŽADUJE DALŠÍ DATA | střední |
| P12 | Funding a výpůjčka u shortů se nemodelují (7/7 papírových obchodů Pyramidy jsou shorty) | METODICKÁ SLABINA | nízká–střední |
| B1 | Účty 1 000 / 5 000 / 10 000 USD | OVĚŘENO – BEZ CHYBY (oddělené či normalizované) + výhrada k popiskům | nízká |
| B2 | `scanner/equity.py`: jádro po T1 přeceněné celou pozicí | **OPRAVENO A OTESTOVÁNO** (ve větvi auditu) | střední |
| B3 | Čísla v `positions.json` (usd = R × 50, −1,421 R, laboratoř bez stopu) | OVĚŘENO – BEZ CHYBY | – |
| B4 | Papírový účet desku sčítá překrývající se experimenty na stejném signálu | METODICKÁ SLABINA | střední |
| B5 | Exekuce a náklady se mezi čtvrtěmi liší (jádro/pyramida a laboratoř) | METODICKÁ SLABINA | nízká–střední |
| B6 | Laboratoř bez stopu: „1 R“ je jen nominální (2 ATR) | METODICKÁ SLABINA | nízká |
| B7 | Dvě různé hodnoty „r_now“ pro tutéž pyramidovou pozici | NÍZKÁ PRIORITA – PONECHÁNO | nízká |

**Pět nejdůležitějších podle dopadu:** P2 (prezentace +8 631 % je hlavně efekt skládání a rizika 1 %, které desk
nepoužívá), P5 a P6 (optimistické plnění, výsledek je na něj velmi citlivý), P3 a P8 (propad a páka jsou podhodnocené),
B2 (chyba v živé křivce účtu, opravená na kopii), P11 (papír zatím zpětný test nereplikuje).

---

## P1 – Implementace pyramidy odpovídá psaným pravidlům
- **Hypotéza:** výsledek je nafouknutý chybou v implementaci (přidávání, stop, limity, účet).
- **Zjištění:** vlastní implementace podle textu pravidel (`scanner/pyramid.py:5-10`, `reports/pyramid.md`) dává na
  stejných datech **přesně** totéž co repo: `research/experiments/pyramid.py` (`pyramid()` ř. 204–234,
  `portfolio()` ř. 262–276) + `research/city_accounts.account` (ř. 66–85).
- **Důkazy:** `repo_on_approx.py`. Repo i nezávislý výpočet mají 866 obchodů, ΣR 1 711,5, max |ΔR| = 3,6·10⁻¹⁵,
  shodu 866/866 obchodů a stejný konečný účet i propad. Moje účetnictví spuštěné na seznamu obchodů z repa dává stejný konec
  i propad jako `ca.account`. Živá simulace `scanner/pyramid.simulate` (ř. 35–67) je řádek po řádku stejná jako
  `research/experiments/pyramid.pyramid`. Náklady 0,15 % na stranu jsou u každého kusu na vstupu i výstupu
  (ř. 47 / 218), živě `fee_pct + slippage_pct` = 0,15 (`scanner/scan.py:172`).
- **Závažnost:** –. **Dopad:** +8 631 % nevzniklo chybou v kódu simulace. **Rozhodnutí:** ponechat.
- **Ověření:** `python3 repo_on_approx.py` → `{'both': 866} max |dR| 3.55e-15`.
- **Nejistoty:** shoda platí na aproximovaných datech. Na skutečných OHLC kód běží stejně, ale výsledek závisí na P5 a P6.

## P2 – Odkud se bere +8 631 % (1 000 → 87 310 USD)
- **Hypotéza:** číslo je dané chybou nebo nereálným skládáním.
- **Zjištění:** výpočet je aritmeticky konzistentní. Je to ale hlavně **efekt skládání** při riziku 1 % aktuálního účtu
  (`city_accounts.py:33`, `account` ř. 77 `size = eq * risk`) a soustředění zisku do let 2017–2021.
  - (a) Rozdělení R: ΣR ≈ **527 R** za 756 obchodů, Ø ≈ +0,70 R. Odhad je z křivky účtu (krok ≈ 12 dní,
    ret ≈ 1 % × ΣR). Souhlasí s reportem (748 × 0,70 = 524 R, `reports/pyramid.md:15`). Úspěšnost 27,6 %, série ztrát 18.
    Nejlepší krok křivky je +63,7 % za ~12 dní, tedy zisk z několika souběžných pozic se 4 kusy.
  - (b) Skládání: **pevné riziko 10 $/R (1 % ze startu) → ≈ 6 270 USD (+527 %)**. Skládané 0,5 % (riziko, které má desk
    v `scanner/config.yaml:24`) → ≈ 11 200 USD (+1 019 %). Skládané 1 % → 87 310 USD. Skládání tedy dělá ~14× rozdíl.
  - (c) Období: součin ročních výnosů = 87,3×. Z toho **2020–21 dělají ×6,1** (+143,8 % a +151,4 %) a **2017–2021
    ×28**. Bez 2017–21 zbývá ×3,1 za 2022–26. Rok 2017 obchoduje jen BTC (ostatní mince mají data až od 11/2017).
  - (d) Implementační chyby v simulaci se nenašly (P1). Optimismus plnění je popsaný v P5 a P6.
  - Pro srovnání: Donchian se stejným účtem má ΣR ≈ 128 (pevně +128 %, složeně +240 %), Pullback ΣR ≈ 100.
- **Důkazy:** `decompose_repo.py` → `decompose_repo.json`. Zdroj je `research/city_accounts.json`, účet `core:pyramida`
  (years, curve).
- **Závažnost:** vysoká (prezentace). **Dopad:** uživatel vidí +8 631 % a −23 %. Při riziku, které desk skutečně používá
  (0,5 %, bez skládání, `scanner/equity.py:19`), je to řádově +260 % za 10 let (527 R × 0,5 %). Stejné R jsou na jiných
  účtech řádově jiná procenta.
- **Rozhodnutí:** zkoumat a doplnit prezentaci, výpočet neměnit.
- **Změna (návrh):** v `city_accounts.json` u každého účtu ukládat vedle složeného výsledku i `sum_r`, `net_pct_fixed`
  (pevné riziko ze startu) a propad v R, a v Agentownu ukazovat obojí. Výpočet je jeden řádek v `summarize`:
  `fixed = cash + cash*risk*sum(rs)`.
- **Ověření:** `python3 decompose_repo.py` (výstup výše).
- **Nejistoty:** ΣR je odhad z podvzorkované křivky (±několik R). Přesná hodnota vyžaduje cache `scanner/cache`.

## P3 – Propad se měří jen z uzavřených obchodů
- **Hypotéza:** max. propad −23,1 % nezahrnuje ztráty otevřených pozic.
- **Zjištění:** potvrzeno kódem. `summarize` staví křivku jen z bodů uzavření (`city_accounts.py:79-81, 95-100`).
  Experiment počítá propad v R z kumulativního součtu podle data výstupu (`research/experiments/pyramid.py:283-284`).
  U Pyramidy, kde se drží až 20 dní, jsou až 4 kusy a trailing 3 ATR od nejlepšího zavření, se tím skrývá vracení
  otevřeného zisku.
- **Důkazy:** na aproximovaných datech `indep.py` (vlastní přecenění denně) dává složeně 1 %: uzavřený −12,7 %,
  přeceněný −16,3 % (×1,28). Pevné riziko: −2,7 % a −4,3 %. Pesimistické plnění: −28,8 % a −35,3 %.
- **Závažnost:** střední. **Dopad:** skutečný propad účtu bude spíš o čtvrtinu až třetinu horší, než ukazuje Agentown.
- **Rozhodnutí:** zkoumat (jde o nový výpočet, ne o opravu chyby).
- **Změna (návrh):** v `pyramid()` vracet denní hodnotu `close_all(cl[i])` a v `account` přidat `max_dd_mtm_pct`
  (vzor `run_account` v `indep.py`).
- **Ověření:** `python3 indep.py` → `compound_1pct.dd_closed / dd_mtm`.
- **Nejistoty:** poměr ×1,28 je z dat bez knotů. Skutečný poměr vyžaduje OHLC.

## P4 – Signál a vstup v čase
- **Hypotéza:** vstup na rozpracované svíčce nebo look-ahead.
- **Zjištění:** bez chyby. Test zahodí poslední (rozpracovanou) svíčku (`research/experiments/pyramid.py:242`
  `iloc[:-1]`). Signál vzniká na zavřené svíčce `i`, vstup je na `x.c[i]` (`scanner/setups.py:241-245`, `finalize`),
  simulace začíná až svíčkou `h+1` (`pyramid.py:249`). Živě `CandleCache.update` vrací jen uzavřené svíčky
  (`scanner/data.py:47`), `pyramid.update` bere `df.index > hold_time` (`scanner/pyramid.py:118`). Papír i test vstupují
  stejně, na zavření signální svíčky. Laboratoř vstupuje na otevření další svíčky (B5).
- **Důkazy:** citlivost na aproximovaných datech: vstup o den později → Ø R 2,04 místo 1,98, tedy bez zhoršení.
- **Rozhodnutí:** ponechat. **Nejistoty:** vstup přesně na zavření předpokládá provedení v okamžiku zavření (24/7, open ≈
  close). Rozdíl je jen v rámci skluzu.

## P5 – Pořadí událostí ve svíčce (stop / přidání / nový stop)
- **Hypotéza:** pořadí uvnitř svíčky je zvolené optimisticky.
- **Zjištění:** potvrzeno kódem. Pořadí je: 1) stop podle **starého** stopu, 2) přidání kusů, 3) posun stopu na
  `úroveň − 2 ATR`. **Nový stop se v téže svíčce už nekontroluje** (`scanner/pyramid.py:50-62`,
  `research/experiments/pyramid.py:220-231`). Když svíčka dosáhne úrovně přidání a má Low pod novým stopem, pořadí
  nelze z denní svíčky poznat. Simulace pozici vždy nechá žít, a to už s přidaným kusem. Nejlepší zavírací cena pro
  trailing se bere ze zavření téže svíčky, což je v pořádku.
- **Důkazy:** charakterizační test `repo_copy/tests/test_audit_pyramid_fills.py::test_same_bar_add_then_new_stop_not_checked`
  (prochází, tedy dokumentuje chování). Mezní citlivost na aproximovaných datech (`variants.py`, „pesimistické pořadí“):
  Ø R 1,98 → 0,73, složený propad −12,7 % → −34 %. **Pozor:** u svíček bez knotů je to přehnaná horní mez (cesta O→C je
  monotónní), slouží jen jako ukázka, že výsledek na tomto předpokladu silně závisí.
- **Závažnost:** vysoká (citlivost), skutečná velikost neznámá. **Dopad:** test i papír (stejný kód) mohou systematicky
  nadhodnocovat přínos přikupování.
- **Rozhodnutí:** zkoumat jako oddělený experiment, pravidla neměnit.
- **Změna (návrh):** (1) v `pyramid()` počítat „nejednoznačné svíčky“ (přidání a zároveň Low ≤ nový stop) a vykázat jejich
  podíl a součet R. (2) Varianty P2-pes (výstup na novém stopu) a P2-1H (rozhodnout pořadí z 1H svíček OKX, cache
  laboratoře `okx_*_1h`). Pokud se P2-pes a P2 liší o víc než CI, výsledek P2 nebrat jako prokázaný.
- **Nejistoty:** bez OHLC nebo 1H dat velikost nelze určit.

## P6 – Mezera za stopem se plní na stopu
- **Hypotéza:** stop se plní lépe, než by šlo.
- **Zjištění:** potvrzeno kódem. Při `lo ≤ stop` je výstup vždy na `stop` (`scanner/pyramid.py:50-52`,
  `research/experiments/pyramid.py:220-221`), i když svíčka otevřela už za stopem. Laboratoř to dělá správně
  (`research/experiments/strategy_atlas.py`, `simulate`: `if o[t] <= stop: xp = o[t]`). Situace nastává hlavně po
  přidání: nový stop `úroveň − 2 ATR` může ležet nad zavřením svíčky přidání a další svíčka pak otevře pod stopem.
- **Důkazy:** `test_gap_beyond_stop_is_filled_at_stop_not_open` (kopie repa): simulace dává −0,75 R, při plnění na otevření
  −1,50 R.
- **Závažnost:** střední. **Dopad:** optimistický výsledek. U kryptoměn 24/7 je otevření ≈ předchozí zavření, takže to
  nastává jen po svíčkách s velkým obratem. Četnost neznámá.
- **Rozhodnutí:** zkoumat, změna jako oddělená varianta (`px = min(stop, open)` u longu), a do té doby neměnit.
- **Nejistoty:** četnost vyžaduje OHLC.

## P7 – Riziko otevřené pozice po přidání
- **Hypotéza:** `positions.json` ukazuje u pyramidy AVAX `r_loss −1,421` při 2 kusech po 0,5 R, což vypadá jako chyba.
- **Zjištění:** výpočet je správný. Vstup 5,969, původní stop 6,23853, R = 0,26953, kus = 0,5/R = 1,8551/$, ATR =
  0,25529, druhý kus 5,71371, společný stop 5,71371 + 2 × 0,25529 = 6,22429. Ztráta do stopu: −0,4736 − 0,9472 =
  **−1,421 R** ✓ (`scanner/positions_export.py:96-102`). Je to vlastnost pravidla: rozestup přidání (1 ATR) je menší než
  stop po přidání (2 ATR), takže každé přidání **zvětší** riziko do stopu. Obecně je riziko 1,5 × ATR/R s 2–3 kusy
  a 1,0 × ATR/R se 4 kusy. Pullback může mít stop jen 0,5 ATR (`setups.py:146`, min. 0,5 ATR), pak je to až ~3 R na pozici
  (3 % účtu při 1 %). Report uvádí nejhorší výsledek −1,83 R (`reports/pyramid.md:31`). Na aproximovaných datech bylo
  20 z 866 obchodů pod −1 R (min −1,89 R).
- **Závažnost:** střední. **Dopad:** „riziko 1 %“ v Agentownu ani 50 $/R v přehledu pozic nejsou strop ztráty pyramidové
  pozice. Risk-manager s tím nepočítá.
- **Rozhodnutí:** výpočet ponechat. Do zpráv a do Agentownu přidat „riziko do stopu teď“ (už se počítá jako `r_loss`)
  a do reportu větu, že po přidání riziko roste.
- **Ověření:** ruční přepočet výše (shoda na 3 desetinná místa).

## P8 – Páka a souběžné pozice na jednom účtu
- **Hypotéza:** souběžné pozice na 8 mincích mohou přesáhnout kapitál, i když docstring tvrdí „bez páky“
  (`research/city_accounts.py:8`).
- **Zjištění:** limit expozice neexistuje. `account` jen sčítá výsledky (ř. 74–82). Živá Pyramida nemá obdobu
  `cash_only` (`scanner/config.yaml:30` platí jen pro jádro). Aritmeticky: kus = 0,5 % účtu / vzdálenost stopu. Při
  minimálním stopu 1,5 % (`config.yaml`, `min_stop_pct`) jsou 4 kusy = 133 % účtu na jednu pozici, a otevřených může být
  až 8 (2 na strategii a směr × 2 strategie × 2 směry).
- **Důkazy:** na aproximovaných datech `indep.py`, horní mez s konečným počtem kusů: složeně 1 % max **4,4×** účtu,
  95. percentil 2,0×. Pevně 1 %: max 0,81×. Papír 11/2026: 4 souběžné pozice se 4 kusy ≈ 0,7× účtu (vzdálenosti stopu
  8,7–13,6 % z `pyramid_outcomes.jsonl`). Vzdálenost stopu (aproximace) má 5. percentil 2,1 % a medián 5,5 %.
- **Závažnost:** střední. **Dopad:** složený backtest předpokládá v části období notional > kapitál, což na spotu nejde
  a s pákou přináší likvidační riziko. Likvidace a doplnění účtu se v `summarize` natvrdo nastavují na 0 (ř. 90).
- **Rozhodnutí:** zkoumat a opravit docstring.
- **Změna (návrh):** v `account` sledovat notional (potřebuje `risk_pct` a počet kusů v obchodech z `build`) a vykázat
  `max_exposure_x`. Variantu s ořezem na 1× spustit jako experiment.
- **Nejistoty:** přesná expozice vyžaduje skutečné stopy, ATR a časy přidání (cache).

## P9 – Zahřátí indikátorů v prvních svíčkách testu
- **Zjištění:** `ema()` = `ewm(adjust=False)` bez `min_periods` (`setups.py:56-57`). Trend filtr EMA 200 platí od první
  svíčky ještě nezahřátý. Filtr paniky má `min_periods=200` a NaN projde (`setups.py:113, 140-143`). První obchod účtu je
  31. 1. 2017, 34 dní po začátku dat. Živě má skener 600 svíček (`config.yaml:21`), tam problém není.
- **Důkazy:** aproximace bez prvních 200 svíček u každé mince: ΣR 1 711 → 1 596 (−7 %).
- **Rozhodnutí:** NÍZKÁ PRIORITA – PONECHÁNO. Doporučení: v `build()` přeskočit `h < 200`.

## P10 – Zdroj a okno dat testu
- **Zjištění:** zpětný test bere yfinance (`BTC-USD`…) s `period=3650d` (`scanner/evaluate.py:94-107`). Okno se posouvá
  **každý den**, takže start (dnes 31. 1. 2017) i celkový výsledek se denně mění. Účet se přepočítává denně
  (`city-accounts.yml:43`). Papír bere svíčky z Krakenu (`config.yaml:16`), jiné ceny i časování svíček.
- **Dopad:** výsledek nejde zpětně reprodukovat. Starší obchody z roku 2017 postupně vypadávají.
- **Rozhodnutí:** zkoumat. Návrh: pevné datum startu (2017-01-01) a uložit data do `research/` (gz) nebo hash dat do JSON.

## P11 – Papír vs. zpětný test ve stejném období
- **Hypotéza:** papír replikuje zpětný test na stejných signálech.
- **Zjištění:** nereplikuje. Posledních 12 obchodů testu (`city_accounts.json`, `core:pyramida.backtest.last_trades`)
  od 29. 10. 2026: XRP −0,864 (4. 11.), ETH −0,52 (4. 11.), ADA +1,912 a AVAX +0,004 (11. 11.), BTC +4,777 (28. 11.),
  SOL −0,525 (22. 12.), ETH −0,521 (24. 12.), celkem ≈ +4,3 R. Papír (`research/pyramid_outcomes.jsonl`, 7 obchodů):
  ETH −0,519, SOL +3,811, XRP +2,137, ADA +1,575, DOGE +2,505, LINK +1,065, SOL +2,012, celkem **+12,6 R**. Shoduje se jen
  ETH 29. 10. → 4. 11. Papírový účet 1 128,57 USD (+12,9 %) odpovídá ΣR 12,59 při 1 % (kontrola účtu OK).
- **Možné příčiny:** jiný zdroj dat (yfinance USD vs. Kraken USDT), závislost limitů portfolia na cestě, `last_only`
  živě (vynechaný den = ztracený signál) a den podle Prahy místo UTC v `max_new_per_day`.
- **Rozhodnutí:** VYŽADUJE DALŠÍ DATA. Návrh: přehrát `build()` + `portfolio()` na svíčkách Krakenu od 27. 10. 2026 a
  porovnat obchod po obchodu s `pyramid_outcomes.jsonl`.

## P12 – Funding a výpůjčka u shortů
- **Zjištění:** náklady jsou jen poplatek a skluz 0,15 % na stranu. Funding perpů ani výpůjčka na spotu se nepočítají
  (`pyramid.py:218`). Všech 7 papírových obchodů Pyramidy jsou shorty s držením 6–20 dní a až 4 kusy.
- **Rozhodnutí:** METODICKÁ SLABINA. Návrh: přidat funding z `research/carry.py` (historie fundingu OKX) jako variantu
  nákladů.

---

## B1 – Účty 1 000 / 5 000 / 10 000 USD
- **Hypotéza:** různé velikosti účtů jsou nekonzistence.
- **Zjištění:** jsou to legitimně oddělené nebo normalizované účty, každý s jiným pravidlem:
  - **10 000 USD** = papírový účet desku (`config.yaml:23-24`, riziko 0,5 % = **50 $/R pevně, bez skládání**). Používají
    ho `scanner/equity.py:19, 38` (jádro + pyramida + ensemble) a `scanner/positions_export.py:170`.
  - **5 000 USD** = kniha ensemblu uvnitř desku (`capital_frac 0,5 × account_size`, `config.yaml:105`,
    `scanner/ensemble.py` `cap`).
  - **1 000 USD** = normalizovaný účet Agentownu na strategii, **1 % skládaně** (`city_accounts.py:33`). Ensemble se
    přepočítává správně: `1000 × (1 + pnl/5000)` (`city_accounts.py:328`). Kontrola: pozice 4 824,15/5 000 → 964,8 USD,
    `city_accounts` 963,79 (jiný čas snímku).
- **Výhrada:** stejný obchod Pyramidy má v přehledu pozic 50 $/R, v Agentownu 10 $/R × skládání a v equity logu
  50 $/R. Agentown navíc ukazuje riziko 1 %, kdežto desk má 0,5 %. Není to chyba, ale bez popisku to je zavádějící (P2).
- **Rozhodnutí:** ponechat a do Agentownu doplnit popisek „normalizovaný účet 1 000 $, 1 % skládaně; desk: 10 000 $,
  0,5 % pevně“.

## B2 – `scanner/equity.py`: jádro po T1 přeceněné celou pozicí (OPRAVENO A OTESTOVÁNO ve větvi auditu)
- **Hypotéza:** živá křivka účtu desku počítá otevřené pozice jinak než přehled pozic.
- **Zjištění:** potvrzená chyba. `paper_equity` počítá otevřenou pozici jádra jako `(now − entry)/risk` na **celou**
  pozici (`scanner/equity.py:25-29`). Po T1 je ale polovina vybraná na T1 a do `closed` se zapíše až při úplném
  uzavření (`scanner/scan.py:660-681`). `positions_export.core` to dělá správně: `split × rt0 + (1 − split) × r_move`
  (`positions_export.py:62-64`). Rozdíl je `split × (r_move − rt0) × 50 $`.
- **Důkazy:** v období equity logu bylo 9 pozic s T1 (`research/outcomes.jsonl`, např. SOL 1d+mtf +12,376 R a
  +13,421 R, LINK 1d+mtf +8,787 R). Odhad z denních závěrů (`t1_error.py` → `t1_error.csv`): chyba v
  `research/equity_log.jsonl` dosahovala **až +250 USD** (15. 12. 2026, ≈ 2 % účtu, ≈ 10 % části „core“), většinou
  nadhodnocení. Po uzavření se sama srovná, protože uzavřené R jsou správné.
- **Závažnost:** střední (zobrazení živé křivky a propadu v Agentáriu; na signály ani riziko nemá vliv).
- **Změna (minimální diff):**
```diff
--- a/scanner/equity.py
+++ b/scanner/equity.py
@@ -26,7 +26,13 @@
         s, now = p["setup"], px(p["symbol"])
         risk = abs(s["entry"] - s["stop"])
         if now and risk:
-            core_open += (1 if s["direction"] == "long" else -1) * (now - s["entry"]) / risk
+            sg = 1 if s["direction"] == "long" else -1
+            r_move = sg * (now - s["entry"]) / risk
+            tg = s.get("targets") or []
+            if p.get("t1_notified") and tg:                  # po T1 je část pozice už vybraná na T1 (jako scan.simulate)
+                split = float({**(cfg.get("exit") or {}), **(p.get("exit") or {})}.get("split", 0.5))
+                r_move = split * sg * (float(tg[0]) - s["entry"]) / risk + (1 - split) * r_move
+            core_open += r_move
```
- **Regresní test** (přidat do `tests/test_equity.py`):
```python
def test_core_open_after_t1_counts_only_remainder(tmp_path):
    """Regrese (audit 25. 12. 2026): po T1 je polovina pozice vybraná na T1 – přecenit jen zbytek (jako positions_export)."""
    st = State(tmp_path / "s.json")
    st.data["open"] = [{"symbol": "BTC/USDT", "t1_notified": True,
                        "setup": {"direction": "long", "entry": 100.0, "stop": 96.0, "targets": [108.0, 116.0]}}]
    cfg = {**CFG, "exit": {"split": 0.5}}
    eq, parts = equity.paper_equity(cfg, st, {"BTC/USDT": (112.0, "")})
    # T1 = +2 R na polovině, zbytek +3 R → 0,5 × 2 + 0,5 × 3 = 2,5 R × 50 USD (dřív 3 R × 50 = 150)
    assert parts["core"] == 125.0
    from scanner import positions_export as pe
    row = pe.core(cfg, st, {"BTC/USDT": (112.0, "")}, 50.0)[0]
    assert row["usd_now"] == parts["core"]                     # stejné číslo jako přehled pozic v Agentownu
```
- **Ověření (kopie `repo_copy/`):** s opravou `pytest tests/test_equity.py tests/test_positions_export.py` → 8 passed.
  Na **původním** `equity.py` nový test selže (`1 failed, 4 passed`), takže test chybu zachytí. Celá sada s opravou a
  charakterizačními testy: `pytest tests -q` → **229 passed**.
- **Poznámka:** oprava nemění historii `equity_log.jsonl`. Původní řádky se mají ponechat, a pokud bude potřeba, přepočet
  zapsat do nového sloupce, aby zůstala auditní stopa. V repu jsem nic neměnil.
- **Nejistoty:** velikost chyby je odhad z denních závěrů. Okamžik T1 je určený podle závěrů, ne podle Low/High.

## B3 – Čísla v `research/positions.json`
- **Zjištění:** bez chyby. `usd_* = r_* × risk_usd`, kde `risk_usd = 10 000 × 0,5 % = 50` (`positions_export.py:34-38,
  170`). Jádro AVAX: (5,969 − 6,015)/0,26953 = −0,171 R → −8,55 $ ✓. Pyramida AVAX −0,644 R → −32,2 $, −1,421 R →
  −71,05 $ ✓ (P7). Laboratoř XRP 3,43 R × 50 = 171,5 $ ✓ (v zadání je 3,335/166,75 ze starší verze souboru, logika je
  stejná). **R bez stopu:** u výstupu `opp` je R nominálních 2 ATR v době signálu (`scanner/lab_paper.py:406`,
  `strategy_atlas.simulate`: `risk = 2.0 * a`). `r_loss` je správně `None` a v poznámce stojí „bez pevného stopu“
  (`positions_export.py:125, 135`).
- **Rozhodnutí:** ponechat (B6 o významu R).

## B4 – Papírový účet desku sčítá překrývající se experimenty
- **Zjištění:** `equity.paper_equity` sčítá do jednoho účtu 10 000 USD jádro denní, jádro +mtf (stejný signál z nižšího
  TF), Pyramidu (stejný signál) a ensemble (50 % kapitálu). Na jedné příležitosti SOL short 29. 10. je to 2,294 + 12,376 +
  3,811 = 18,5 R ≈ 924 USD. Na stejný signál tak účet riskuje až 1 + 1 + ~1,5–3 R. Pozice jádra mají `cash_only`, Pyramida
  a ensemble se do toho nezapočítávají.
- **Dopad:** hodnota „paper“ v Agentáriu (12 306,84 USD k 25. 12.) neodpovídá žádné jedné strategii ani reálně
  proveditelnému účtu.
- **Rozhodnutí:** METODICKÁ SLABINA. Návrh: v equity logu vést části zvlášť (už jsou v `parts`) a „paper“ popsat jako součet
  experimentů, případně core a mtf rozdělit na dvě části.

## B5 – Srovnatelnost exekuce a nákladů
- **Zjištění:** uvnitř Pyramidy a jádra je to srovnatelné: test i papír mají 0,15 % na stranu a vstup na zavření signální
  svíčky (P4). Mezi čtvrtěmi ne: laboratoř vstupuje na otevření další svíčky, stop se při mezeře plní na otevření a
  náklady jsou 0,05 % na stranu (MEXC futures, `strategy_atlas.py:57-58`). Ensemble má 0,15 % z obratu. Funding se
  nepočítá nikde (P12).
- **Dopad:** výsledky Laboratoře a jádra/Pyramidy v Agentownu nejsou ve stejné měně podmínek (náklady 3× nižší, plnění
  přísnější).
- **Rozhodnutí:** METODICKÁ SLABINA. Návrh: v `city_accounts.json` ke každému účtu zapsat `cost_pct_side` a
  `entry_rule`.

## B6 – Laboratoř bez stopu: význam 1 R
- **Zjištění:** účty laboratoře v `city_accounts` riskují „1 % na R“ (`city_accounts.py:203`
  `r = (gg − 2·cost)/rf`). U výstupů bez stopu (`opp`) je ale R jen nominálních 2 ATR a ztráta jednoho obchodu není
  omezená. „Velikost pozice se řídí stopem (riziko 1 %)“ (`city_accounts.py:9`) u nich neplatí.
- **Rozhodnutí:** METODICKÁ SLABINA, nízká. Návrh: u takových účtů vykázat nejhorší obchod v R a popisek „R = 2 ATR,
  bez stopu“.

## B7 – Dvě hodnoty r_now u Pyramidy
- **Zjištění:** `state.pyramid.open[].r_now` počítá `simulate` po nákladech k poslednímu dennímu zavření
  (`scanner/pyramid.py:125`) a používá ho `equity.py:32`. `positions_export.pyramid` počítá r_now bez nákladů k aktuální
  ceně (`positions_export.py:101`). Je to zdokumentované v `note`.
- **Rozhodnutí:** NÍZKÁ PRIORITA – PONECHÁNO.

---

## Co nebylo možné ověřit (potřebná data)
1. Skutečné OHLC (`scanner/cache/eval_crypto_*_1d_3650d.csv`) pro přesný seznam 756 obchodů, ΣR, propad s přeceněním,
   expozici a četnost P5/P6. Stačí spustit `python3 indep.py` s funkcí `frame()` přepnutou na cache (kód je připravený
   k úpravě na jednom místě).
2. 1H svíčky OKX (cache laboratoře) k rozhodnutí pořadí ve svíčce (P5).
3. Svíčky Krakenu od 27. 10. 2026 pro přehrání papíru proti testu (P11).

## Poznámky k ověření
- Všechny skripty se spouštějí z této složky: `python3 indep.py`, `python3 repo_on_approx.py`, `python3 variants.py`,
  `python3 decompose_repo.py`, `python3 t1_error.py`. Repo se jen importuje a čte.
- Existující testy v originálu (na kopii): `tests/test_pyramid.py tests/test_city_accounts.py tests/test_equity.py
  tests/test_positions_export.py tests/test_ensemble.py` → 20 passed (před opravou), 23 passed (s opravou a 2 novými
  charakterizačními testy). Celá sada s opravou → 229 passed.
- Žádné soubory v `/home/claude/trading-team` se neměnily.
