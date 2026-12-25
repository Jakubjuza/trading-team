# Audit Agentown Trade City a repozitáře trading-team

**Datum:** 25. 12. 2026 · **Větev:** `claude/agentown-audit-2026-12-25` (z `main` @ `22fd4a56`) · **Režim:** celý systém dál jen papír.

Audit ověřuje správnost, spolehlivost a statistickou důvěryhodnost toho, co už existuje. Nepřidává strategie ani agenty.
Každé podezření ze zadání se ověřovalo na kódu, datech a historii gitu. Domněnka se jako chyba neoznačuje.

**Bez schválení se nic neměnilo:**
- `main`,
- `scanner/config.yaml`, aktivní strategie a rizikové parametry,
- registr strategií,
- demo účet,
- živá databáze Agentownu a naplánované úlohy.

Opravy prokázaných chyb jsou jen v této větvi. Každá má regresní test, který na původním kódu selže a po opravě projde.

Podrobné záznamy s hypotézou, zjištěním, důkazy, závažností, dopadem, rozhodnutím, změnou, ověřením a nejistotami jsou v `reports/agentown_audit/`:

| Soubor | Oblasti |
|---|---|
| `02_ucetnictvi_04_pyramida.md` | 2 účetnictví a exekuce, 4 Pyramida |
| `03_07_metodika_backtest_papir.md` | 3 backtesty a přeučení, 7 backtest × papír |
| `05_degentown.md` | 5 Degentown |
| `06_downtown_dispecer.md` | 6 Downtown a Dispečer fází |
| `08_09_10_riziko_desk_architektura.md` | 8 riziko portfolia, 9 přidaná hodnota desku, 10 architektura |
| tento soubor, sekce 1 | 1 integrita a aktuálnost dat |

**Omezení auditu:**
- Bez přístupu k burzám (OKX, Binance, Kraken a Yahoo jsou ze sandboxu zablokované).
- Offline jsou jen denní close 8 mincí (`research/predict_input/candles/`) a svíčky OKX Downtownu do 7. 11. 2026 (větev `claude/downtown-regimes`).
- Obchod po obchodu se proto nedalo přepočítat všechno. U každého takového místa záznam uvádí, jaká data chybějí.

---

## Pět nejdůležitějších problémů (podle skutečného dopadu)

1. **Výsledky výzkumu (registr, AI Lab, kombinace, Mozek) jsou statisticky nadsazené a HOLDOUT není nedotčený.**
   - HOLDOUT slouží k výběru, řazení i nahrazování strategií. Laboratoř nad ním vybírala 58×, studie kombinací 29 dílů a AI Lab 46 kol.
   - Testovaných variant je kolem 418 000 a na vícenásobné testování se nikde nekoriguje.
   - Náhodná kontrola z 10 opakování má skutečnou hladinu ~12 %, ne 5 %.
   - t-statistiky berou souběžné obchody 8 silně korelovaných mincí jako nezávislé, což je nafukuje ~1,9×.
   - OOS t a HOLDOUT t spolu skoro nesouvisejí (Spearman 0,09).
   - Jediný opravdu nedotčený test (Future B) dal všem 10 vybraným strategiím Ø R ≤ 0.
   - Papír (živý a stínový, 550 obchodů) dává Ø −0,37 R proti očekávaným +0,26 R. Implementačně se ale papír s backtestem shoduje (37/37).
   - Závěr: chyba v kódu to není. Jde o výběrové zkreslení a přeučení zesílené medvědím trhem, v němž jsou longy.
   - Stav: **METODICKÁ SLABINA** (F1, F3, F4, F5, F13, F16).
2. **Degentown: kalibrace skóre se dívala do budoucnosti a Filtr 85+ nemůže nikdy obchodovat.**
   - Štítek kalibrace bral skóre přepočítané až po rozboru, tedy i v okamžiku, kdy cena zasáhla cíl.
   - S neutrálním momentem klesne pásmo 70–84 z ~85 % TP na ~23 %.
   - Opraveno: skóre se zmrazí při rozboru, staré štítky zůstávají zvlášť jako `legacy_v1` (**OPRAVENO A OTESTOVÁNO**, D1).
   - Kanál držitelů chybí u 100 % štítků, proto skóre nikdy není „úplné“ a strop je ~75 (**CHYBA POTVRZENA**, D3).
   - pump.fun API vrací od ~2. 12. HTTP 530 a nikde se to neoznačuje (**CHYBA POTVRZENA**, D4).
