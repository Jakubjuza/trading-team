# Audit Agentownu – oblasti 8, 9 a 10 (riziko portfolia, přidaná hodnota AI desku, architektura)

> Poznámka (25. 12. 2026): detailní záznam auditu, souhrn je v `reports/agentown_audit.md`. Opravy označené „OPRAVENO A OTESTOVÁNO“ jsou zapsané ve větvi `claude/agentown-audit-2026-12-25` (do `main` až po schválení). Cesty do `/tmp/…/scratchpad` odkazují na ověřovací skripty dočasného prostředí auditu – v repozitáři nejsou.


Stav repozitáře: větev `claude/agentown-audit-2026-12-25`, HEAD `22fd4a56`, snímek pozic `research/positions.json` z 2026-12-25 12:42 UTC.
Audit je jen pro čtení: v repozitáři jsem nic neměnil. Skripty a výstupy, kterými jsem tvrzení ověřoval, jsou ve stejné složce jako tento report:

- `risk_agg.py` → `risk_agg.out`: expozice, ztráta na stopech, korelace za 90 dní, scénáře
- `desk_value.py` → `desk_value.out`: signály, verdikty, výsledky, síla testu
- `test_verdict_groups.py`: reprodukce chyby v `scanner/evaluate.py`
- `test_ensemble_demo_fee.py`: reprodukce chyby v zrcadlení ensemblu na demo OKX (na falešném brokerovi, bez sítě)

Odkazy `soubor:řádek` platí pro HEAD `22fd4a56`.

---

## OBLAST 8 – riziko celého portfolia

### 8.1 Riziko se nikde nepočítá za celé portfolio
- **Hypotéza:** Nějaký kód hlídá riziko napříč částmi: stejnou minci ve více částech, korelaci, celkovou expozici long/short, koncentraci, součet ztrát při zásahu všech stopů a společný pohyb trhu.
- **Zjištění:** Takový kód není. Každá část má vlastní limity a o ostatních částech nic neví:
  - **Jádro** (`scanner/scan.py:237-257`): limit `max_open_per_direction` platí na dvojici (strategie, směr). Globální hodnota 1 (`config.yaml:27`) se přepisuje hodnotou 2 u `donchian_1d` a `pullback_1d` (`config.yaml:72,80`). Jádro tedy může mít až 4 pozice stejným směrem a obě strategie mohou otevřít stejnou minci stejným směrem, protože se kontroluje jen `state.seen(sid)` a `sid` obsahuje druh setupu.
  - **Pyramida** (`scanner/pyramid.py:84-89`): vlastní limity (1 pozice na minci a strategii, 2 na strategii a směr, 3 nové za den). Volá se **před** filtry jádra (`scan.py:233-235`).
  - **Laboratoř** (`scanner/lab_paper.py:133-137`): nejvýš 3 pozice stejným směrem a 1 na minci a směr, ale jen v rámci laboratoře.
  - **Ensemble** (`scanner/ensemble.py:44-51`): jen cílové váhy (vol-targeting / počet mincí). Žádný stop, žádný limit vůči ostatním částem.
  - Export pozic (`scanner/positions_export.py:168-185`) a `/pozice` (`scanner/commands.py:25-56`) pozice jen vypisují, nic nesčítají. V `scanner/` není žádný výpočet celkové nebo čisté expozice (grep na „celkov|dohromady|gross|net_expo|total_risk“ nic nenašel).
  - Agent risk-manager (`.claude/agents/risk-manager.md:7`) sčítá riziko jen otevřených pozic jádra stejným směrem.
- **Důkazy:** viz řádky výše. Výpočet je v `risk_agg.out`.
- **Závažnost:** střední. Jde o papír a peníze nejsou ohrožené, ale zobrazené riziko podhodnocuje skutečné.
- **Dopad:** Celková ztráta při společném pohybu trhu není vidět. 90denní korelace 8 mincí je v průměru 0,82 (rozsah 0,68–0,94). První hlavní komponenta vysvětluje 84,6 % rozptylu. Efektivní počet nezávislých sázek je tedy 8 / (1 + 7 × 0,82) ≈ **1,2**. Limity „1 pozice na minci“ proto koncentraci prakticky nesnižují.
- **Rozhodnutí:** dál zkoumat. Nové limity nenavrhuji, to zadání nedovoluje.
- **Změna (návrh):** Do `positions_export.build` přidat jen informační souhrn: hrubá a čistá expozice v USD po mincích a po částech, součet ztrát na stopech, počet pozic bez stopu a jejich notional, citlivost na pohyb BTC −10 % (beta × expozice). Bez vlivu na obchodování. Risk-manager by pak četl tento souhrn.
- **Ověření:** Výpočet nad `positions.json` (`risk_agg.py`):

  | Část | Pozice | Notional (USD) | Ztráta na stopu od aktuální ceny |
  |---|---|---|---|
  | Jádro | AVAX short | 1 116 | −41,5 |
  | Pyramida | AVAX short (2 kusy) | 1 116 | −38,8 |
  | Laboratoř | XRP, BTC, ETH long | 3 245 + 3 236 + 2 661 = 9 141 | **bez stopu** |
  | Ensemble | ADA, AVAX, ETH, LINK, XRP long | 340 | bez stopu |
  | **Celkem** | | hrubě 11 712, long 9 481, short 2 232, **čistě +7 249 long** | |

  - Součet ztrát, kdyby se zasáhly všechny stopy: jen −80 USD (−1,6 R). Číslo ale zavádí, protože 81 % hrubé expozice stop nemá.
  - Odhad podle bety k BTC (90 dní): BTC −10 % → ≈ −689 USD; BTC −20 % → ≈ −1 377 USD.
  - Historie na dnešní knize (lineárně, bez stopů a výstupů, od 9/2020): 1 % nejhorších dnů ≈ −739 USD, nejhorší den −1 599 USD. 1 % nejhorších 5denních období ≈ −1 622 USD. Pětidenní čísla přeceňují, protože laboratoř na 1H vystupuje opačným signálem dřív.
  - Laboratoř sama: BTC −10 % ≈ −844 USD = **−16,9 R**.
