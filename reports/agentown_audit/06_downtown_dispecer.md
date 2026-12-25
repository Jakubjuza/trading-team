# Audit Downtownu a Dispečera fází (25. 12. 2026)

> Poznámka (25. 12. 2026): detailní záznam auditu, souhrn je v `reports/agentown_audit.md`. Opravy označené „OPRAVENO A OTESTOVÁNO“ jsou zapsané ve větvi `claude/agentown-audit-2026-12-25` (do `main` až po schválení). Cesty do `/tmp/…/scratchpad` odkazují na ověřovací skripty dočasného prostředí auditu – v repozitáři nejsou.


Rozsah: `research/downtown.py`, `research/downtown_dispatch.py`, `research/downtown_kronos.py`, `research/downtown.json`,
`research/downtown_kronos.csv.gz`, `research/experiments/downtown_regimes.py`, `research/experiments/downtown_data.py`,
`reports/downtown*.md`, `.github/workflows/downtown*.yml`, `tests/test_downtown.py`, `.claude/agents/downtown-dispatcher.md`,
stránka Agentownu (`index.html`, `buildDowntown`, `DT_SNAPSHOT`). Větev `claude/agentown-audit-2026-12-25`.
V repozitáři jsem nic neměnil. Opravy jsem ověřil na kopii (`…/audit/downtown/repo`).

**Jak jsem to ověřoval.** Svíčky OKX z výzkumné větve `origin/claude/downtown-regimes:data_dt/` (1h a 15m, 2022-10-01 až
2026-11-07 18:00 UTC, bez duplicit a bez děr) jsem rozbalil do `…/audit/downtown/data/`. Produkční Dispečer jsem na nich spustil
offline se `now = 2026-11-07 19:00 UTC` a **přesně jsem zreprodukoval** čísla z `reports/downtown_regimes.md`:
vloženo 2 000, hodnota 10 279,8, trezor 9 619,7, čistě +8 279,8, max. propad −61,8 %, roky 2023 +345 %, 2024 +133,9 %, 2025 −12,3 %.
Skripty: `run_disp.py`, `analyze.py`, `dd_bench.py`, `variants.py`, `bench_vault.py`, `partial.py`. Diff oprav: `fix.diff`.

Prefix cest: `/tmp/claude-0/-home-claude-trading-team/e21b0869-17e9-57f4-8be6-ff983d6f5d02/scratchpad/audit/downtown/` (dále `…/audit/downtown/`).

Downtown je experiment. Ztráty jednotlivých strategií (např. Scalper −99,9 %) samy o sobě chybou nejsou a jako chyby je nehodnotím.

---

## Přehled

| # | Oblast | Stav | Závažnost |
|---|---|---|---|
| DT-01 | Cache svíček ukládá rozběhnutou svíčku natrvalo | OPRAVENO A OTESTOVÁNO (ve větvi auditu) | vysoká |
| DT-02 | Max. propad nezapočítá samotný bankrot | OPRAVENO A OTESTOVÁNO (ve větvi auditu) | střední–nízká |
| DT-03 | Obchody Dispečera přepočtené na hodnotu včetně trezoru | OPRAVENO A OTESTOVÁNO (ve větvi auditu) | nízká–střední |
| DT-04 | Walk-forward Dispečera není out-of-sample vůči jeho návrhu | METODICKÁ SLABINA | vysoká |
| DT-05 | Trezor schovává riziko obchodního účtu (propad, roky) | METODICKÁ SLABINA | střední–vysoká |
| DT-06 | Fáze trhu bez pohledu do budoucnosti | OVĚŘENO – BEZ CHYBY (+ drobná nepřesnost v dokumentaci) | – |
| DT-07 | Učení jen z ukončených minulých obchodů | OVĚŘENO – BEZ CHYBY | – |
| DT-08 | Mechanika páky, likvidace, poplatků, skluzu a fundingu | OVĚŘENO – BEZ CHYBY (zjednodušení viz DT-09) | – |
| DT-09 | Realističnost fundingu, mark price a likvidační ceny | VYŽADUJE DALŠÍ DATA | střední |
| DT-10 | Vklady po bankrotu, čistý výsledek a procenta | OVĚŘENO – BEZ CHYBY | – |
| DT-11 | Srovnatelnost benchmarku „BTC ×3, jen drž“ | METODICKÁ SLABINA | nízká–střední |
| DT-12 | Souběžné pozice dvou strategií v Dispečeru | NÍZKÁ PRIORITA – PONECHÁNO | nízká |
| DT-13 | Časové značky křivky (close zapsaný na čas open) | NÍZKÁ PRIORITA – PONECHÁNO | nízká |
| DT-14 | Živý papír rot_w3/squeeze10 začíná před jejich vznikem | CHYBA POTVRZENA | nízká |
| DT-15 | Živý papír se pokaždé počítá znovu (chybí deník) | METODICKÁ SLABINA | střední |
| DT-16 | Výběr mincí podle dnešních přeživších | METODICKÁ SLABINA | nízká–střední |
| DT-17 | Čísla citlivosti z výzkumu nejdou z repozitáře zopakovat | METODICKÁ SLABINA | nízká–střední |
| DT-18 | Kolekce `downtown` v Agentownu stojí od 6. 11. 2026 | CHYBA POTVRZENA (proces, neopraveno) | vysoká |