3. **Downtown: poškozená data, Dispečer bez nezávislého testu, Agentown ukazuje stav k 6. 11.**
   - Cache ukládala rozběhnutou svíčku natrvalo. Od 6. 11. je zhruba každá 4. hodinová svíčka neúplná, což zasahuje živý papír všech 11 účtů a vstupy Kronosu.
   - Opraveno spolu s propadem bez bankrotu a s přepočtem obchodů Dispečera přes trezor (**OPRAVENO A OTESTOVÁNO**, DT-01 až 03).
   - Walk-forward Dispečera (+8 146 USDT) není nezávislý. Pravidla i trezor 50 % vznikla na datech celého testovaného období. Při t ≥ 2 místo t ≥ 1 vychází −164 USDT (**METODICKÁ SLABINA**, DT-04).
   - Propad −61,8 % zahrnuje uzamčený trezor, přitom obchodní účet spadl o −98,8 % a zbankrotoval (DT-05).
   - Přenos do kolekce `downtown` nikdy neexistoval (**CHYBA POTVRZENA**, 1.2 / DT-18).
4. **Riziko portfolia se nikde neměří.**
   - Každá část má jen vlastní limity.
   - Průměrná korelace 8 mincí za 90 dní je 0,82 a první hlavní komponenta vysvětluje 85 % rozptylu, tedy asi 1,2 nezávislé sázky.
   - 81 % expozice je bez stopu (Laboratoř s výstupem opačným signálem, ensemble).
   - Jádro a Pyramida sázejí na stejný signál: AVAX short = 2,4 R.
   - „Možná ztráta při zásahu všech stopů“ ukazuje −80 $, ale pohyb BTC o −10 % ≈ −689 $.
   - Stav: **METODICKÁ SLABINA** (8.1–8.4).
5. **Pyramida +8 631 % je správně spočítaná, ale prezentace je zavádějící a provedení optimistické.**
   - Vlastní nezávislý přepočet dal 866/866 stejných obchodů (**OVĚŘENO – BEZ CHYBY**, P1).
   - Výsledek tvoří hlavně skládané riziko 1 % a býčí roky 2017 a 2020–21. Při pevném 1 % by to bylo ≈ +527 %, při riziku desku 0,5 % se skládáním ≈ +1 019 %.
   - Propad se měří jen z uzavřených obchodů; s přeceněním otevřených pozic je ~1,3× horší.
   - Mezera přes stop se plní na stopu a nový stop po přidání se ve stejné svíčce nekontroluje. Pesimistické pořadí srazilo Ø R z 1,98 na 0,73 (horní mez, rozhodnou až 1H data).
   - Riziko 1 % není strop ztráty, protože přidáním naroste až na ~3 R.
   - Stav: **METODICKÁ SLABINA** (P2, P3, P5–P8).

Mimo pět hlavních bodů:
- **Věštírna** měřila výnos od podkladu starého 2–3 dny. Horizont tak obsahoval dny, které agent už viděl. Opraveno dřív, než se vyhodnotila první predikce (1.5).
- **Přidaná hodnota AI desku** se zatím změřit nedá. Desk vydal 10 verdiktů a ani jednou A/B. Mechanické provedení stejných signálů dalo +1,27 R na obchod (8 obchodů, všechno shorty jednoho poklesu). K rozlišení rozdílu 0,3 R je potřeba ~360 obchodů na skupinu (9.3–9.5).

---

## Provedené opravy (větev `claude/agentown-audit-2026-12-25`)

