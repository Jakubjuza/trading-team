# Audit Degentown (Degen City) – kalibrace skóre a papírové účty

> Poznámka (25. 12. 2026): detailní záznam auditu, souhrn je v `reports/agentown_audit.md`. Opravy označené „OPRAVENO A OTESTOVÁNO“ jsou zapsané ve větvi `claude/agentown-audit-2026-12-25` (do `main` až po schválení). Cesty do `/tmp/…/scratchpad` odkazují na ověřovací skripty dočasného prostředí auditu – v repozitáři nejsou.


Datum: 2026-12-25 · větev `claude/agentown-audit-2026-12-25` · auditor: nezávislá kontrola, repozitář jen ke čtení.
Všechny skripty a výstupy jsou v `/tmp/claude-0/-home-claude-trading-team/e21b0869-17e9-57f4-8be6-ff983d6f5d02/scratchpad/audit/degen/`
(`an1.py` rozbor štítků, `an2.py` rozbor obchodů, `hist.py` historie city.json, `stack.py` skóre z okamžiku rozboru napříč gitem,
`demo_leak.py` ukázka chyby, `repo/` opravená kopie, `orig/` nezměněná kopie s novým testem, `fix_calibration_leak.diff`, `test_calibration_leak.diff`).
Bez přístupu k síti – příčiny výpadků zdrojů nešlo ověřit živě.

Zdroje dat auditu: `degen/persist.json` (3 000 posledních štítků, 13. 12. 04:52 – 25. 12. 05:38 UTC), `degen/city.json` (5 000 štítků v kalibraci, stav 25. 12. 12:48),
`degen/trades.jsonl` (690 uzavřených obchodů, z toho 570 motor v2), 3 246 commitů `degen/city.json` (od 23. 11. 2026), kopie dokumentu Agentownu `degen/state`.

---

## Shrnutí – pět nejzávažnějších zjištění

1. **D1 – Kalibrace obsahuje únik budoucnosti (look-ahead).** Do štítku se nezapisuje skóre z okamžiku rozboru, ale skóre přepočítané později (až 15 min věku coinu, případně při bezpečnostní kontrole) z novějších tržních dat – i ve stejném průchodu, kdy cena zasáhla cíl. Ukázka: skóre 33 při rozboru → do kalibrace zapsáno 66, štítek TP. Údaj „70–84 = 87 % TP“ proto nelze brát jako vlastnost skóre. CHYBA – oprava ověřena na kopii.
2. **D3 – Filtr 85+ nemůže nikdy obchodovat.** Kanál „Rozptyl držitelů“ chybí u 100 % štítků (3 000/3 000) a ve všech 54 vzorcích historie od 24. 11., kanál „Čistý tvůrce“ chybí u 100 % štítků od výpadku pump.fun API (HTTP 530 od ~2. 12.). Filtr ale vyžaduje „úplné“ skóre (`complete`), které bez držitelů nejde splnit. Navíc při chybějících kanálech je nejvyšší dosažitelné skóre ~75–85.
3. **D2 – Stará kalibrace (5 000 štítků) nejde zpětně opravit.** Štítky neukládají mint, čas rozboru ani skóre z rozboru. Rozložení skóre ve štítcích se od skóre při rozboru výrazně liší (70–84: 5,7 % štítků vs. 1,3 % rozborů).
4. **D9 – Kalibrace a papír měří něco jiného.** Žádný papírový účet nekupuje podle pásma skóre < 85 (Kopírka, Graduace, Shoda, Opice skóre nepoužívají), takže „rozpor“ v zadání je zčásti mylný předpoklad. Kde papír obchodoval coiny se skóre 70–84, dosáhlo 2× jen 6/23 (26 %), průměr −23,9 %. Náklady v papíru (1,4–1,7 $ na obchod při pozici 5–15 $, tj. 10–25 % kola) kalibrace vůbec nezná.
5. **D5 – Rozbory a štítky vznikají jen 00–05 UTC.** Denní limit veřejného RPC (8 000) se vyčerpá do ~4 h po půlnoci UTC; všech 3 000 štítků má čas 00–05 UTC. Vzorek je časově vychýlený a mimo tato okna nekupuje ani Kopírka/Graduace (bezpečnostní brána potřebuje RPC).

Přehled stavů: CHYBA POTVRZENA 2 (D3, D4) · OPRAVENO A OTESTOVÁNO 1 (D1, ve větvi auditu) · METODICKÁ SLABINA 5 (D5, D6b, D9, D10, D13) · VYŽADUJE DALŠÍ DATA 3 (D2, D7, D8) · OVĚŘENO – BEZ CHYBY 3 (D6a, D11, D12) · NÍZKÁ PRIORITA – PONECHÁNO 2 (D14, D15). Návrh dopředného měření: D16.

---

## D1 – Skóre v kalibraci je přepočítané až po rozboru (únik budoucnosti)