- **Nejistoty:** Notional laboratoře je odvozený z konvence exportu (1 R = 50 USD při riziku 2 ATR, `positions_export.py:115-145`, `lab_paper.py:404-408`). Laboratoř skutečné USD nemá.
- **Stav:** METODICKÁ SLABINA

### 8.2 Které části jsou samostatné experimenty a které sdílejí kapitál
- **Hypotéza:** Je jasně dané, které účty jsou nezávislé experimenty a které jsou jeden společný kapitál.
- **Zjištění:** Není. Kód a dokumentace si odporují:
  - `scanner/equity.py:17-38` počítá **jádro + pyramidu + ensemble jako jeden „papírový účet desku“** (10 000 + PnL všech tří). Ensemble přitom dostává 50 % `account_size` (`config.yaml:105`, `ensemble.py:63`). Poslední záznam `equity_log.jsonl` (2026-12-25): paper 12 306,84 = core +1 887,23, pyramida +600,65, ensemble −181,04.
  - Zároveň CLAUDE.md i `pyramid.py:1-4` označují pyramidu jako „samostatnou papírovou část“ s vlastními limity. Limity se nesčítají.
  - Laboratoř do `equity.py` nepatří. `research/city_accounts.py:5-14` dává každé strategii vlastní účet 1 000 USDT s rizikem 1 %. Mozek (`research/brain.py`) má účet 1 000 USDT. Downtown má vlastní účty 1 000 USD s pákou (`downtown.py:63`).
  - `positions.json` ale zobrazuje laboratoř ve stejném dokumentu se stejným `risk_usd` 50 a `account_size` 10 000. Vypadá to jako jeden účet.
  - Demo OKX: zrcadlení jádra (`scan.py:298`, `demo.py`) i ensemble (`ensemble.py:95-96`) používají **stejný** spotový demo účet. Jeho hodnota je ≈ 205 368 USDC (`equity_log.jsonl`, 2026-12-25) a s papírem se nedá srovnat.

  | Část | Kapitál | Sdílí s | Riziko na obchod |
  |---|---|---|---|
  | Jádro | 10 000 (config) | pyramida, ensemble (`equity.py`) | 0,5 % = 50 USD |
  | Pyramida | stejný | jádro, ensemble | 0,5 R na kus, až 4 kusy |
  | Ensemble | 5 000 (50 %) | jádro, pyramida | vol-target 40 %, bez stopu |
  | Laboratoř | R → účty 1 000 v city_accounts | nic | 1 R = 2 ATR nebo stop |
  | Demo OKX | ≈ 205 tis. USDC virtuálně | jádro (jen longy) + ensemble | velikosti z papíru |
  | Downtown, Mozek, Degentown | vlastní 1 000 | nic | vlastní |

- **Závažnost:** střední (interpretace výsledků).
- **Dopad:** Výnos „účtu desku“ v Agentownu míchá tři experimenty. Pyramida na stejném signálu jako jádro zdvojuje sázku (8.3), a přesto se to vykazuje jako jeden účet bez společného limitu.
- **Rozhodnutí:** dál zkoumat. Rozhodnutí patří uživateli.
- **Změna (návrh):** Jednou větou v CLAUDE.md a v `equity.py` zapsat, jestli je „účet desku“ součet nezávislých experimentů (pak ho tak i popsat), nebo jeden kapitál (pak by dávalo smysl měřit společnou expozici podle 8.1). Logiku neměnit.
- **Ověření:** čtení kódu (řádky výše) a poslední řádek `equity_log.jsonl`.
- **Nejistoty:** záměr autora. Dokumentace se dá číst oběma způsoby.
- **Stav:** METODICKÁ SLABINA

### 8.3 Jádro a pyramida sázejí na stejný signál; pyramida obchoduje i signály, které jádro odmítlo
- **Hypotéza:** Jádro a pyramida na stejném signálu jsou dvojí riziko, které nikdo nesčítá.
- **Zjištění:** Potvrzeno, ale je to záměr (pyramida byla testovaná, `reports/pyramid.md`).
  - AVAX short: jádro 1 R (−50 USD do stopu od vstupu) a pyramida po přikoupení −71,05 USD (−1,42 R; 2 kusy, stop 6,2243). Dohromady **−121 USD = 2,4 R na jednom signálu**, tedy 1,2 % účtu proti 0,5 % v `risk_pct`.
  - Přikoupení zvýšilo riziko pyramidy z 0,5 R na 1,42 R, protože stop pullbacku je jen ≈ 1,06 ATR a nový stop = cena přidání + 2 ATR.
  - Pyramida (`scan.py:233-235`) bere kandidáty ještě před filtry jádra (R:R, korelace, denní limit). V `pyramid_outcomes.jsonl` jsou proto obchody ADA 11-05 donchian, DOGE 11-05 pullback a SOL 12-02 pullback, které nejsou v `scanner/signals.jsonl`. Nemají tedy verdikt desku ani obchod jádra.