### Pět nejdůležitějších problémů podle skutečného dopadu

1. **DT-04**: Výsledek Dispečera +8 146 USDT nepochází z testu mimo vzorek. Fáze, prahy, trezor i výběr strategií vznikly
   18 minut po stažení dat za celé testované období. Jediný opravdu nezávislý úsek je živý papír od 8. 11. 2026
   (1 obchod, −202 USDT).
2. **DT-01**: Od 6. 11. 2026 se při každém běhu workflow zamrazí v cache rozběhnutá hodinová a 15minutová svíčka.
   Data živého papíru všech účtů Downtownu (a vstupy modelu Kronos) jsou proto částečně neúplná.
3. **DT-18**: Agentown ukazuje Downtown k 6. 11. 2026: 8 účtů místo 11, bez Dispečera a bez živých obchodů.
   Přenos dat neexistuje, i když komentář ve workflow tvrdí opak.
4. **DT-05**: Uváděný max. propad −61,8 % se měří na hodnotě včetně uzamčeného trezoru. Obchodní účet Dispečera spadl
   o −98,8 % a 14. 11. 2025 zbankrotoval. Od posledního odvodu do trezoru (2. 12. 2024) prodělal −3 314 USDT.
5. **DT-09**: Funding je stále stejný (0,01 % za 8 h) a likvidace se počítá ze spotové ceny. V býčích fázích, kde jsou
   hybnostní longy zapnuté, byl skutečný funding zpravidla vyšší, takže výsledky jsou pravděpodobně přikrášlené.
   Bez historických dat o fundingu to nejde vyčíslit.

---

## DT-01 – Rozběhnutá svíčka zůstává v cache natrvalo

- **Hypotéza:** Při dopočítávání cache se uloží i právě běžící (neuzavřená) svíčka a už se nikdy neopraví.
- **Zjištění:** Potvrzeno. `fetch()` uloží vše, co OKX vrátí, a to včetně běžící svíčky. Při dalším běhu začne stahovat až
  od `poslední index + krok`, takže neúplná svíčka zůstane v cache napořád. `resample()` sice při výpočtu vyřadí jen svíčku,
  která ještě běží *teď*, ale svíčka zamrazená při dřívějším běhu je mezitím „uzavřená“ a projde.
- **Důkazy:**
  - `research/downtown.py:104-107`: `since = int(old.index[-1].timestamp() * 1000) + step`. Na `:131-137` se uloží všechny
    řádky bez kontroly uzavření. Cache přežívá mezi běhy (`.github/workflows/downtown.yml:33-37`, `restore-keys: downtown-data-`).
  - Data z cache Actions (`data_dt/BTC_1h.csv.gz`, 7. 11. 2026): svíčka **2026-11-07 06:00 má objem 1,154 BTC a rozpětí 0,000 %**,
    tedy 0,007× medián okolí. Je *identická* s 15minutovou svíčkou 06:00 (O 76034,6 / H 76034,6 / L 76034,5 / C 76034,5,
    objem 1,154271), kterou workflow zachytilo pár sekund po jejím otevření (commit `9050c808` v 06:12:57). Stejná anomálie
    je ve stejné hodině u ETH (0,012×), DOGE (0,010×), SOL a LINK (0,06×). Svíčka 14:00 (commit `60dfb4bd` v 14:53) má objem
    0,17–0,33× mediánu.
  - Stejný vzor je mimo rozsah tohoto auditu i v `research/city_accounts.py:171`. Předávám k samostatné kontrole.