- **Hypotéza:** Skóre se spočítá a neměnně zapíše dřív, než začne okno měření výsledku.
- **Zjištění:** Neplatí. Okno měření začíná při rozboru (`t["analyzed"]`, `t["score_mcap"]`), ale skóre, úplnost, veta i kanály zapsané do štítku se berou z tokenu v okamžiku štítkování – a token se mezitím přepočítává z aktuálních tržních dat.
- **Důkazy:**
  - `degen/city.py:240-246` – rozbor: `analyzed`, `score_mcap`, `rescore()`.
  - `degen/city.py:273-275` – `signals_step` volá `rescore()` v **každém průchodu** (~30 s), dokud je coin mladší než 15 min (`FILTER_MAX_AGE`); `rescore` (`city.py:197-205`) bere `tok["mkt"]` = aktuální nákupy/prodeje 5 min a aktuální MC (kanály flow, momentum, activity, `score.py:32-38`) a znovu skládá veta (sériový tvůrce z pozdějších spuštění, naučená veta z aktuální tabulky, bezpečnostní veta).
  - `degen/city.py:314` – `safety_gate` přepočítá skóre ještě jednou při prvním signálu (i po 15 min).
  - `degen/city.py:383-384` – štítek ukládá `t.get("score")`, `t.get("complete")`, `bool(t.get("vetoes"))`, `t.get("ch")` = **poslední přepočet**, ne stav při rozboru.
  - Pořadí v `run_once` (`city.py:651-657`): `track` (nová cena do `hist`) → `signals_step` (přepočet skóre s touto cenou) → `label_step` (štítek TP, pokud cena ≥ 2× – se skóre, které už pohyb obsahuje).
  - Ukázka na původním kódu (`demo_leak.py`): skóre při rozboru **33**, po zdvojnásobení ceny zapsáno do kalibrace **66**, štítek TP (kanály flow 1,0, momentum 0,65).
  - Data: u 44 mintů, které mají v historii zásobníku (`stack`) dva záznamy (rozbor → pozdější bezpečnostní veto), se skóre změnilo u 39, u 27 o ≥ 5 bodů (např. SANTAPEPE 45 → 70, Anthropug 46 → 60).
  - Data: momentum ve štítcích TP průměr 0,588, SL 0,143; flow TP 0,596, SL 0,288 (`an1.py`). Když se v kalibraci momentum nahradí neutrální hodnotou, pásmo 70–84 klesne ze 80 vzorků s 85 % TP na 13 vzorků s 23 % TP; bez všech tří tržních kanálů je podíl TP plochý (0–49: 32 %, 50–69: 31 %) – „signál“ nesou jen kanály, které se přepočítávají po rozboru.
  - Veto: vzorek padá do koše „veto“ podle vet známých až při štítkování (bezpečnostní kontrola proběhne jen u coinů, které dostaly signál strategie; naučená veta se mění podle průběžné tabulky).
- **Závažnost:** vysoká.
- **Dopad:** Kalibrace na stránce Degentownu a v Agentownu (kolekce `degen`) ukazuje skóre jako silně prediktivní (70–84 ≈ 87 % TP), což je z velké části artefakt. Totéž platí pro „sílu kanálů“ (`calibration.channels`, `city.py:550-558`). Kdokoli by podle toho ladil váhy nebo ručně nakupoval, rozhodoval by se podle zkresleného čísla. Na papírové účty to vliv nemá (ty skóre pro rozhodnutí berou živě v okamžiku signálu, což je legitimní).
- **Rozhodnutí:** Opravit měření (ne váhy ani filtr). Původní štítky zachovat odděleně jako v1 pro srovnání.
- **Změna (jen na kopii, v repozitáři neaplikováno):** `fix_calibration_leak.diff` – nová funkce `freeze_score()` volaná v `analyze_step` hned po `rescore` uloží `score0/complete0/veto0/ch0`; `label_step` zapisuje jen tyto hodnoty a navíc `mint`, `analyzed`, `score_mcap` a `v: 2`; tokeny rozebrané starým kódem (bez `score0`) se do v2 nezapíšou; `calibration()` počítá koše jen z `v == 2` a staré štítky ukazuje zvlášť v `legacy_v1` s vysvětlením. Živé skóre pro signály a obchody se nemění. Rozhraní stránky dostane po nasazení prázdné koše v2 (n = 0), dokud nepřibudou nové štítky – to je správně.
  ```diff
  @@ def analyze_step
           rescore(st, t, now)
  +        freeze_score(t)
  @@ def label_step
  -        st["labels"] = (st["labels"] + [{"t": int(now), "score": t.get("score"), "complete": t.get("complete"),
  -                                          "veto": bool(t.get("vetoes")), "ch": t.get("ch"), "label": lab}])[-5000:]
  +        if "score0" not in t:          # rozebráno starým kódem – skóre z rozboru neznáme, do v2 nepatří
  +            continue
  +        st["labels"] = (st["labels"] + [{"t": int(now), "score": t["score0"], "complete": t["complete0"],
  +                                          "veto": t["veto0"], "ch": t["ch0"], "label": lab, "v": CALIB_V,
  +                                          "mint": t["mint"], "analyzed": int(t["analyzed"]),
  +                                          "score_mcap": round(t["score_mcap"])}])[-5000:]
  ```
  (celý diff včetně `calibration()` a `legacy_v1` v souboru `fix_calibration_leak.diff`)