- **Důkazy:** `positions.json` (část pyramid, `unit_entries`, `usd_loss`), `pyramid.py:70-90`, `scan.py:231-257`, `desk_value.out` (seznam pyramidy).
- **Závažnost:** nízká až střední.
- **Dopad:** Riziko na jeden signál je až ≈ 2,5 R. Odmítnuté příležitosti jádra se objeví jen v pyramidě.
- **Rozhodnutí:** ponechat pravidla, zviditelnit součet (souhrn z 8.1).
- **Změna:** žádná v pravidlech.
- **Ověření:** přepočet `risk_agg.py` sedí s `usd_loss` v exportu (−50,0 / −71,05).
- **Nejistoty:** žádné podstatné.
- **Stav:** METODICKÁ SLABINA

### 8.4 Pozice bez stopu (laboratoř, ensemble) – jak se počítá jejich riziko
- **Hypotéza:** Pozice bez stopu mají riziko definované a započtené.
- **Zjištění:**
  - Strategie laboratoře s výstupem `opp` mají `stop_atr = 0` (`strategy_atlas.py:60`). R je jen nominální 2 × ATR (`lab_paper.py:404-408`, `strategy_atlas.py:387-388`). Ztráta jednoho obchodu proto není omezená na −1 R. Nejhorší živý obchod laboratoře má **−5,12 R** a 5 ze 116 uzavřených mělo pod −1,5 R (`research/lab_trades.jsonl`).
  - Export dává těmto pozicím `r_loss`/`usd_loss = null` (`positions_export.py:115-145`), takže v součtu „možná ztráta“ chybějí úplně.
  - Ensemble nemá stopy z principu (denní přealokace podle Donchianu).
- **Závažnost:** střední.
- **Dopad:** Ztráta celé knihy při zásahu stopů (−80 USD) vypadá bezpečně, přitom dnes 9,5 tis. USD long expozice stop nemá (8.1).
- **Rozhodnutí:** dál zkoumat.
- **Změna (návrh):** U pozic bez stopu ukazovat scénářovou ztrátu (např. 1 % nejhoršího historického pohybu mince za typickou dobu držení, nebo −2 ATR, −3 ATR) jasně označenou jako odhad, ne jako stop.
- **Ověření:** `lab_trades.jsonl`: n = 116 uzavřených, min −5,119 R, medián −0,862 R.
- **Nejistoty:** typická doba držení `opp` strategií se liší podle časového rámce.
- **Stav:** METODICKÁ SLABINA

### 8.5 Risk-manager čte soubor, který v repozitáři není
- **Hypotéza:** Risk-manager má k dispozici otevřené pozice ze souboru, na který odkazuje.
- **Zjištění:** Instrukce `.claude/agents/risk-manager.md:7` odkazuje na `scanner/state.json → open`. Ten je v `.gitignore` (řádek „scanner/state.json“) a existuje jen v cache GitHub Actions (`scanner.yml:37-44, 78-85`). V checkoutu, kde běží cloudové úlohy desku, chybí.
  - Verdikty přesto zdvojení s otevřeným LINK shortem a s pyramidou zmiňují (`verdicts.jsonl` řádky 8 a 10), takže desk informaci bral odjinud, nejspíš z `positions.json`.
  - Laboratoř a ensemble nezmiňuje žádný verdikt.
  - Verdikt LINK 12-01 tvrdí „max_open_per_direction 2 na limitu“, ale skener stejný signál otevřel, protože limit platí na strategii a v té chvíli byl otevřený jen jeden pullback short.
- **Důkazy:** `.gitignore`, `risk-manager.md:7`, `git log -- scanner/state.json` je prázdný, grep ve verdiktech.
- **Závažnost:** nízká až střední.
- **Dopad:** Riziko portfolia v desku závisí na tom, co si agent sám najde. Laboratoř a ensemble se do něj nedostanou.
- **Rozhodnutí:** opravit instrukci (dokumentační chyba). Neprovedeno, audit je jen pro čtení.
- **Změna (návrh):** V `risk-manager.md:7` nahradit `scanner/state.json → open` odkazem na `research/positions.json` (všechny části, `updated`) a uvádět i čistou expozici všech částí.
- **Ověření:** neexistence souboru v gitu; obsah verdiktů.
- **Nejistoty:** přesný prompt úlohy „Desk verdikty“ není v repozitáři.
- **Stav:** CHYBA POTVRZENA

### 8.6 Limity uvnitř částí fungují
- **Hypotéza:** Limity uvnitř částí se dodržují.
- **Zjištění:** Ano.
  - Laboratoř: od zavedení limitu (commit `1e788bd7`, 2026-10-29) bylo souběžně nejvýš 3 longy (2026-10-31: AVAX, XRP, ETH) a 3 shorty. Před zavedením bylo 2026-10-29 až 7 souběžných ztrátových longů (−7,4 R za jednu 4h svíčku).
  - Jádro: nejvýš 2 na strategii a směr, viz otevření LINK 11-28 a 12-01.
  - Komentář u `config.yaml:27` („max. 1 long a 1 short naráz“) ale neodpovídá skutečnosti, protože strategie ho přepisují na 2 (řádky 72 a 80). Skutečný strop jsou 4 longy nebo 4 shorty v jádře, včetně stejné mince ve dvou strategiích.
  - `cash_only` (`rules.py:224-232`) omezuje jen jednu pozici, ne součet.