| Commit | Oprava | Test (padá před / projde po) |
|---|---|---|
| `bc00b42f` | `scanner/equity.py`: po T1 přecenit jen zbytek pozice, ne celou (B2; `equity_log.jsonl` nadsazen až o ~250 $, historie logu se nepřepisuje) | `tests/test_equity.py` |
| `7ed472d3` | `degen/city.py`: kalibrace bere skóre zmrazené při rozboru (`freeze_score`, štítky v2 s mintem, časem a MC rozboru); staré štítky v `calibration.legacy_v1` (D1) | `degen/tests/test_calibration_leak.py` |
| `a85efb36` | `research/downtown.py`: do cache jen uzavřené svíčky + nový klíč cache v2 (jednorázové stažení znovu); max. propad včetně bankrotu; `downtown_dispatch.py`: obchody bez trezoru (DT-01–03) | 3 testy v `tests/test_downtown.py` |
| `e2d09b88` | `research/ai_lab.py`: bez povinného Testu v čase (od kola 18) se kandidát nepřidá – dřív takto vstoupily ai18, ai24, ai35 (F15) | `tests/test_ai_lab_time_gate.py` |
| `c5025004` | `research/experiments/strategy_atlas.py`: obchod s rizikem < 0,1 % ceny (rozpadlé ATR na nulových svíčkách, R až 10^26) se nepočítá (F2) | `tests/test_atlas_min_risk.py` |
| `68e81f6e` | `scanner/evaluate.py`: SKIPPED (zastaralý signál bez analýzy) není „zamítnuto (C/NO_TRADE)“ (9.4) | `tests/test_factsheet.py` |
| `08f024fe` | `research/predictions.py`: výnos se měří od close známého při vzniku predikce, ne od starého `price` (1.5) | `tests/test_predictions.py` |

Celá sada: **255 passed** (`tests/` 237 + `degen/tests/` 18), před auditem 243 (226 + 17), tedy 12 nových regresních testů.

Po sloučení do `main`:
- Downtown jednou znovu stáhne historii (nový klíč cache). Živý papír se přepočte z čistých dat a změní se, což je záměr.
- Atlas změní výsledky jen u ~342 řádků s rozpadlým ATR. Dopad na výběr potvrdí až jeho nový běh.
- Kalibrace Degentownu začne od nuly ve verzi v2, staré štítky zůstanou vidět zvlášť.

---

## Oblast 1 – Integrita a aktuálnost dat

### 1.1 Kolekce Agentownu a jejich skutečné zdroje
- **Hypotéza:** Každá kolekce má funkční zdroj a přenos.
- **Zjištění:**
  - 8 z 11 kolekcí má funkční zdroj i přenos.
  - `downtown` stojí od 6. 11. 2026.
  - `future` a `liquidity` jsou prázdné.
- **Důkazy:** `db_list` všech kolekcí 25. 12. 2026; seznam naplánovaných úloh; `.github/workflows/*.yml`.

  | Kolekce | Zdroj v repozitáři | Přenos | Poslední zápis |
  |---|---|---|---|
  | positions | `research/positions.json` (skener) | úloha „Agentown – otevřené pozice“, každou hodinu | 25. 12. 12:26 |
  | strategies | `research/registry.json` | „Agentown – aktualizace z laboratoře“, denně | 25. 12. 04:54 |
  | accounts | `research/city_accounts.json` | dtto | 25. 12. 04:55 |
  | brain | `research/brain.json` | dtto | 25. 12. 04:56 |
  | ailab | `research/ai_lab.json` | dtto | 25. 12. 04:56 |
  | degen | `degen/city.json` | „Degentown – přenos“, každou hodinu | 25. 12. 11:49 |
  | scout | `research/scout.json` | „Draft City – přenos“, každou hodinu | 25. 12. 10:34 |
  | predictions | `research/predict_city.json` | „Věštírna – denní predikce“ | 25. 12. 06:46 |
  | downtown | `research/downtown.json` | **žádný** | 6. 11. 23:16 (jednorázově) |
  | future | `research/future_lab.json` | **žádný** (stránka má snímek z 9. 11.) | – |
  | liquidity | **zdroj neexistuje** | **žádný** | – |
- **Závažnost:** střední. **Stav:** CHYBA POTVRZENA (u tří kolekcí), u ostatních OVĚŘENO – BEZ CHYBY.

### 1.2 Downtown v Agentownu zastaralý
- **Hypotéza:** Data Downtownu v Agentownu jsou aktuální.
- **Zjištění:**
  - V Agentownu je 8 strategií bez živých obchodů. Repozitář má 11 strategií včetně Dispečera, s živými výsledky od 7. 11. (např. Průraz ×25 +2 672 USDT, Kronos ×10 −3 818 USDT).
  - Přenos nikdy nebyl. Komentář v `downtown.yml:5` tvrdí opak. Data v kolekci jsou jednorázové nahrání snímku z commitu `8e00dd74`.
  - Stránka zastaralost **přiznává**: štítek „Zpožděno“ a okno Stav dat. Nic se tedy nevydává za aktuální.
  - Tvar `research/downtown.json` stránce odpovídá u všech 11 záznamů. Dokumenty mají 7,7–17,3 KiB, limit je 256 KiB.