- **Ověření:** Regresní test `degen/tests/test_calibration_leak.py` (`test_calibration_leak.diff`): rozbor přes `analyze_step` (onchain podvržen), po minutě 2,05× cena a převaha nákupů, `signals_step` + `label_step`. Na nezměněné kopii (`orig/`) test **padá**: `AssertionError: kalibrace zapsala přepočítané skóre 66 místo 33 z rozboru`. Na opravené kopii (`repo/`) `python3 -m pytest degen/tests -q` → **18 passed** (17 původních + nový).
- **Nejistoty:** Jak velkou skutečnou prediktivní sílu skóre má, se ukáže až z nových štítků v2 (viz D16). Momentum může mít i poctivou hodnotu – únik dokazuje, že dnešní číslo je nadsazené, ne že skóre nic neumí.
- **Stav:** OPRAVENO A OTESTOVÁNO (ve větvi auditu)

## D2 – Historickou kalibraci (5 000 štítků) nelze přepočítat

- **Hypotéza:** Původní štítky jde přepočítat se skóre z okamžiku rozboru.
- **Zjištění:** Nejde. Štítek obsahuje jen `t, score, complete, veto, ch, label` (`city.py:383-384`) – žádný mint, čas rozboru ani MC při rozboru; historie cen tokenů se po 4 h maže (`prune`, `city.py:463-473`). Logika štítků je beze změny od prvního commitu 23ccd144 (23. 11.), tj. všech 5 000 štítků je stejně zatížených (verze motoru papíru – pole `engine` – se kalibrace netýká; štítky pole `engine` nemají a restart účtů na motor v2 24. 11. je nesmazal). Okno je klouzavé (posledních 5 000 ve stavu, 3 000 v `persist.json`), nikdy se neresetovalo.
- **Důkazy:** Nepřímé srovnání skóre z okamžiku rozboru (první záznam mintu v `stack` z 1/3 commitů city.json, 1 235 mintů od 13. 12.) se štítky (3 000, stejné období): 0–49: 31,5 % vs. 44,7 %; 50–69: 67,2 % vs. 49,5 %; 70–84: **1,3 % vs. 5,7 %**; max 75 vs. 82; směrodatná odchylka 8,4 vs. 10,5 – štítky jsou roztažené k extrémům, jak odpovídá přepočtu podle výsledku. Obchody spárované se skóre při rozboru: pásmo 70–84 dosáhlo 2× u 3/11 (27 %), průměr −37 % (malý a výběrový vzorek).
- **Závažnost:** střední (důsledek D1).
- **Dopad:** Čísla 87 % / 45 % / 9 % TP nelze použít ani jako výchozí bod.
- **Rozhodnutí:** Ponechat staré štítky jako auditní stopu (v1), nepřepisovat; nová měření jen v2.
- **Změna:** součást D1 (pole `legacy_v1`).
- **Ověření:** `an1.py`, `stack.py` (výstupy výše).
- **Nejistoty:** `stack` pokrývá jen část rozborů (posledních 20 v každém 15min commitu, vzorkováno každý 3. commit); obchody jsou vybrané strategiemi.
- **Stav:** VYŽADUJE DALŠÍ DATA

## D3 – Filtr 85+ je strukturálně vypnutý (skóre nikdy není „úplné“)