- **Důkazy:** výpočet souběhu z `lab_trades.jsonl` (popsaný postup), `config.yaml`.
- **Závažnost:** nízká.
- **Dopad:** jen zavádějící komentář.
- **Rozhodnutí:** ponechat, opravit komentář při další změně configu.
- **Změna:** návrh opravit text komentáře, hodnoty neměnit.
- **Ověření:** viz výše.
- **Nejistoty:** žádné.
- **Stav:** NÍZKÁ PRIORITA – PONECHÁNO

### 8.7 Zrcadlení ensemble na demo OKX ztrácí přehled o množství (poplatek v koupené minci)
- **Hypotéza:** Demo zrcadlí papírový ensemble věrně.
- **Zjištění:** Nezrcadlí.
  - `ensemble.demo_rebalance` si eviduje `held += filled` (`ensemble.py:132-133`). OKX na spotu ale strhává poplatek z koupené mince, což uvádí sám kód v `demo.py:255-258`. Evidované množství je proto vyšší než skutečné a pozdější prodej celé pozice selže.
  - V logu `research/demo_trades.jsonl`: 2026-11-11 SOL/USDC a 2026-11-15 LINK/USDC skončily `InsufficientFunds 51008`.
  - Na falešném brokerovi se stejnými množstvími (nákup 3,69931 SOL, prodej 2,44889) vyjde evidováno 1,25042 proti skutečným 1,246721 a následuje stejná chyba.
  - Kromě toho ETH opakovaně padá na „API key does not have trading permission“ (50123) nebo na minimální množství. U ADA, AVAX a XRP, které papírový ensemble drží, v logu není žádný obchod: `continue` na `ensemble.py:121-122` neloguje chybějící trh.
  - Zrcadlení jádra se zatím nikdy nespustilo, protože všech 10 signálů byly shorty a spot umí jen longy (`config.yaml:97`).
- **Důkazy:** `demo_trades.jsonl` (16 řádků), `test_ensemble_demo_fee.py`.
- **Závažnost:** střední pro účel dema (měření skutečného plnění); peníze to neovlivňuje.
- **Dopad:** Demo OKX dnes neověřuje plnění ani poplatky papíru. Jeho hodnota v `equity_log` není srovnatelná s papírem.
- **Rozhodnutí:** opravit v samostatné větvi. Neprovedeno, audit je jen pro čtení.
- **Změna (návrh):** U nákupu evidovat `filled − fee` (když je `fee.currency == base`). Logovat i vynechaný trh (`ensemble_skip`). Regresní test = `test_ensemble_demo_fee.py`.
- **Ověření:** reprodukce na kopii (falešný broker) prošla. Výstup: `evidováno 1.25042 skutečně 1.246721`, pak `ensemble_error InsufficientFunds`.
- **Nejistoty:** Měna poplatku u skutečných odpovědí OKX není v logu zapsaná. Příčinu potvrzují kód (`demo.py:256`) a aritmetika obou selhání (SOL i LINK: rozdíl ≈ 0,1 % nákupu).
- **Stav:** CHYBA POTVRZENA

---

## OBLAST 9 – přidaná hodnota AI desku

### 9.1 Co se zaznamenává
- **Hypotéza:** Zapisují se všechny surové signály, analýzy oddělení se skóre a jistotou, veta s důvody, rozhodnutí head-tradera, odmítnuté příležitosti a hypotetický výsledek odmítnutých obchodů.
- **Zjištění:**

  | Údaj | Zapisuje se? | Kde |
  |---|---|---|
  | Signál skeneru (po filtrech R:R, korelace a denního limitu) | ano, 10 signálů | `scanner/signals.jsonl` (`scan.py:308-313`) |
  | Kandidáti odmítnutí filtry skeneru | **ne v gitu**, jen v `state.json` | `scan.py:247-257` |
  | Datový list v okamžiku signálu | ano | `research/factsheets/` |
  | Skóre oddělení | ano, od DOGE 10-29 (6 z 9 analyzovaných verdiktů); první 3 verdikty jen `summary` | `verdicts.jsonl` |
  | **Jistota oddělení** | **ne** (schéma `head-trader.md:28` ji nemá; „jistota“ je jen v textu 4 verdiktů) | |
  | Plné výstupy oddělení a debaty | ne, jen jednovětá `debate` | |
  | Veta s důvodem | ano (`vetoes`) od DOGE 10-29 | |
  | Stupeň, `risk_multiplier`, `two_sided` P/EV | ano, `two_sided` od 31. 10. | |
  | Mechanický výsledek každého signálu | **ano**: skener obchoduje každý signál bez ohledu na verdikt (`scan.py:292-313` verdikt nečte) | `research/outcomes.jsonl` (denní i +mtf) |