- **Závažnost:** vysoká pro živý papír.
- **Dopad:** Workflow běží každé 4 h (`cron 11 */4`) a navíc při pushi. Při každém běhu se u každé mince zamrazí jedna
  běžící hodinová svíčka (zhruba každá 4. hodinová svíčka od 6. 11. 2026) a jedna 15minutová. Chybí v nich high/low (stopy,
  cíle a likvidace se neprověří), close je špatně a do 4h a 1d svíček z nich jdou chybné hodnoty. Postižené je **všech 11 účtů
  živého papíru** (od 7. a 8. 11.), vstupy modelu Kronos (`downtown_kronos.py:41` volá stejný `D.fetch`) a případně
  i denní close BTC pro fáze Dispečera. Zpětný test před 6. 11. 2026 zasažený není, protože historie se stahovala celá.
- **Rozhodnutí:** opravit.
- **Změna (na kopii, `fix.diff`):** do cache se ukládají jen uzavřené svíčky
  (`new = new[new["t"] + step <= end]`, `research/downtown.py` za řádkem 131). K tomu jednorázově nový klíč cache
  `downtown-data-v2-` v `.github/workflows/downtown.yml`, aby se stávající poškozená cache stáhla znovu.
- **Ověření:** `test_fetch_never_caches_unclosed_candle` (falešné `ccxt` vrací běžící svíčku). Na původním kódu selže
  (`06:00 != 05:00`), na opraveném projde. `tests/test_downtown.py` na kopii: 12/12. Celá sada `tests/` na kopii: 229 passed.
- **Nejistoty:** Kolik svíček je v aktuální cache Actions poškozených, nevím, k cache nemám přístup. Po nasazení je potřeba
  porovnat živé výsledky s posledním snímkem `research/downtown.json` (commit z 2026-12-25 05:49 UTC) a rozdíl zapsat do
  reportu. Nový klíč znamená jednorázové stažení cca 7 000 dávek; časový limit 60 min by měl stačit, ale ověřené to nemám.
  Výzkumné workflow `downtown-research.yml` dál obnovuje starý prefix (týká se jen výzkumné větve).

## DT-02 – Max. propad nezapočítá samotný bankrot

- **Hypotéza:** Propad „v rámci jednoho života účtu“ vynechává právě ten pád, který účet zabil.
- **Zjištění:** Potvrzeno. Na svíčce s bankrotem se do křivky zapíše hodnota až *po* vkladu 1 000 USDT a tato svíčka už
  patří do nového života. Pád na méně než 100 USDT se tak v max. propadu neobjeví.
- **Důkazy:** `research/downtown.py:381-383` (život = `cumsum(dep.diff() > 0)`). Na datech do 7. 11. (`dd_bench.py`) vychází
  hlášený / správný propad: Kronos −93,1 / −100 %, Lovec propadů −96,8 / −100 %, Týdenní hybnost −98,7 / −100 %,
  Rotace −99,8 / −100 %, Průraz −99,6 / −100 %, Scalper −93,8 / −94,2 %. Bez bankrotu (BTC ×3, Martingale) se nic nemění.
- **Závažnost:** střední–nízká. Počet bankrotů se zobrazuje zvlášť, ale číslo „Max. propad“ je u účtů s bankrotem podhodnocené.
- **Rozhodnutí:** opravit.
- **Změna:** na svíčce s vkladem se započítá i hodnota těsně před vkladem (`val − vklad`) vůči vrcholu starého života.
- **Ověření:** `test_max_drawdown_includes_the_wipe_itself`. Na původním kódu dává 0,0 %, na opraveném ≤ −95 %.
- **Nejistoty:** žádné. U Dispečera se hlášené −61,8 % nezmění, protože bankrot nastal při plném trezoru (viz DT-05).

## DT-03 – Obchody Dispečera přepočtené na hodnotu včetně trezoru

- **Hypotéza:** Zisk a ztráta obchodu se škálují na celkovou hodnotu včetně trezoru, se kterým se ale neobchoduje.
- **Zjištění:** Potvrzeno. `base_disp = cv["val"]`, přičemž `val = E + trezor`.
- **Důkazy:** `research/downtown_dispatch.py:161,171-172`. V produkčním `research/downtown.json` (25. 12.) má Dispečer
  `best_trade = 15 146,79 USDT`, přestože jeho **celková hodnota nikdy nepřesáhla 12 903** a obchodní účet 7 235.
  Takový obchod je nemožný.
- **Závažnost:** nízká–střední. Týká se jen zobrazení: `last_trades`, nejlepší/nejhorší obchod, pás „Forma“ a Kronika
  v Agentownu. Křivka, čistý výsledek ani win rate se nemění.