- **Hypotéza:** Filtr 85+ neobchodoval, protože kvalitní coiny jsou vzácné.
- **Zjištění:** Filtr podmínkou `complete` (`city.py:250, 277`) vyžaduje on-chain kanály `holders` a `bundle` (+ flow, momentum) (`score.py:68-78`). Kanál `holders` (top 10 držitelů přes `getTokenLargestAccounts`, `onchain.py:131-133`, `sources.py:233-237`) nebyl vyplněn **nikdy**: 0/3 000 štítků, 0 záznamů zásobníku v 54 vzorcích city.json od 24. 11. do 25. 12. `complete` je proto vždy False (0/3 000) a Filtr nemůže koupit bez ohledu na skóre. Strop skóre: chybějící kanál = 0,5 → holders 10, creator 5; sítě jsou kvůli výpadku pump.fun téměř vždy 0 (0,0 u 2 860/3 000). Maximum = 20 + 15 + 10 + 10 + 15 + 5 + 0 = **75**, se sítěmi 0,67 → 82 (pozorované maximum štítků 82, při rozboru 75). Na 85 by bylo potřeba všechny tržní kanály na maximu a plné sítě (10/10), a i pak by skóre bylo neúplné.
- **Důkazy:** `an1.py` (None counts: holders 3000, creator 3000), `hist.py` (sloupec `hold 0` ve všech vzorcích), city.json `sources.rpc_kind = public`, `rpc_used 7991/8000`. Dokumentace to zčásti přiznává (`reports/degen_city.md`, „Známá omezení“: „bez Helius klíče je většina skóre neúplná“), ale stránka i Agentown ukazují účet Filtr 85+ jako běžící strategii s 1 000 $ a 0 obchody bez upozornění, že vstupní podmínka je nesplnitelná.
- **Závažnost:** vysoká (celá „Laboratoř skóre“ za měsíc nic nezměřila).
- **Dopad:** Účet Filtr 85+ a Shoda (část signálů) nemají data; 0 obchodů není informace o kvalitě filtru.
- **Rozhodnutí:** Neměnit práh ani váhy (pravidlo). Doplnit zdroj dat, nebo transparentně označit účet jako „bez dat“.
- **Změna (návrh):** (a) zjistit, proč `getTokenLargestAccounts` na veřejném RPC nevrací data (pravděpodobně omezení veřejného endpointu / limit – ověřit během `degen.probe` v testovacím běhu a zapsat chybu do `sources.rpc_last_error`); (b) zvážit `HELIUS_API_KEY` (dokumentace ho uvádí jako předpoklad plného rozboru); (c) do `city.json` přidat čítač „úplných rozborů za 24 h“ a na stránce u Filtru zobrazit „podmínka úplného skóre nesplněna – chybí data držitelů“. Nic z toho nemění pravidla filtru.
- **Ověření:** výpočet stropu z vah `score.py:4-12` a z dat (`an1.py`).
- **Nejistoty:** Přesná příčina chybějících držitelů bez sítě neověřena.
- **Stav:** CHYBA POTVRZENA

## D4 – Výpadek pump.fun API (HTTP 530) od ~2. 12. mění význam skóre

- **Hypotéza:** Zdroje dat jsou aktuální a výpadky se projevují transparentně.
- **Zjištění:** `city.json → sources["pump.fun"] = "chyba HTTP 530"` ve všech vzorcích od 2. 12. (do 1. 12. „ok“). Objevování jede přes GeckoTerminal, který nedává tvůrce, sítě ani počet odpovědí (`sources.py:98`). Důsledky: kanál `creator` = None u 100 % štítků (před 2. 12. vyplněn u části rozborů), veto „sériový tvůrce“ (`score.py:62`) a znak `serial2` nefungují, kanál sítí spadl téměř na 0, chybí `curve_ata` pro správné vyřazení bonding curve v top 10. Výpadek je vidět v poli `sources`, ale kalibrace míchá dobu před a po výpadku a skóre se dál zobrazuje jako „0–100“ bez označení, že 2 kanály (30 bodů vah) jsou neutrální konstanty.
- **Důkazy:** `hist.py` (sloupce `pump.fun` a `cr`), `sources.py:45-62, 82-99`.
- **Závažnost:** střední.
- **Dopad:** Skóre z různých období není srovnatelné; kalibrace ani stránka to nerozlišují.
- **Rozhodnutí:** Opravit transparentnost (ne pravidla).
- **Změna (návrh):** ukládat do štítku v2 i seznam dostupných zdrojů (`src_ok`), na stránce zobrazit výpadek zdroje u skóre. Případně ověřit, zda pump.fun nezměnil adresu API (mimo audit, bez sítě nelze).
- **Ověření:** data v historii gitu.
- **Nejistoty:** příčina 530 (blokace IP GitHub Actions vs. změna API) neověřena.
- **Stav:** CHYBA POTVRZENA

## D5 – Vzorek kalibrace jen z 00–05 UTC (denní limit RPC)