- **Závažnost:** nízká až střední.
- **Dopad:** Chybějící jistota a výstupy oddělení omezují budoucí H23 (leave-one-out oddělení). Odmítnutí skenerem nejsou v auditní stopě.
- **Rozhodnutí:** dál zkoumat a doplnit schéma.
- **Změna (návrh):** Do JSON verdiktu přidat `confidence: {oddělení: nízká|střední|vysoká}` (jednořádková změna v `head-trader.md:28`). Do `signals.jsonl` (nebo samostatného `scanner/rejected.jsonl`) zapisovat i kandidáty odmítnuté filtry `rr`, `correlation` a `daily_limit`.
- **Ověření:** `desk_value.out`, klíče záznamů ve `verdicts.jsonl`.
- **Nejistoty:** žádné.
- **Stav:** METODICKÁ SLABINA

### 9.2 Verdikt vzniká před výsledkem
- **Hypotéza:** Verdikt je zapsaný dřív, než je výsledek známý.
- **Zjištění:** Ano.
  - Podle času commitu (`git log -- research/verdicts.jsonl`) vznikl každý verdikt 6–10 min po objevení signálu (např. AVAX: signál 2026-12-21 00:00:27, commit verdiktu 00:10:06) a dny před uzavřením obchodu.
  - Nejrychlejší uzavření je SOL 12-21 se stopem v denní svíčce 12-22, verdikt 12-22 00:08:40, tedy na začátku té svíčky.
  - Pole `time` zapisuje agent sám (ETH a SOL 10-30 mají shodný čas na mikrosekundy). Spolehlivým důkazem je tedy čas commitu, ne `time`.
- **Závažnost:** –
- **Dopad:** Pořadí verdikt → výsledek je doložitelné.
- **Rozhodnutí:** ponechat.
- **Změna:** žádná. Při vyhodnocení používat čas commitu.
- **Ověření:** výpis commitů je v tomto auditu (oblast 9, příkaz v `desk_value.py` / ručně).
- **Nejistoty:** U SOL 12-21 nevíme, v kolik hodin během 12-22 stop padl (`closed_at` je jen začátek denní svíčky).
- **Stav:** OVĚŘENO – BEZ CHYBY

### 9.3 Počty signálů, verdiktů a výsledků
- **Zjištění:**
  - 10 signálů, 10 verdiktů (pokrytí 100 %): C 5, NO_TRADE 4, SKIPPED 1 (BTC 1H brh, „zastaralý signál“). **A ani B nebylo nikdy.**
  - Uzavřené denní výsledky spárované s verdiktem: 8, AVAX je otevřený. Mtf variant: 9.
  - Mechanicky (A, denní): n = 8, Ø **+1,271 R**, sd 1,44, Σ +10,17 R, win 75 %, t = 2,5, max DD 1,05 R.
  - Po shlucích podle dne signálu (5 shluků): Ø +1,24 R, t = 2,1.
  - Všechny obchody jsou shorty v jednom medvědím pohybu od 2026-10-29 do 2026-12-22 (je to uvedené i v `research/lessons.md`).
  - Filtr desku (B = jen A/B, váženo `risk_multiplier`): **0 obchodů, 0 R**.
  - Tempo signálů je ≈ 63 za rok (10 za 58 dní).
- **Stav:** VYŽADUJE DALŠÍ DATA (viz 9.5)

### 9.4 `scanner/evaluate.py` počítá SKIPPED jako zamítnutí; tabulka verdiktů nemá rizikové metriky
- **Hypotéza:** Srovnání A/B proti C/NO_TRADE v `evaluate.py` je správné.
- **Zjištění:**
  - `verdict_groups` (`scanner/evaluate.py:210-219`) dává každý stupeň mimo A/B do skupiny „zamítnuto (C/NO_TRADE)“, tedy i `SKIPPED`. Ten ale znamená, že desk signál vůbec neanalyzoval. Test na skutečném `verdicts.jsonl`: BTC 1H signál se stupněm SKIPPED skončí ve skupině „zamítnuto“.
  - Tabulka verdiktů (`evaluate.py:318-323`) tiskne jen n, win %, Ø R a Σ R. Chybí CI, max DD a vážení podle `risk_multiplier`, přestože `stats()` CI i DD počítá.
  - `evaluate.py` výsledky znovu simuluje ze svíček Krakenu (`evaluate.py:296-307`) a nečte `outcomes.jsonl`. Vznikají tak dva zdroje pravdy a skript bez sítě nejde spustit.
- **Důkazy:** `test_verdict_groups.py`, výstup `{'schváleno (A/B)': 0, 'zamítnuto (C/NO_TRADE)': 1, 'bez verdiktu': 0}`.
- **Závažnost:** nízká (dnes 1 záznam). S dalšími zastaralými signály poroste.
- **Dopad:** Skupina „zamítnuto“ míchá rozhodnutí desku s výpadky.
- **Rozhodnutí:** opravit v samostatné větvi.
- **Změna (návrh):** Zavést samostatnou skupinu „neanalyzováno (SKIPPED)“. V tabulce uvádět Ø R ± CI, max DD a Σ R vážené `risk_multiplier`. Volitelně číst `outcomes.jsonl` místo nové simulace. Regresní test = `test_verdict_groups.py` s opačnou podmínkou.
- **Ověření:** reprodukce prošla.
- **Nejistoty:** žádné.
- **Stav:** CHYBA POTVRZENA