- **Změna:** `dispatch_run` si u každé hodiny pamatuje i obchodní účet (`trading`) a obchody škáluje na něj.
- **Ověření:** `test_dispatch_trade_pnl_excludes_vault`. Na původním kódu dává zisk 1 340,55 při povoleném maximu ≈ 1 076,
  na opraveném projde. Na datech do 7. 11. vychází nejlepší obchod 15 146,79 → 2 535,20 a nejhorší −4 055,00 → −2 353,24.
  Ostatní čísla jsou stejná.

## DT-04 – Walk-forward Dispečera není out-of-sample vůči jeho návrhu

- **Hypotéza:** Pravidla Dispečera vznikla až po prohlédnutí výsledků období, na kterém se pak „walk-forward“ hlásí.
- **Zjištění:** Potvrzeno chronologií. Mechanika učení je sice poctivá (DT-07), ale **návrh pravidel viděl celé testované
  období**. Hlášený výsledek je proto ve vzorku.
- **Důkazy (git):**
  - 2026-11-06 21:16 `d9a30783`: Downtown se 7 strategiemi a zpětným testem od 2023-01-01 (výsledky byly vidět hned).
    22:51 `db2526df`: Kronos.
  - 2026-11-07 18:58 `d644e4f1`: workflow ke stažení dat. 19:17 `dc3a1c23`: data do 2026-11-07 18:00. **19:35 `7bd099ff`**
    (výzkumná větev) a `50c206c6` (main): *v jednom commitu* výzkumný skript, report s výsledky, Dispečer, 2 nové strategie,
    agent i testy. Starší verze pravidel neexistuje, takže tvrzení „t ≥ 1 stanoveno PŘED během“
    (`reports/downtown_regimes.md` §4) z historie ověřit nejde.
  - Pravidla jsou od té doby zmrazená. Na `downtown_dispatch.py` jsou jen 2 commity a druhý (`e98c9080`) je jen `pd.to_numeric`.
  - Trezor 50 % byl odvozen z pozorování, že „v roce 2025 většinu vrátila“ (`downtown_regimes.md` §3 bod 4), tedy z výsledku
    stejného období. Zkoušené varianty: 8/4 fáze, t ≥ 1 / 2 / 0,5, n ≥ 8, trezor, páka 2–3×, 14 strategií.
  - Testované období 2023-07-01 až 2026-11-07 se celé překrývá s daty, ze kterých návrh vznikl.
- **Citlivost na stejných datech (`variants.py`):** t ≥ 1 vychází +8 280, t ≥ 1,5 +3 621, t ≥ 2 −164. Bez trezoru +649
  (propad −99,2 %), trezor 25 % +12 810, trezor 75 % +7 070. ER 0,20 +3 862 (3 bankroty), ER 0,30 +6 701. min_n 20 +8 211.
  Bez dodatečně přidaných rot_w3/squeeze10 +10 447 (jejich přidání tedy výsledek *nevytvořilo*).
  Až 80 buněk (10 strategií × 8 fází) se každý měsíc prověřuje proti t ≥ 1 (jednostranně p ≈ 0,16), takže při nulové výhodě
  by průchod čekal zhruba ve 13 buňkách.
- **Co se stalo po návrhu:** Od posledního odvodu do trezoru (2. 12. 2024) prodělal obchodní účet −3 314 USDT včetně jednoho
  bankrotu. Celý zisk vznikl mezi 2023 Q4 a 2024. Živý papír od 8. 11. 2026: 1 obchod, 798 USDT (−20 %).
- **Závažnost:** vysoká pro důvěryhodnost čísla, které se v Agentownu a reportech ukazuje jako výsledek „agenta“.
- **Rozhodnutí:** neměnit pravidla, ale změnit, jak se výsledek prezentuje.
- **Navržená změna (dokumentace, nepotřebuje nový kód):** v `reports/downtown_dispatch.md` a na kartě Dispečera uvádět
  „zpětný test ve vzorku (pravidla navržená 7. 11. 2026 na datech 2023–2026)“. Za nezávislý brát jen živý papír od
  2026-11-08. Předem zapsat kritérium hodnocení, např. po ≥ 20 živých obchodech nebo 6 měsících porovnat s benchmarkem
  BTC ×3 se stejným trezorem (DT-11), a to podle čistého výsledku i propadu obchodního účtu.
- **Nejistoty:** Jestli autor varianty zkoušel ještě před zápisem t ≥ 1, se z gitu zjistit nedá.

## DT-05 – Trezor schovává riziko obchodního účtu