- **Hypotéza:** Kalibrační vzorky pokrývají celý den.
- **Zjištění:** Neplatí. Veřejné RPC má limit 8 000 dotazů/den (`sources.py:194`), rozbor stojí ~35–40 dotazů a rozpočet se nuluje o půlnoci UTC (`sources.py:195-199`). Rozbory proběhnou jen dokud `rpc.left() ≥ 60` (`city.py:237`). Hodinová statistika 24.–25. 12.: rozbory jen 00–03 UTC (67, 67, 66, 46), jinak 0. Všech 3 000 štítků má čas 00–05 UTC (0: 435, 1: 593, 2: 771, 3: 708, 4: 325, 5: 168). Z ~41 000 nových coinů za 24 h se rozebere ~250 (0,6 %), výběr podle počtu nákupů (`city.py:230`). Totéž blokuje nákupy Kopírky a Graduace mimo okno: `safety_gate` vrací False, když není RPC (`city.py:302-303`), Opice kupuje dál → srovnání s opicí je časově nevyvážené.
- **Důkazy:** `city.json → hourly`, `persist.json → labels[].t`.
- **Závažnost:** střední.
- **Dopad:** Závěry platí jen pro asijskou noc/ráno UTC; denní sezónnost meme coinů se do kalibrace nedostane.
- **Rozhodnutí:** Dál zkoumat; změna rozpočtu je provozní rozhodnutí uživatele.
- **Změna (návrh):** rozložit rozpočet rovnoměrně (např. max `limit/24` dotazů za hodinu) – změní jen vzorkování, ne pravidla; v kalibraci v2 vykazovat i hodinu rozboru.
- **Ověření:** výpočty výše.
- **Nejistoty:** žádné podstatné.
- **Stav:** METODICKÁ SLABINA

## D6a – Survivorship: skórují se jen coiny, které „přežily“?

- **Hypotéza:** Coiny se skórují až poté, co přežily dost dlouho, takže kalibrace vynechá rychlé rugy.
- **Zjištění:** Předfiltr (věk 1,5–12 min, ≥ 12 nákupů za 5 min, nákupy ≥ prodeje, MC ≥ 6 000 $; `city.py:44-45, 227-228`) používá jen data známá v okamžiku rozhodnutí; štítek začíná až od rozboru. Je to definice populace v čase rozhodnutí, ne survivorship. Coiny, které umřou před 90 s, nejsou v populaci, ale nebyly by obchodovatelné ani ve skutečnosti. Rozebrané, ale neoštítkované tokeny se nemažou (`prune`, `city.py:471-472`).
- **Důkazy:** kód výše.
- **Závažnost:** –
- **Dopad:** –
- **Rozhodnutí:** Ponechat.
- **Změna:** žádná.
- **Ověření:** čtení kódu.
- **Nejistoty:** viz D7 (ztráta stavu cache).
- **Stav:** OVĚŘENO – BEZ CHYBY

## D6b – Kalibrace míchá dvě populace (nové coiny vs. graduace) a neúplná skóre

- **Hypotéza:** Koše kalibrace odpovídají populaci, na kterou se filtr používá.
- **Zjištění:** Do rozboru jdou i coiny „právě graduované“ v libovolném věku (`city.py:226`), takže koše míchají coiny ve věku 1,5–12 min a graduace (jiné MC, likvidita, dynamika). Koše nefiltrují `complete` (`city.py:546`), ačkoli Filtr pracuje jen s úplným skóre – dnes jsou všechny vzorky neúplné (D3), takže kalibrace popisuje populaci, kterou Filtr nikdy nekoupí.
- **Důkazy:** `city.py:226-229, 541-549`.
- **Závažnost:** nízká až střední.
- **Dopad:** Přenos kalibrace na Filtr je nepřímý.
- **Rozhodnutí:** V2 štítcích ukládat důvod rozboru (`launch`/`grad`) a vykazovat zvlášť; koš „úplné skóre“ zvlášť.
- **Změna:** návrh (nad rámec minimální opravy D1).
- **Ověření:** čtení kódu.
- **Nejistoty:** podíl graduací ve štítcích neznámý (štítky nemají důvod rozboru).
- **Stav:** METODICKÁ SLABINA

## D7 – Coiny bez ceny (rugy, zmizelý pár) končí jako TIME, ne SL

- **Hypotéza:** Rychle mrtvé coiny jsou v kalibraci započítané jako ztráta.
- **Zjištění:** Štítek se počítá jen z řádků `hist` (`city.py:368-377`); `hist` plní `track` jen pro mince, pro které DexScreener vrátí pár s MC (`city.py:170-186`, `sources.py:175-177`). Když pár zmizí nebo DexScreener nic nevrátí, žádný řádek nevznikne a po 120 min přijde **TIME** (`city.py:378-379`), i když coin fakticky umřel. Kalibrace ignoruje likviditu (papír počítá likviditu < 500 $ jako 0, `paper.py:154-155`; u Opice 36/196 obchodů „likvidita zmizela“). Dále `track` sleduje nejvýš 900 mintů seřazených od nejnovějších (`city.py:169`), stav města mívá 1 000–1 350 tokenů – při přeplnění jako první vypadnou starší rozebrané coiny, kterým se pak přestane plnit `hist` (opět TIME). Mezery mezi běhy workflow (restart, cache) mají stejný efekt. Ve štítcích TIME je `flow` None u 552/911 (data o obchodech chybějí), což tomu odpovídá, ale nedokazuje to.
- **Důkazy:** kód výše; `an1.py`.
- **Závažnost:** střední (systematicky podhodnocuje SL, hlavně u nejhorších coinů).
- **Dopad:** Koše s mnoha mrtvými coiny vypadají lépe, než jsou.
- **Rozhodnutí:** Dál zkoumat.
- **Změna (návrh):** do štítku v2 ukládat počet cenových řádků v okně a čas posledního řádku; štítek bez ceny ≥ 15 min (stejně jako `STALE_EXIT` v papíru) označit „DEAD“ místo TIME; logovat, kolik mintů `track` požadoval a kolik usekl limitem 900.
- **Ověření:** jen čtením kódu; v datech chybí pole, kterým by to šlo spočítat.
- **Nejistoty:** podíl TIME, které jsou ve skutečnosti mrtvé coiny, neznámý.
- **Stav:** VYŽADUJE DALŠÍ DATA