### 9.5 Experiment A/B/C už z větší části existuje, ale nemá sílu
- **Hypotéza:** Existuje srovnání: A mechanicky, B mechanika + filtr desku, C + rozhodnutí uživatele.
- **Zjištění:**
  - **A** existuje: `outcomes.jsonl`, každý signál je papírově obchodovaný stejnými pravidly a náklady.
  - **B** existuje jako hypotéza H12 v `research/knowledge.md:282` (A/B o ≥ 0,15 R lepší než všechny signály, při ≥ 50 obchodech). K tomu H19 (Brier P(T1) z `two_sided`, ≥ 30) a H23 (leave-one-out oddělení, ≥ 50). Prahy jsou stanovené předem a journal-reviewer ručně porovnává verdikty s výsledky (`lessons.md`).
  - **C** (rozhodnutí uživatele) **neexistuje**. Nikde se nezapisuje, zda uživatel signál vzal a s jakou velikostí (grep bez výsledku).
  - Síla testu: sd ≈ 1,44 R. Pro rozdíl 0,3 R při 80% síle je potřeba ≈ 361 obchodů na skupinu, pro 0,15 R (H12) ≈ 1 446. Minimální zjistitelný efekt při n = 8 je ≈ 1,4 R. Při ≈ 63 signálech za rok to jsou roky.
  - B navíc zatím nic neobchoduje, protože desk nikdy nedal A ani B. Srovnání je tedy „desk se zdržel“ proti +10,17 R. Ani to není důkaz, protože jde o jeden režim a efektivně ≈ 5 nezávislých sázek.
- **Závažnost:** střední pro důvěryhodnost tvrzení „desk přidává hodnotu“.
- **Dopad:** O přidané hodnotě desku dnes nelze tvrdit nic, ani kladně, ani záporně.
- **Rozhodnutí:** využít existující infrastrukturu, nic nového nestavět.
- **Změna (návrh) – minimální paralelní papírový experiment z existujících logů:**
  1. **A** = denní řádky `outcomes.jsonl` bez `|mtf` (beze změny).
  2. **B** = stejné obchody × `risk_multiplier` z verdiktu (A 1, B 0,5, C/NO_TRADE 0). SKIPPED zvlášť.
  3. **C** = jeden nový append-only soubor `research/user_decisions.jsonl` `{signal_id, take: bool, size_mult, reason, time}`, zapisovaný před výsledkem: tlačítko nebo příkaz v existujícím Telegram pollu `scanner/commands.py`, čas doložený commitem. Výsledek = obchod z A × `size_mult`.
  4. Metriky pro všechny tři skupiny ve stejných jednotkách: Ø R ± CI (blokový bootstrap podle dne signálu), Σ R, max DD v R, podíl obchodů. Win rate jen doplňkově.
  5. Protože síla v R bude ještě dlouho malá, jako hlavní měřítko desku brát H19 (Brierovo skóre pravděpodobností z `two_sided`). Na jedno pozorování nese víc informace. Prahy H12/H19/H23 nechat.
- **Ověření:** `desk_value.out`.
- **Nejistoty:** jak často uživatel reaguje (C může mít ještě menší n).
- **Stav:** VYŽADUJE DALŠÍ DATA

### 9.6 Smyčka lessons → verdikty na malém vzorku
- **Zjištění:** Verdikty používají poučení odvozená z týchž ≈ 8 korelovaných obchodů (`lessons_used`). `lessons.md` to sám přiznává a stupeň kvůli „slabému důkazu“ nemění (`head-trader.md` krok 2). Riziko přeučení vyprávění tu je, pravidla ho ale omezují.
- **Stav:** NÍZKÁ PRIORITA – PONECHÁNO

---

## OBLAST 10 – architektura a efektivita

### 10.1 Plán spouštění: dokumentace proti skutečnosti

Skutečná kadence je měřená z commitů od 2026-11-25 a za posledních 10 dní.

| Komponenta | Dokumentace (CLAUDE.md) | Spouštěč (soubor:řádek) | Skutečnost | Souhlasí? |
|---|---|---|---|---|
| Skener | „kontrola každou minutu“ | `scanner.yml:57-76` smyčka 60 s, 330 min; znovuspuštění `:86-90` (jen `main`); cron `*/30` `:8` jako záloha | commity medián 25 min (jen při změně), nejdelší mezera 6 h (2026-12-15) | ano, s výpadky |
| Radar vyprávění | „každou hodinu“ | uvnitř skeneru, `config.yaml:162` `fetch_minutes: 60` | závisí na skeneru | ano |
| Index nálady | „denně ve skeneru“ | `config.yaml:157` `hour: 8` | – | ano |
| Downtown | „každé 4 h v Actions“ | `downtown.yml:8` `11 */4 * * *` | 3–4 commity denně, mezery 5–13 h | cron ano, skutečnost **ne** (GitHub vynechává plánované běhy) |
| Draft City (scout.py) | „každé 4 h“ | `scout.yml:9` `23 */4 * * *` | stejně jako Downtown, mezery až 5 dní (2026-12-04) | **částečně** |
| Degentown | „každých ~30 s“ | `degen.yml:67-82` smyčka 30 s, commit každých 900 s `:70`; cron `17 */2` `:12` jen jako záloha a znovuspuštění `:89-90` | commity přesně po ≈ 15 min | ano (průchod 30 s, uložení 15 min) |
| Věštírna – data a vyhodnocení | „denně“ | `predictions.yml:11` `41 5 * * *` | commity denně kolem 11–13 UTC; `predictions.jsonl` chybí 2026-12-21 | ano, se zpožděním a 1 výpadkem |
| Laboratoř | „noční“ | `lab.yml:7` `23 1 * * *` | denně | ano |
| AI Lab | (úloha lab→Agentown denně) | `ai-lab.yml:9` `13 2 * * *` | denně | ano |
| Papírové účty a Mozek | denně | `city-accounts.yml:8` `41 3 * * *` (`brain.py` `:46`) | commity denně, ale např. 2026-12-25 až 11:02 UTC | ano, se zpožděním až ≈ 7 h |
| Future Lab | – | `future-lab.yml:7` jen `workflow_dispatch` | `future_lab.json` naposledy 2026-11-09 | **zastaralé** (sedí s podezřením na prázdnou kolekci Future) |
| Studie kombinací | „nočně“ (cloudová úloha) | `combo-study.yml:7` dispatch | medián 1 den, mezera až 5 dní | částečně |
| Mentor | týdně | `mentor.yml:5` (push digestu) | `mentor_digest.md` po 7 dnech | ano |
| AI průzkumník | týdně | `ai-digest.yml:5` (push) | `ai_watch.md` jen 2026-10-26 a 2026-11-29; **`research/ai_digest.md` nikdy necommitnut** | **ne** |
| Nálada trhu (týdenní report) | týdně | `mood.yml:5` (push) | **`research/mood_digest.md` nikdy necommitnut** | **ne** |
| Desk verdikty | 5× denně (cloud) | není v repozitáři | verdikty 6–10 min po signálu (10 za 58 dní) | nelze ověřit z repa |