- **Dopad:** Uživatel v Agentownu nevidí 7 týdnů živých výsledků Downtownu ani Dispečera.
- **Rozhodnutí:** Opravit až po schválení, protože jde o živou databázi a naplánovanou úlohu.
  - Postup: nejdřív sloučit DT-01 a nechat Downtown přepočítat z čistých dat.
  - Pak přidat do úlohy „Agentown – aktualizace z laboratoře“ krok: každý záznam z `research/downtown.json → strategies` zapsat jako dokument kolekce `downtown` (`set` s `if_version`, mazat chybějící), stejně jako u `accounts`.
  - Opravit komentář v `downtown.yml`.
- **Stav:** CHYBA POTVRZENA (neopraveno, čeká na schválení).

### 1.3 Kolekce Future prázdná, stránka používá snímek
- **Zjištění:**
  - `future-lab.yml` se spouští jen ručně (`workflow_dispatch`).
  - `research/future_lab.json` je jednorázový běh z 9. 11. 2026. Snímek ve stránce (`FUT_SNAPSHOT`) je s ním shodný.
  - Okno Stav dat ukazuje stáří s poznámkou „rytmus neuveden“.
  - Výsledek Future B (−98,8 %) je jediný nedotčený test metody (F16). Je to platný historický výsledek, ne zastaralé živé číslo.
- **Rozhodnutí:** Ponechat. Doporučení: v nadpisu čtvrti uvést „jednorázový běh 9. 11. 2026“ a výsledek Future B zapsat do ❌ v `research/knowledge.md`.
- **Stav:** NÍZKÁ PRIORITA – PONECHÁNO.

### 1.4 Čtvrť Likvidita bez dat
- **Zjištění:**
  - Stránka čte kolekci `liquidity` (dokumenty s `coin` a `edges` a dokument `meta`) a také ji používá v okně Pozice („je stop v klastru?“).
  - V repozitáři ani v historii gitu žádný proces taková data nevytváří. Design log k tomu říká: „zdroj Likvidity v repozitáři nenalezen“.
  - Stránka ukazuje prázdný stav. Nic si nedomýšlí, ale vypadá to jako funkce, která existuje.
- **Rozhodnutí:** Rozhodnout. Buď postavit zdroj (order book a likvidace OKX v Actions, kde je síť), nebo čtvrť a sloupec v Pozicích označit „zatím bez zdroje dat“. Data se nesmějí dopočítávat.
- **Stav:** CHYBA POTVRZENA (funkce bez zdroje dat, k rozhodnutí).

### 1.5 Věštírna – aktuálnost podkladů a měření
- **Hypotéza:** Predikce stojí na aktuálních cenách.
- **Zjištění:**
  - `predictions.yml` má cron 05:41 UTC, aby běžel před úlohou „Věštírna“ v 06:37 UTC. Commity dat ale přicházejí ve skutečnosti mezi 11:01 a 13:34 UTC (19.–25. 12.), včas jen 18. 12. (06:46).
  - Úloha proto čte včerejší snímek. Close v podkladu je o 2–3 dny starší než predikce: 19. 12. → close 16. 12., 25. 12. → close 23. 12.
  - Agent přitom čte aktuální cenu z webu. Například SOL 19. 12. byla už +8,3 % nad podkladem.
  - `resolve()` měřil výnos od tohoto starého `price`. Horizont 7 dní tak zahrnoval i dny, které agent viděl (únik budoucnosti).
  - 21. 12. chybí predikce úplně. Data 21. 12. dorazila, takže nejspíš běh úlohy selhal; log úlohy je potřeba ověřit.
- **Změna:**
  - `resolve()` bere jako základ close svíčky uzavřené o půlnoci dne vzniku. Když chybí, zůstává `price`.
  - Výsledek nově obsahuje `start_price`.
  - Vyhodnoceno bylo zatím 0 predikcí (první horizont uplyne 26. 12.), takže se žádná historie nepřepisuje.