## D8 – Duplicitní měření stejného mintu

- **Hypotéza:** Stejný coin se v kalibraci počítá víckrát.
- **Zjištění:** V rámci jednoho záznamu tokenu se štítek zapíše jednou (`t["label"]`, `city.py:364, 382`). Po smazání (`prune` po 4 h) se ale token může vrátit: `discover` přeskakuje staré coiny jen ze zdroje pump.fun (`city.py:135`), coiny z GeckoTerminalu ne. Nový pool (typicky graduace po > 4 h) → nový záznam → `grad_seen` → nový rozbor (`city.py:226`) → druhý štítek stejného mintu. Protože štítky neukládají mint, výskyt nejde ověřit. V papírových obchodech v2 duplicita mint × strategie není (0), 5 mintů je ve více strategiích (legitimní).
- **Důkazy:** kód výše; `an2.py`.
- **Závažnost:** nízká (pravděpodobně vzácné).
- **Dopad:** malá nadváha graduovaných (spíš úspěšných) coinů.
- **Rozhodnutí:** Doplnit mint do štítku (součást opravy D1), pak spočítat.
- **Změna:** v D1 diffu (`mint`, `analyzed`).
- **Ověření:** po nasazení: `len(labels) - len({x["mint"] for x in labels})`.
- **Nejistoty:** četnost.
- **Stav:** VYŽADUJE DALŠÍ DATA

## D9 – Proč kalibrace „70–84 ≈ 87 % TP“ a papír prodělává

- **Hypotéza:** Účty, které obchodují nižší prahy skóre, prodělávají navzdory kalibraci.
- **Zjištění:** Předpoklad je zčásti mylný: žádný účet nekupuje podle pásma skóre pod 85. Kopírka (chytré peněženky), Graduace, Shoda a Opice skóre jako podmínku nepoužívají (`city.py:279-292, 235-236`), Filtr nekoupil nic (D3). Rozdíl vysvětlují doložitelné faktory:
  1. **únik budoucnosti** v kalibraci (D1) – hlavní;
  2. **jiný vstup:** kalibrace měří od MC v okamžiku rozboru (`score_mcap`), papír kupuje až na další ceně po signálu (≥ 5 s, `paper.py:105`) a za efektivní MC včetně dopadu a poplatků (`paper.py:113-114`);
  3. **náklady:** kalibrace je hrubá; papír platí 1,25 % + 1 % na stranu a 0,40 $ za transakci (`paper.py:21-23`). Skutečně účtované náklady (vč. skluzu): Kopírka 169,58 $ / 113 obchodů, Graduace 446,13 $ / 256, Opice 266,65 $ / 196 – 1,4–1,7 $ na obchod při mediánu pozice 5,5–14,6 $, tj. **10–25 % na kolo**. Pevný poplatek 0,80 $ za kolo roste relativně, jak účet a s ním pozice (2 % účtu) klesá. Graduace by bez nákladů byla v plusu (−268,7 $ + 446,1 $ ≈ +177 $), Kopírka i Opice by prodělaly i tak;
  4. **jiné výstupy:** TP v kalibraci = „+100 % dřív než −40 %“; papír prodá ½ na +100 % a zbytek trailingem / break-even (`paper.py:157-166`), takže TP štítek ≠ zisk;
  5. **likvidita:** kalibrace bere MC z DexScreeneru bez ohledu na likviditu, papír počítá prodej přes hloubku poolu a likviditu < 500 $ jako 0 (`paper.py:48-66, 154-155`).
  Kde papír coin se skóre 70–84 (skóre v okamžiku příkazu, bez úniku) přece koupil, dosáhl vrchol ≥ 2× ceny vstupu jen **6 z 23** (26 %), průměrný výsledek −23,9 %; jediný obchod se skóre ≥ 85 (Graduace) −102 %. Opice (náhodný vzorek předfiltru): 2× dosáhla 30/196 (15 %), přitom celkový podíl TP ve štítcích je 34 %.