- **Hypotéza:** Propad a roční výnosy se počítají z hodnoty včetně trezoru, a tím skrývají riziko obchodované části.
- **Zjištění:** Účetnictví je konzistentní: hodnota = E + trezor, čistě = hodnota − vloženo, trezor se neobchoduje.
  Ukazatele rizika se ale měří na celku, a ten od 12/2024 tvoří z 94 % nehybný trezor.
- **Důkazy (`analyze.py`, `disp_E_V.csv`):** 11 odvodů do trezoru mezi 2023-12-06 a 2024-12-02 (trezor 9 619,7).
  Vrchol obchodního účtu 7 235 (2023-12-24). **Propad obchodního účtu −98,8 %, bankrot 2025-11-14 20:00 (E = 86,5)**, přestože
  v trezoru bylo 9 620, a přesto se počítá nový vklad 1 000. Propad celku −61,8 %. Rok 2025 −12,3 % odpovídá obchodnímu účtu
  790 → 86 → (+1 000) → 383, procento je ale vztažené k 11 410 včetně trezoru. Kód: `downtown_dispatch.py:146-161`,
  `summary()` přes `D.summarize` (`downtown.py:381-399`). Stránka pole `vault` nečte (`index.html`, `buildDowntown`,
  ~ř. 4270-4301), takže na kartě rozdělení na trezor a obchodní účet není vidět.
- **Závažnost:** střední–vysoká, protože −61,8 % působí jako přijatelné riziko a skutečnost je bankrot.
- **Rozhodnutí:** nechat účetnictví, doplnit transparentnost.
- **Navržená změna:** do `backtest` a `live` Dispečera přidat `trading_max_dd_pct` a `trading_years` (z nového sloupce
  `trading` z DT-03) a na kartě ukázat „z toho trezor X“.
- **Nejistoty:** žádné.

## DT-06 – Fáze trhu bez pohledu do budoucnosti

- **Hypotéza:** SMA200, ER30 nebo medián volatility používají celý vzorek nebo stejný den.
- **Zjištění:** Ne. Všechno jsou klouzavé výpočty (`rolling(200)`, `rolling(30)`, `rolling(365, min_periods=120).median()`)
  jen z uzavřených dnů. Fáze dne D vychází z close dne D−1 (`shift(1)`). Brána se ptá na fázi v čase rozhodnutí (svíčka j)
  a vstupuje se na open svíčky j+1. Denní data se k 1h/4h/1d svíčkám přiřazují přes `floor("1D")`, takže hodinová svíčka
  23:00 dne D použije fázi z D−1: zpožděné, ale bez úniku informací.
- **Důkazy:** `downtown_dispatch.py:47-66, 115-119`, `downtown.py:308-324`. Test `test_dispatch_phase_uses_previous_day_only`
  prochází.
- **Drobná nepřesnost v dokumentaci:** SMA200 z `WARMUP = 2022-10-01` existuje až od **2023-04-19**. Učí se tedy jen
  z obchodů mezi 19. 4. a 30. 6. 2023, ne z „prvního půlroku“, a plán na červenec 2023 je prázdný (`analyze.py`).
  Zbytek fungování to neovlivňuje.
- **Stav:** OVĚŘENO – BEZ CHYBY.

## DT-07 – Učení jen z ukončených minulých obchodů

- **Hypotéza:** Statistiky fází používají obchody, které skončily až po začátku měsíce, nebo backtest viděl budoucnost.
- **Zjištění:** Ne. `make_plan` bere jen `tr["t"] < m`, kde `t` je čas otevření svíčky výstupu, takže obchod skončil nejpozději
  v `m`. Obchody pocházejí z běhu bez páky (`lev=1`) s pevnými pravidly bez fitovaných parametrů, takže z budoucnosti nic
  nepřebírají (fázi dostávají podle dne vstupu). U „jen drž“ je obchod jeden den, close→close, `t = den + 1`.
- **Důkazy:** `downtown_dispatch.py:75-112`, test `test_dispatch_plan_learns_only_from_closed_trades`.
- **Poznámka:** Obchody bez páky se liší od obchodů s pákou (bez likvidací a bankrotů se sled vstupů může rozejít). Je to
  záměr: učí se edge pravidla, ne pákový výsledek.
- **Stav:** OVĚŘENO – BEZ CHYBY. Problém je v návrhu (DT-04), ne v mechanice.

## DT-08 – Páka, marže, likvidace, poplatky, skluz, funding (mechanika)