- **Hypotéza:** Intervaly v dokumentaci odpovídají skutečnosti.
- **Zjištění:** Většina sedí. Neodpovídá skutečná kadence Downtownu a Draft City, týdenní nálada a AI průzkumník nemají v gitu žádný výstup a Future je od 11-09 zastaralé.
- **Důkazy:** tabulka.
- **Závažnost:** střední pro „Nálada“ a „AI průzkumník“ (deklarované úlohy bez výstupu), nízká pro zpoždění.
- **Dopad:** Agentown a dokumentace mohou vydávat zastaralé údaje za aktuální (Future, Draft City).
- **Rozhodnutí:** dál zkoumat.
- **Změna (návrh):** U každé kolekce v Agentownu zobrazovat čas posledních zdrojových dat (`updated`) a stáří. V CLAUDE.md psát „cron každé 4 h (GitHub běhy vynechává; skutečně ≈ 6 h)“.
- **Ověření:** `git log` kadence (příkazy v auditu).
- **Nejistoty:** Logy cloudových úloh nemám (Nálada a AI průzkumník mohly běžet a jen nic necommitnout).
- **Stav:** VYŽADUJE DALŠÍ DATA

### 10.2 Simulátory: stejná metodika implementovaná různě

| Simulátor | Vstup | Náklady na stranu | Funding | Stop přes gap | R | IS / OOS / HOLDOUT |
|---|---|---|---|---|---|---|
| Jádro: `scanner/evaluate.simulate` (+ `research/experiments/pyramid.py`, `scanner/pyramid.py`) | **close** signální svíčky | 0,10 + 0,05 = **0,15 %** (`config.yaml:197-199`) | ne | plnění **na stopu** i při gapu | strukturální stop | `optimize.py`/`pyramid.py` HOLDOUT 2025-10-25 |
| Atlas: `strategy_atlas.simulate` (laboratoř, `lab_paper`, `city_accounts`, `ai_lab`, `future_lab`, `context_gate`) | **open další svíčky** | **0,05 %** (MEXC fut, `strategy_atlas.py:57`), bez skluzu | **ne**, i při držení až 300 svíček | open, když je za stopem | stop nebo nominálně 2 ATR | OOS 2024-01-01, HOLD 2025-07-01 |
| `ma_grid.simulate` | open další | 0,15 % | ne | jako atlas | jako atlas | jako atlas |
| Ensemble (`experiments/ensemble.py`, `scanner/ensemble.py`) | close | 0,15 % | ne | – | – (váhy) | OOS 2023-10-25, HOLD 2025-10-25 |
| Downtown (`research/downtown.py`) | open + skluz 0,03 % | 0,05 % | 0,01 % / 8 h | likvidace s MM 0,5 % | USD s pákou | backtest od 2023-01-01 |
| Future Lab | (přes `ai_lab`) | 0,05 % | ne | jako atlas | jako atlas | 2024-11-09 / 2025-11-09 |
| Kronos | – | 0,15 % | – | – | – | test od 2025-09-01 |

- **Hypotéza:** Simulátory používají stejnou metodiku (náklady, načasování vstupu, rozdělení IS/OOS, definici R).
- **Zjištění:**
  1. Náklady laboratoře jsou 3× nižší než u jádra a bez skluzu. U strategie na 1H se stopem ≈ 1,6–1,9 % to je 0,05–0,06 R za obchod proti 0,16–0,19 R při nákladech jádra. Výsledky laboratoře a jádra proto nejsou srovnatelné.
  2. Funding se v laboratoři ignoruje, přestože náklady předpokládají futures a výstup `opp` drží až 300 svíček.
  3. Jádro plní stop přesně na úrovni i při otevření za stopem, atlas plní na open. Na 24/7 denních svíčkách je dopad malý.
  4. Tři různá data HOLDOUT. Datum 2025-07-01 sdílí atlas, AI Lab, studie Mozku, `ma_grid` i `atlas_verify`, takže stejný holdout opakovaně slouží k výběru (souvisí s oblastí 3).
  5. Zdroje dat se liší: jádro bere svíčky z Krakenu (`config.yaml:17`, `scanner/data.py:19,73`), laboratoř a Downtown z OKX, Věštírna z vlastních denních svíček.