- **Důkazy:** `an2.py`, city.json `accounts[].fees`, kód výše.
- **Závažnost:** vysoká pro interpretaci (ne chyba účetnictví papíru – motor v2 počítá konzistentně).
- **Dopad:** Kalibrace v současné podobě nemůže sloužit jako odhad očekávané hodnoty obchodu.
- **Rozhodnutí:** Neměnit pravidla účtů; opravit měření (D1) a měřit čistý výsledek dopředu (D16).
- **Změna:** viz D1, D16.
- **Ověření:** výpočty výše.
- **Nejistoty:** n = 23 je malé a výběrové (Graduace/Kopírka).
- **Stav:** METODICKÁ SLABINA

## D10 – Náklady ve vztahu k velikosti pozice

- **Hypotéza:** Náklady v papíru jsou realistické a nedeformují srovnání strategií.
- **Zjištění:** Modelování nákladů je rozumné (pool, poplatky, MEV), ale kombinace pevné TX 0,40 $ a pozice 2 % klesajícího účtu (min. 5 $, `paper.py:17-19`) dělá z nákladů dominantní složku výsledku (D9, bod 3) a výsledky jsou závislé na cestě – účet, který jednou prodělal, platí relativně víc. Rozdíl mezi strategiemi tak zčásti měří náklady, ne výhodu signálu.
- **Důkazy:** `paper.py:85-89, 104-124`; city.json `fees`.
- **Závažnost:** střední.
- **Dopad:** Hodnocení „strategie X porazila opici“ je citlivé na velikost účtu.
- **Rozhodnutí:** Pravidla neměnit. Doplnit vykazování hrubého výsledku (před náklady) a výsledku v % na obchod vedle stavu účtu.
- **Změna:** návrh (jen výstup, žádná změna obchodování).
- **Ověření:** výpočty z city.json.
- **Nejistoty:** skutečné poplatky priority/Jito se mění s vytížením sítě.
- **Stav:** METODICKÁ SLABINA

## D11 – Výpočet TP/SL/TIME (prahy, řada, pořadí)

- **Hypotéza:** Bariéry jsou spočítané špatně (prahy, pořadí, cena z okamžiku před rozborem).
- **Zjištění:** Prahy odpovídají popisu (`LABEL_TP 2.0`, `LABEL_SL 0.6`, `LABEL_MIN 120`, `city.py:51`, text `calibration.rule`). Měří se na MC z DexScreeneru vzorkované ≥ 60 s (`city.py:185`), řádky před rozborem se přeskakují (`city.py:370`, řádek ze stejného průchodu má `int(now) < analyzed` a vynechá se – žádný únik), první dotek v časovém pořadí, TP se kontroluje před SL u stejného řádku (jeden bod nemůže splnit oba). `hist` drží 200 řádků (~200 min > 120 min okna). Omezení: jde o snímky po minutě, ne o intrabar extrémy – dotek mezi snímky se neuvidí (týká se TP i SL symetricky); asymetrické bariéry (+100 % / −40 %) dávají i náhodné procházce v log-ceně podíl TP jen ~42 % – srovnání proti opici/základu je proto nutné.
- **Důkazy:** kód výše.
- **Závažnost:** –
- **Dopad:** –
- **Rozhodnutí:** Ponechat (problémy dat řeší D7).
- **Změna:** žádná.
- **Ověření:** čtení kódu; regresní test D1 projde TP větví.
- **Nejistoty:** minutové vzorkování.
- **Stav:** OVĚŘENO – BEZ CHYBY

## D12 – Přenos do Agentownu

- **Hypotéza:** Dokument `degen/state` v Agentownu neodpovídá repozitáři.
- **Zjištění:** Kopie dokumentu (`updatedAt 2026-12-25T11:49:47Z`, `data.updated 11:41:13`) je **bajtově shodná** s `degen/city.json` v commitu 63a2bbc1 (11:41:21). Zpoždění ~1 h odpovídá hodinové úloze přenosu.
- **Důkazy:** porovnání skriptem (všechny klíče shodné).
- **Závažnost:** –
- **Dopad:** –
- **Rozhodnutí:** Ponechat.
- **Změna:** žádná.
- **Ověření:** porovnání JSON.
- **Nejistoty:** jen jeden snímek.
- **Stav:** OVĚŘENO – BEZ CHYBY

## D13 – Kontrolní opice není plně srovnatelná

- **Hypotéza:** Opice je férový základ pro ostatní účty.
- **Zjištění:** Opice kupuje v okamžiku předfiltru (často před rozborem, `city.py:235-236`), bez bezpečnostní brány (`city.py:315-316`) a i mimo okno RPC (D5), ostatní účty po rozboru, s bránou a jen v okně RPC. Měří tedy „náhodný coin bez kontroly“, ne „náhodný coin za stejných podmínek“. Záměr (měřit i přínos bezpečnostní kontroly) je zdokumentovaný, ale porovnání „strategie vs. opice“ míchá dva efekty.
- **Důkazy:** kód výše; Opice 36/196 obchodů „likvidita zmizela“.
- **Závažnost:** nízká až střední.
- **Dopad:** Přínos signálu a přínos bezpečnostní brány nejdou oddělit.
- **Rozhodnutí:** Neměnit Opici; případně jako samostatnou variantu přidat „opici s bránou“ (dopředné měření, ne náhrada).
- **Změna:** návrh.
- **Ověření:** čtení kódu.
- **Nejistoty:** –
- **Stav:** METODICKÁ SLABINA