- **Zjištění:** Izolovaná marže, celý účet jako marže (Martingale 1/64 a víc).
  Likvidační cena = vstup × (1 ∓ (1/páka − 0,5 %)) (`downtown.py:255,306`).
  Likvidace se kontroluje na **intrabar low/high** i při gapu na open (`:340`). Když leží stop před likvidací, má přednost stop.
  Při stopu i cíli v jedné svíčce se bere horší případ (stop).
  Gap přes stop se vyplní na open se skluzem.
  Poplatek 0,05 % z nominálu při vstupu i výstupu, skluz 0,03 % na stranu. Funding 0,01 % za 8 h se rozpočítává na každou
  svíčku z nominálu při vstupu, longy platí, shorty dostávají (`:256,336`).
  Ztráta je omezená na marži (`:266`).
  Trailing stop se posouvá podle close a platí až od další svíčky, ATR je z předchozí svíčky (`:300`). Signály `break25`,
  `ko50`, `squeeze10` a `dip15` mají správný `shift(1)`.
  Kronos: předpověď indexovaná svíčkou t používá jen data do jejího close (`downtown_kronos.py:61-66`) a vstupuje se na open t+1.
- **Ověření:** existující testy (likvidace/vklad, stop před likvidací, gap přes likvidaci, Kronos) procházejí.
- **Stav:** OVĚŘENO – BEZ CHYBY. Zjednodušení, která výsledek posouvají, jsou v DT-09.

## DT-09 – Realističnost fundingu, mark price a likvidační ceny

- **Hypotéza:** Pevný funding a spotové ceny výsledky zkreslují.
- **Zjištění:** Pravděpodobné, ale bez dat nejde vyčíslit. (a) Funding je pevně 0,01 % za 8 h. Hybnostní longy (rot5 ×5,
  rot_w3 ×3, hodl3 ×3), které Dispečer zapíná v býčích fázích, by při vyšším reálném fundingu platily víc.
  (b) Likvidace se spouští na spotových high/low z OKX, ne na mark price perpetuálu. (c) Likvidační cena se neposouvá
  o naakumulovaný funding ani o vstupní poplatek. U „jen drž“ od 2023 by naakumulovaný funding (≈ 0,03 % nominálu denně)
  za ~3 roky převýšil počáteční marži. (d) Skluz je stejný bez ohledu na velikost pozice (vrchol Rotace 314 458 USDT × 5)
  a udržovací marže 0,5 % je bez pásem.
- **Důkazy:** `downtown.py:64-65, 255-256, 306, 336`.
- **Závažnost:** střední. Směr zkreslení u longů v býčím trhu: výsledky jsou spíš přikrášlené.
- **Rozhodnutí:** zkoumat dál, pravidla neměnit.
- **Jak získat důkazy:** historii funding rate a mark price z OKX pro 8 perpetuálů (Actions na výzkumné větvi, stejně jako
  `downtown_data.py`). Přepočítat jako samostatný experiment v `research/experiments/` a porovnat s dnešními čísly.

## DT-10 – Vklady po bankrotu, čistý výsledek a procenta

- **Zjištění:** Při účtu pod 100 USDT se zbytek ponechá a přidá se 1 000 (`downtown.py:212-217`). `net = hodnota − vloženo
  celkem`, `net_pct = net / vloženo celkem` (`:406-408`). Roční a měsíční výsledky: změna (hodnota − vklady) / (hodnota na
  začátku + vklady v období) (`:388-395`), takže nikdy pod −100 %. Ověřeno na reprodukci (2 000 → 10 279,8, net_pct 414 %).
- **Poznámka:** Dispečer vloží nový 1 000, i když má v trezoru 9 620 (DT-05). Účetně je to v pořádku, jen to nepůsobí
  přirozeně.
- **Stav:** OVĚŘENO – BEZ CHYBY.

## DT-11 – Srovnatelnost benchmarku „BTC ×3, jen drž“

- **Zjištění:** Benchmark používá stejný engine, náklady i likvidační pravidla. Neodpovídá ale (a) začátek: v `downtown.md`
  od 2023-01-01, Dispečer od 2023-07-01, a v `downtown_dispatch.md` benchmark chybí úplně. (b) Trezor: v `D.run` se odvádí
  jen bez otevřené pozice (`downtown.py:357`), takže „jen drž“ trezor použít nemůže. (c) Nominál je pevný od vstupu, takže
  „3×“ s růstem ceny klesá: nejde o konstantní páku.
- **Srovnatelná čísla (do 7. 11. 2026, `dd_bench.py`, `bench_vault.py`):** BTC ×3 od 2023-07-01: +3 359 (propad −71,3 %).
  BTC ×3 se stejným trezorem 50 % přes `dispatch_run`: +3 223 (propad −63,7 %). BTC 1×: účet 2 120 (propad −59 %).
  Dispečer: +8 280. Výzkumný report uvádí +3 351, odchylka je jen v datu konce.