- **Pozitivní:** Rodina atlasu sdílí jeden simulátor. Papír laboratoře znovu prošel backtestem se shodou 37/37 (`reports/paper_audit.md`). Výzkumná pyramida má stejná pravidla jako živá (porovnáno řádek po řádku). Workflow laboratoře sdílí cache svíček `lab-data`.
- **Závažnost:** střední (srovnatelnost výsledků mezi čtvrtěmi).
- **Rozhodnutí:** dál zkoumat jako samostatný experiment.
- **Změna (návrh):** Přepočítat registr laboratoře při nákladech jádra (0,15 %) a s fundingem jako **paralelní** variantu a uvést rozdíl. Původní výsledky nepřepisovat. Pravidla neměnit bez testu.
- **Ověření:** konstanty a řádky viz tabulka (`grep` COST/SPLIT).
- **Nejistoty:** Skutečné poplatky MEXC jsem bez sítě neověřil.
- **Stav:** METODICKÁ SLABINA

### 10.3 Pravděpodobně nadbytečné AI běhy
- **Zjištění (z repozitáře):**
  - **Desk verdikty 5× denně:** denní signály vznikají jen kolem 00:00 UTC (9 z 10). Za 58 dní bylo 10 signálů, tedy ≈ 290 běhů na 10 analýz. Zda běh bez nového signálu končí levnou kontrolou, z repozitáře nevyčtu, protože prompt úlohy v něm není.
  - **Synchronizace Draft City každou hodinu:** zdroj `scout.json` se mění ≈ každých 6 h, takže ≥ 80 % synchronizací nepřenese nic nového.
  - **Návrh Agentownu denně:** `reports/agentown_design.md` se změnil 32 dní z 35. Jde o denní přestavbu stránky bez výzkumné funkce a s rizikem regresí zobrazení.
  - **Lab → Agentown denně:** `city-accounts` se commituje se zpožděním až ≈ 7 h (2026-12-25 11:02 UTC). Pokud synchronizace běží dřív, Agentown ukazuje údaje ze včerejška.
  - Věštírna (8 mincí × agent denně) má jasnou měřicí funkci (Brier), běh odpovídá účelu.
- **Závažnost:** nízká (náklady a riziko zastaralosti).
- **Rozhodnutí:** dál zkoumat.
- **Změna (návrh):**
  - Desk verdikty spouštět jednou kolem 00:15 UTC (+ záložní běh), nebo dispatchem z workflow skeneru při novém řádku v `signals.jsonl`.
  - Synchronizaci Draft City navázat na změnu `research/scout.json`.
  - Synchronizaci lab → Agentown spouštět až po commitu `city-accounts`.
  - Design Agentownu jen na požádání nebo týdně.
- **Ověření:** git historie (počty výše).
- **Nejistoty:** prompty a logy cloudových úloh.
- **Stav:** VYŽADUJE DALŠÍ DATA

### 10.4 Duplicitní kód simulátoru (`ma_grid.simulate`)
- **Zjištění:** Kopie `strategy_atlas.simulate`, která se liší jen započtením nákladů uvnitř funkce (diff ověřen). Logika je stejná.
- **Stav:** NÍZKÁ PRIORITA – PONECHÁNO

---

## Vedlejší nález pro oblast 1 a 2 (neověřeno do hloubky)
Signál DOGE 1D s hold svíčkou 2026-10-29 objevil skener až 2026-10-30 23:00 UTC (`signals.jsonl`), tedy ≈ 23 h po zavření. Papírový vstup je zavírací cena 0,0754 z 10-29. Cena v době objevení byla ≈ 0,0759 (denní close 10-30 v `predict_input`), rozdíl ≈ 0,06 R. Doporučuji v oblasti 2 prověřit, jestli skener při pozdním objevení neplní za starou cenu.

## Pět nejdůležitějších zjištění těchto oblastí
1. **8.1 / 8.4:** Neexistuje pohled na riziko celého portfolia. 81 % expozice je bez stopu, korelace 0,82 znamená ≈ 1,2 nezávislé sázky. BTC −10 % ≈ −690 USD, přitom součet ztrát na stopech ukazuje jen −80 USD.
2. **9.5:** Přidanou hodnotu desku dnes nelze doložit. A/B nebylo nikdy, n = 8 v jednom režimu, pro rozdíl 0,3 R je potřeba ≈ 360 obchodů. Skupina C (rozhodnutí uživatele) se nezapisuje.
3. **8.2 / 8.3:** Není jasné, co je společný kapitál. `equity.py` sčítá jádro, pyramidu a ensemble do jednoho účtu, limity ale platí po částech. Jeden signál nese až ≈ 2,4 R.
4. **8.7:** Demo OKX neověřuje papír. Chyba v evidenci množství (poplatek v minci) je reprodukovaná, ETH nemá oprávnění, zrcadlení jádra se nikdy nespustilo.
5. **10.2:** Laboratoř počítá náklady 0,05 % bez skluzu a fundingu, jádro 0,15 %. Výsledky čtvrtí proto nejsou srovnatelné a HOLDOUT 2025-07-01 se používá opakovaně.