## D14 – Nesoulad dokumentace u výstupu „bez dat“

- **Hypotéza:** Dokumentace odpovídá kódu.
- **Zjištění:** `reports/degen_city.md` (sekce „Pět papírových účtů“) uvádí „Bez cen 15 min → výstup za 30 % poslední ceny“, kód počítá 0 (`paper.py:168-169`, `zero=True`); sekce Motor v2 téhož souboru správně píše „počítá se jako 0“. Kód je konzervativnější, chyba jen v textu.
- **Závažnost:** nízká.
- **Rozhodnutí / Změna:** opravit větu v dokumentaci při příští úpravě.
- **Důkazy / Ověření:** citace výše.
- **Dopad:** žádný na výsledky.
- **Nejistoty:** –
- **Stav:** NÍZKÁ PRIORITA – PONECHÁNO

## D15 – Pomalý přírůstek a ztráta stavu při výpadku cache

- **Hypotéza:** Při ztrátě cache se ztratí rozpracovaná měření.
- **Zjištění:** `persist.json` ukládá tokeny jen s otevřenou pozicí (`city.py:639`) a jen každých 10 průchodů (`city.py:680-681`); při ztrátě cache zmizí rozebrané, ještě neoštítkované coiny (≤ 2 h práce) – nezkresluje to koše, jen ubírá vzorky. Do kalibrace v1 se při obnově z `persist.json` vrací jen 3 000 štítků (místo 5 000).
- **Závažnost:** nízká.
- **Rozhodnutí:** Ponechat.
- **Změna / Důkazy / Ověření:** čtení kódu `city.py:58-67, 632-640`.
- **Dopad:** menší vzorek po výpadku.
- **Nejistoty:** četnost ztrát cache neznámá.
- **Stav:** NÍZKÁ PRIORITA – PONECHÁNO

## D16 – Návrh: samostatné dopředné měření po pásmech skóre (neexistuje)

- **Hypotéza:** Dopředné papírové měření podle pásem skóre už existuje.
- **Zjištění:** Neexistuje. Účty kupují podle jiných pravidel, Filtr nemá data, kalibrace je hrubá a zatížená únikem. Nový účet za každé pásmo by byl zbytečná nová vrstva.
- **Návrh (bez změny filtru a vah, předem stanovené):**
  1. Nasadit opravu D1 (štítky v2 se zmrazeným skóre, mintem a časem rozboru).
  2. Ke každému štítku v2 dopočítat ze stejného `hist` „papírově ekvivalentní“ čistý výsledek: vstup na prvním řádku po rozboru, poplatky `FEE + EXTRA` na stranu a 2× `TX_USD` na pozici 20 $, výstupy podle `paper.RULES["default"]` – sdílené funkce `paper.py`, žádný nový účet.
  3. Předem stanovené vyhodnocení: koše 0–49 / 50–69 / 70–84 / 85+ / veto zvlášť pro „nový coin“ a „graduaci“, podíl TP s 95% Wilsonovým intervalem (`postmortem.wilson_low` už existuje) a průměrný čistý výsledek; závěr až při ≥ 100 štítcích v2 v koši; srovnání s celkovým průměrem v2 a s Opicí. Žádné ladění vah podle výsledků – případná nová váha jen jako další oddělená varianta měřená znovu dopředu.
- **Stav:** návrh (bez stavového záznamu chyby).

---

## Soubory

- Oprava: `/tmp/claude-0/-home-claude-trading-team/e21b0869-17e9-57f4-8be6-ff983d6f5d02/scratchpad/audit/degen/fix_calibration_leak.diff`
- Regresní test: `/tmp/claude-0/-home-claude-trading-team/e21b0869-17e9-57f4-8be6-ff983d6f5d02/scratchpad/audit/degen/test_calibration_leak.diff` (soubor `degen/tests/test_calibration_leak.py` v `repo/`)
- Opravená kopie (18 passed): `/tmp/claude-0/-home-claude-trading-team/e21b0869-17e9-57f4-8be6-ff983d6f5d02/scratchpad/audit/degen/repo/`
- Původní kód + nový test (test padá 66 ≠ 33): `/tmp/claude-0/-home-claude-trading-team/e21b0869-17e9-57f4-8be6-ff983d6f5d02/scratchpad/audit/degen/orig/`

Jen papírové měření. Žádná změna produkčního nastavení, účtů, prahů ani vah nebyla v repozitáři provedena.