- **Navržená změna:** do `downtown_dispatch.md` přidat řádek s benchmarkem BTC ×3 + trezor od stejného data.
- **Stav:** METODICKÁ SLABINA.

## DT-12 – Souběžné pozice v Dispečeru

- **Zjištění:** Docstring tvrdí „brány se nepřekrývají“ (`downtown_dispatch.py:124`). Obchod ale „doběhne“ i po přepnutí
  strategie, takže se dvě pozice s plnou marží občas překrývají. Výnosy se sčítají a krátce tak vzniká 200% expozice:
  **40 z 10 001 hodin** s pozicí (rot_w3+hodl3 20 h, rot5+rot_w3 20 h; `analyze.py`).
- **Stav:** NÍZKÁ PRIORITA – PONECHÁNO. Doporučuji jen opravit docstring.

## DT-13 – Časové značky křivky

- **Zjištění:** Hodnota na close svíčky se zapisuje s časem jejího open (`downtown.py:370`). V hodinové křivce Dispečera
  (`ffill`) se tak výnos 4h nebo 1d svíčky připíše už na její začátek a u rot_w3 je křivka posunutá o den. Do rozhodování
  to neprosakuje, protože brány na křivce nezávisí. Odvod do trezoru se ale vyhodnocuje z ocenění otevřené pozice a bez
  poplatku za faktické zmenšení pozice.
- **Stav:** NÍZKÁ PRIORITA – PONECHÁNO.

## DT-14 – Živý papír rot_w3/squeeze10 začíná před jejich vznikem

- **Zjištění:** `LIVE_START = 2026-11-07` (00:00) platí i pro dvě strategie přidané 2026-11-07 19:35 (`50c206c6`).
  Squeeze má v „živém“ papíru 2 obchody otevřené v 09:00 a 13:00 téhož dne, tedy dřív, než strategie existovala
  (přepočet na `data_dt`).
- **Závažnost:** nízká (2 z 31 živých obchodů).
- **Navržená změna:** volitelné `live_start` u strategie (`"2026-11-08"` pro rot_w3 a squeeze10) v `STRATS` a v `main()`.
  Mění to zaznamenané živé výsledky, takže nasazení jen se souhlasem uživatele a s poznámkou v reportu.
- **Stav:** CHYBA POTVRZENA (neopraveno, mění to živou historii).

## DT-15 – Živý papír se pokaždé počítá znovu

- **Zjištění:** „Živý papír“ je zpětný test od pevného data, který se každé 4 h přepočítá z nově stažených dat
  (`downtown.py:487-491`). Neexistuje deník rozhodnutí, který by se jen doplňoval. Každá změna kódu nebo dat (včetně oprav
  DT-01 až DT-03) tak živou historii zpětně přepíše. Jedinou auditní stopou jsou snímky `research/downtown.json` v gitu
  (120 commitů).
- **Navržení:** k `downtown.json` ukládat i `research/downtown_live_log.jsonl`, kam se jen připisují nové uzavřené obchody
  (id, čas, cena, pnl, verze kódu). Rozdíl mezi deníkem a přepočtem pak ukáže, co se změnilo.
- **Stav:** METODICKÁ SLABINA.

## DT-16 – Výběr mincí podle dnešních přeživších

- **Zjištění:** 8 mincí (BTC, ETH, SOL, XRP, ADA, LINK, AVAX, DOGE) bylo vybráno v 11/2026. Rotace hybnosti mezi mincemi,
  které přežily, je zkreslená ve svůj prospěch (`downtown.py:59`).
- **Jak získat důkazy:** univerzum top-N podle objemu k danému dni (point-in-time) a přepočet rot5/rot_w3 jako experiment.
- **Stav:** METODICKÁ SLABINA (nízká–střední).

## DT-17 – Čísla citlivosti z výzkumu nejdou zopakovat

- **Zjištění:** `research/experiments/downtown_regimes.py` počítá jen jednotlivé strategie s bránou. Dispečera na jednom účtu,
  varianty trezoru ani páky nemá. Čísla v `downtown_regimes.md` (+13 437, +4 374, +11 840, 117 771 / 205 410, propady
  −88 až −98 %) tak z repozitáře zopakovat nejdou. Docstring uvádí 200 náhodných losů, kód jich dělá 60 (`:18` vs `:403`).
  Produkční +8 280 jsem zopakoval přesně.