- **Ověření:** Nový test `test_resolve_measures_from_close_known_at_creation_not_stale_input` na původním kódu selže, po opravě projde všech 10 testů Věštírny.
- **Navrženo (schválení):** Posunout úlohu „Věštírna“ na ~14:00 UTC, po dobíhajícím snapshotu, nebo v ní zkontrolovat stáří podkladu a starý podklad v predikci označit.
- **Stav:** OPRAVENO A OTESTOVÁNO (měření). Příčina v plánování: CHYBA POTVRZENA, čeká na schválení.

### 1.6 Počet strategií v registru a v Agentownu
- **Zjištění:**
  - `research/registry.json`: 42 strategií (35 papír, 7 vyřazeno). Kolekce `strategies`: 42 dokumentů se stejnými stavy.
  - AI Lab: stránka 15 položek = 4 základní + vítěz evoluce + 10 AI strategií (limit registru AI Labu 10). Sedí.
- **Stav:** OVĚŘENO – BEZ CHYBY.

### 1.7 Skutečné intervaly spouštění oproti dokumentaci
- **Zjištění** (podrobná tabulka v `08_09_10_…md`, 10.1):
  - Sedí: skener (~60 s přes řetěz, výpadky až 6 h), Degentown (smyčka ~30 s, ukládá každých 15 min; cron 2 h je jen spouštěč), laboratoř, predikce a mentor.
  - Nesedí: Downtown a Draft City mají cron 4 h, ale běží reálně každých 5–13 h (zpožďování plánovače GitHub Actions). Data Věštírny viz 1.5.
  - `research/mood_digest.md` a `research/ai_digest.md` nebyly nikdy commitnuté. `research/ai_watch.md` je naposledy z 29. 11.
- **Rozhodnutí:** Okno Stav dat počítá zpoždění jako 1,5× rytmus + 1 h, takže skutečné výpadky ukáže. Dokumentaci v CLAUDE.md doplnit o „cron je jen záloha“. Digesty prověřit v logu úloh.
- **Stav:** VYŽADUJE DALŠÍ DATA (logy úloh a Actions).

### 1.8 Časové značky, pásma, duplicity, neúplné aktualizace
- **Zjištění:**
  - Stránka pracuje s polem `updated` v UTC, naplánované úlohy s Europe/Prague. Převody jsem ověřil (07:37 Praha = 06:37 UTC v zimě).
  - Problémy:
    - Pole `time` ve verdiktech píše agent a není spolehlivé: ETH a SOL mají stejnou značku. Spolehlivý je čas commitu, podle něj verdikt vždy předchází výsledku (9.2).
    - Neúplné hodinové svíčky v Downtownu, opraveno (DT-01).
    - Stejný mint může mít v kalibraci Degentownu dva štítky. Nové štítky v2 nesou mint, takže to půjde změřit (D8).
    - Pyramida v jádru zachytila signál DOGE 29. 10. až 23 h po uzavření svíčky, ale plnila za starý close (≈0,06 R).
- **Stav:** METODICKÁ SLABINA (kromě opraveného DT-01).

---

## Souhrn oblastí 2–10 (detail v `reports/agentown_audit/`)