- **Navržení:** kód variant dopsat do výzkumného skriptu, nebo čísla v reportu označit jako „nereprodukovatelná z repozitáře“.
- **Stav:** METODICKÁ SLABINA.

## DT-18 – Kolekce `downtown` v Agentownu stojí od 6. 11. 2026

- **Hypotéza:** Nějaký proces kolekci plnil a přestal.
- **Zjištění:** Pravidelný přenos **nikdy neexistoval**. Komentář `.github/workflows/downtown.yml:5` („Agentown si je denně
  načte do databáze“) je od prvního commitu `d9a30783` nepravdivý. Workflow zapisuje jen do gitu. V repozitáři není žádný
  skript ani úloha, která by zapisovala do kolekce `downtown`. `reports/agentown_design.md:1073`: „U Downtownu a $1M Future
  přenosová úloha v seznamu není“. Na `:675` (1. 12.) je zaznamenané, že kolekce je ~25 dní pozadu. Těch 8 dokumentů
  s `updated` 2026-11-06T22:55 odpovídá snímku z commitu `8e00dd74` (8 strategií, živý papír ještě nezačal, proto 0 živých
  obchodů). Stejný snímek je vložený ve stránce jako `DT_SNAPSHOT` (`index.html:4679`). Šlo tedy o jednorázové ruční
  nahrání při zakládání čtvrti. Stránka zpoždění poctivě ukazuje (štítek čerstvosti „Zpožděno“, okno Stav dat), takže stará
  data se nevydávají za čerstvá. Obsah je ale 7 týdnů starý.
- **Tvar dat:** Stránka čte dokumenty kolekce a filtruje `x.id && x.backtest` (`index.html:4685-4688`). Všech 11 záznamů
  v `research/downtown.json` (25. 12.) má pole `id, backtest, live, name, lev, rules, tag, tf, coins, updated` a
  `backtest`/`live` mají stejná pole jako snímek. Dispečer (`id = "dispecer"`, `lev = 0`) stránka zná (`isDisp`, fasáda
  „AI“). Navíc má pole `dispatch` a `vault`, která stránka ignoruje a nic nerozbijí.
- **Velikost:** kompaktní JSON na dokument 7,7–10,5 KiB, Dispečer 17,3 KiB, celý soubor 115,5 KiB. Limit 256 KiB na dokument
  se splní s velkou rezervou.
- **Závažnost:** vysoká, protože Agentown ukazuje Downtown bez 3 účtů, bez Dispečera a bez živého papíru.
- **Rozhodnutí:** neopravovat sám (živá databáze).
- **Navržená změna (bez nové infrastruktury):** do stávající denní úlohy „Agentown – aktualizace z laboratoře“ přidat krok:
  pro každý `s` v `research/downtown.json["strategies"]` zapsat `db_write(collection="downtown", id=s["id"], data=s)`.
  Starých 8 dokumentů se přepíše podle id. Pro takt 4 h by byla vhodnější samostatná hodinová úloha, stejně jako u Degentownu.
  Opravit komentář ve workflow a při další publikaci obnovit `DT_SNAPSHOT`. Synchronizaci spustit až po nasazení DT-01
  a prvním přepočtu, jinak se přenesou data z poškozených svíček.
- **Nejistoty:** Seznam naplánovaných úloh jsem neprocházel (bez síťových a účtových volání). Vycházím z repozitáře
  a ze záznamu designéra z 16. 12.

---

## Shrnutí oprav (jen na kopii, k převzetí na větev)

`…/audit/downtown/fix.diff` (137 řádků):
- `research/downtown.py`: jen uzavřené svíčky do cache (DT-01), propad včetně bankrotu (DT-02).
- `research/downtown_dispatch.py`: sloupec `trading` a škálování obchodů bez trezoru (DT-03).
- `.github/workflows/downtown.yml`: klíč cache `downtown-data-v2-` (jednorázové znovustažení).
- `tests/test_downtown.py`: 3 regresní testy. Na původním kódu všechny 3 selžou, na opraveném projdou. Celá sada na kopii
  229 passed.

Dopad na zaznamenané výsledky: DT-02 zhorší „Max. propad“ u účtů s bankrotem (až na −100 %). DT-03 změní nejlepší
a nejhorší obchod Dispečera. DT-01 s novou cache přepočítá živý papír od 7. 11. Před nasazením je potřeba uložit snímek
`research/downtown.json` z 2026-12-25 05:49 UTC (už je v gitu) a po prvním přepočtu zapsat rozdíl původních a opravených
hodnot do `reports/downtown.md`. Pravidla strategií ani Dispečera se nemění. Vše zůstává jen papírové.