| Oblast | Hlavní zjištění | Stavy |
|---|---|---|
| **2 Účetnictví** | Účty 1 000 / 5 000 / 10 000 $ jsou legitimně oddělené: 10 000 $ = účet desku s 0,5 % = 50 $/R, 5 000 $ = kniha ensemblu, 1 000 $ = normalizovaný účet Agentownu s 1 % skládaně. Na stránce ale chybí popisek, takže tentýž obchod je jednou 50 $/R a jednou 10 $/R se skládáním (B1). `equity.py` po T1 přeceňoval celou pozici (B2, opraveno). Účet desku sčítá denní vstup, vstup z nižšího TF a Pyramidu na stejném signálu (SOL 29. 10.: 18,5 R z jedné příležitosti, B4). Laboratoř počítá 0,05 % na stranu a vstup na další otevření, jádro 0,15 % a vstup na close (B5) | OVĚŘENO B1, B3 · OPRAVENO B2 · SLABINA B4–B6 |
| **3 Backtesty** | Bez look-ahead; časové hranice jsou ve všech modulech stejné (F6, F19). HOLDOUT kontaminovaný opakovaným výběrem (F3), ~418 000 testů bez korekce, DSR prototypu H17 ≤ 0,10 (F4). Náhodná kontrola p95 z 10 opakování má hladinu ~12 % (F1); t nafouknuté korelací (F5). Mince vybrané podle dnešních přeživších (F7). Kontrola sousedních parametrů sousedy jen přidává jako kandidáty, nefiltruje (F8). Náklady bez skluzu a fundingu (F11). Pravidlo vyřazení se kvůli pojistce < 15 živých obchodů nikdy nespustí (F14). AI Lab přidával strategie bez Testu v čase (F15, opraveno). Rozpadlé ATR (F2, opraveno) | SLABINA F1, F3–F5, F7–F10, F13, F16–F18 · CHYBA F14 · OPRAVENO F2, F15 · OVĚŘENO F6, F12, F19, F20 |
| **4 Pyramida** | Viz bod 5 nahoře. Signál na uzavřené svíčce, test i papír používají stejnou simulaci (P1, P4). Funding u shortů chybí (P12). Data testu z yfinance s posuvným oknem nejdou reprodukovat (P10). Papír zatím test nereplikuje, shoduje se 1 obchod (P11) | OVĚŘENO P1, P4, P7 · SLABINA P2, P3, P5, P6, P8, P12 · DATA P11 |
| **5 Degentown** | Viz bod 2 nahoře. Rozbory běží jen 00–05 UTC (denní limit RPC, D5). Žádný účet nekupuje podle pásma skóre pod 85, takže „rozpor kalibrace × papír“ je zčásti mylný předpoklad. Náklady 10–25 % za obchod vlivem pevného poplatku na malých pozicích (D9, D10). Mrtvé coiny končí jako TIME místo SL (D7) | OPRAVENO D1 · CHYBA D3, D4 · SLABINA D5, D6b, D9, D10, D13 · DATA D2, D7, D8 · OVĚŘENO D6a, D11, D12 |
| **6 Downtown** | Mechanika páky, izolované marže, likvidace na high/low, vkladů a čistého výnosu je správná (DT-06–08, DT-10). Funding je pevně 0,01 %/8 h a likvidace se počítá ze spotu, ne z mark price (DT-09). Benchmark BTC ×3 od 1. 7. 2023 (+3 359) v reportu Dispečera chybí (DT-11). squeeze10 a rot_w3 měly živé obchody z doby před svým vznikem (DT-14, opraveno se souhlasem uživatele: živý papír od 8. 11.) | OPRAVENO DT-01–03, DT-14 · SLABINA DT-04, 05, 11, 15–17 · CHYBA DT-18 (přenos doplněn do úlohy) · DATA DT-09 |
| **7 Backtest × papír** | Papír a backtest používají stejný motor a náklady, dřívější audit papíru našel shodu 37/37. Ztráta na papíře (550 obchodů, Ø −0,37 R) je významná i po shlukování podle dne (z −3,6). Vysvětluje ji směr (longy −0,74 R, shorty +0,47 R) v poklesu všech mincí o 31–40 %, výběrové zkreslení a korelace (až 21 obchodů na jedné svíčce). Režimový filtr nezabral (F9, F13). Obchod po obchodu ověří až oprava `paper_audit.py` a běh v Actions | OVĚŘENO F12 · SLABINA F13 · DATA (úplnost signálů) |
| **8 Riziko portfolia** | Viz bod 4 nahoře. `risk-manager.md` čte `scanner/state.json`, který je v gitignore a v repozitáři neexistuje (8.5). Zrcadlení ensemblu na demo OKX nepočítá s poplatkem v koupené minci, takže prodeje padaly na InsufficientFunds (SOL, LINK; 8.7, opraveno se souhlasem uživatele + log `ensemble_skip`) | SLABINA 8.1–8.4 · OPRAVENO 8.7 · CHYBA 8.5 (neopraveno) · NÍZKÁ 8.6 |
| **9 Přidaná hodnota desku** | Skener mechanicky obchoduje každý signál bez ohledu na verdikt, takže skupina A už existuje (outcomes.jsonl). Skupina B je předem zapsaná jako H12, H19 a H23 v knowledge.md. Rozhodnutí uživatele (C) se nikde nezapisuje. Nezaznamenává se jistota oddělení ani kandidáti zamítnutí filtry skeneru. SKIPPED se počítalo jako zamítnutí (opraveno) | OVĚŘENO 9.2 · OPRAVENO 9.4 · SLABINA 9.1 · DATA 9.3, 9.5 |
| **10 Architektura** | Několik simulátorů implementuje stejnou metodiku jinak: náklady, vstup na close × na další open, tři různá data HOLDOUT (10.2). Pravděpodobně nadbytečné AI běhy: verdikty desku 5× denně při ~1 signálu za 6 dní, hodinový přenos Draft City při změně dat ~každých 6 h, denní republikace designu (10.3, potřebuje logy) | SLABINA 10.2 · DATA 10.1, 10.3 · NÍZKÁ 10.4 |

---

## Rozhodnutí uživatele (25. 12. 2026)

Schváleno a provedeno:
- sloučení větve do `main` (pull request),
- přenos Downtownu do Agentownu jako nový krok úlohy „Agentown – aktualizace z laboratoře“ (1.2),
- posun úlohy „Věštírna“ na 15:07 Praha = 14:07 UTC (1.5),
- oprava poplatku na demu ensemblu (8.7, `scanner/ensemble.py`, test v `tests/test_ensemble.py`),
- živý papír squeeze10 a rot_w3 od 8. 11. 2026 (DT-14, `live_start` v `research/downtown.py`, test v `tests/test_downtown.py`). Původní hodnoty zůstávají v historii gitu (`research/downtown.json` před tímto commitem).

Otevřené:
1. **Likvidita** (1.4) – uživatel chtěl Binance; Binance blokuje americké adresy runnerů GitHub Actions, proto se souhlasem uživatele zdroj z veřejného API OKX: `research/liquidity.py` + `.github/workflows/liquidity.yml` (každou hodinu) → `research/liquidity.json`, přenos do kolekce `liquidity` v úloze „Agentown – otevřené pozice“. Odhad likvidací je model (popsaný v hlavičce skriptu), skutečné likvidace za hodinu jsou z OKX.
2. **Pravidlo vyřazení v registru (F14)** – zatím beze změny; uživatel nechce vyřazovat bez dostatečného vzorku.
3. **Metodické doplňky** (doporučené pořadí podle přínosu a ceny, detail v F-sekci „Doporučení“):
   1. Papír po datu přidání brát jako jediný nedotčený test: živé i stínové obchody, chyba po dnech, pevný horizont.
   2. Shlukovaná chyba nebo blokový bootstrap v t-statistikách a ve fitness evoluce.
   3. Jeden log všech testovaných hypotéz napříč moduly.
   4. DSR a Holm/BH jen jako popisný štítek, ne jako nová brána.
   5. Náhodná kontrola s víc opakováními nebo blokovými posuny a správně uvedená hladina.
   - PBO, walk-forward a SPA mají vůči ceně malý přínos, protože přeučení už přímo ukazují F3 a Future B.
   - Všechno jako oddělený experiment, ne jako změna pravidel.
4. **Riziko portfolia** – jen měřit, limity zatím ne:
   - jeden řádek v `/pozice` a ve Stavu města s hrubou a čistou expozicí, ztrátou při −10 % BTC a podílem bez stopu,
   - rozlišit, které účty jsou společný kapitál desku (jádro + Pyramida + ensemble) a které samostatný experiment (Laboratoř, Downtown, Degentown).
5. **A/B/C desku** – bez nové infrastruktury:
    - B = A × `risk_multiplier` verdiktu,
    - C = append-only `research/user_decisions.jsonl` z existující ankety v Telegramu,
    - srovnání na Ø R ± CI (bootstrap po dnech signálu), ΣR a max. propadu.
    - Rozlišit to půjde realisticky až za několik let (síla testu).

## Zbývající nejistoty
- **Bez 1H nebo OHLC svíček nelze rozhodnout:**
  - skutečný dopad pořadí uvnitř svíčky u Pyramidy (P5),
  - kontrola papíru s backtestem obchod po obchodu (F12, P11),
  - dopad rozpadlého ATR na výběr atlasu (F2).
- **Bez historie fundingu a mark price z OKX** nelze ověřit Downtown a shorty jádra (DT-09, P12).
- **Starou kalibraci Degentownu nelze přepočítat**, štítky v1 nemají mint ani skóre z rozboru (D2). Nová v2 potřebuje ≥ 100 štítků na pásmo.
- **Logy naplánovaných úloh** (chybějící predikce 21. 12., digesty) audit neviděl.

*Jen papír, nejde o finanční poradenství. Strategie se mění jen po testu, nikdy podle rady.*
