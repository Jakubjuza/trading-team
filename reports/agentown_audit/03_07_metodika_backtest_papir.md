# Audit metodiky výzkumu (oblast 3) a mezery backtest × papír (oblast 7)

> Poznámka (25. 12. 2026): detailní záznam auditu, souhrn je v `reports/agentown_audit.md`. Opravy označené „OPRAVENO A OTESTOVÁNO“ jsou zapsané ve větvi `claude/agentown-audit-2026-12-25` (do `main` až po schválení). Cesty do `/tmp/…/scratchpad` odkazují na ověřovací skripty dočasného prostředí auditu – v repozitáři nejsou.


Stav repozitáře: větev `claude/agentown-audit-2026-12-25`, HEAD `22fd4a56` (25. 12. 2026). Repo jen čteno; všechny skripty
a pokusné opravy jsou v `scratchpad/audit/method/` (kopie repa `repo/`). Žádná síť na burzy – svíčky OHLC nejsou offline
k dispozici (jen denní close v `research/predict_input/candles/`), proto se atlas ani papír nedal znovu přepočítat od svíček.

Skripty a výstupy auditu:
- `analyze.py` → `analyze_out.txt` (hladina testu p95, atlas, combo, registr, papír × backtest, deflace, součty testů)
- `promo_sim.py` (falešné povýšení „papír → ověřeno“)
- `fix_min_rf.diff` + `repo/tests/test_atlas_min_risk.py` (oprava F2)
- `fix_ai_time_gate.diff` + `repo/tests/test_ai_lab_time_gate.py` (oprava F15)
- celá sada testů na kopii s oběma opravami: **231 passed** (původně 226 + 5 nových testů: `test_atlas_min_risk.py` 2, `test_ai_lab_time_gate.py` 3).

Shrnutí čísel, na která se dál odkazuji (vše z `analyze_out.txt`):
- testů celkem ≈ **418 000** (atlas 42 048, mřížka MA 27 648, combo 4 945, AI Lab 4 340 + 46 kol × ~4 350 = 200 272, Future A 46 395, Future B 92 746), bez jakékoli korekce na vícenásobné testování;
- v atlasu je pořadí OOS t → HOLDOUT t téměř náhodné: **Spearman 0,087** (combo dokonce −0,10); kombinace vybrané jen podle IS + OOS si v HOLDOUT drží **14 %** své OOS výhody (Ø OOS +0,53 R → Ø HOLDOUT +0,07 R, n 824);
- papír (živě + stínově, 550 uzavřených obchodů, 28. 10.–25. 12. 2026): Ø **−0,37 R**; long −0,74 R (381), short +0,47 R (169); všech 8 mincí v okně −31 až −40 %.

---

## F1 – Náhodná kontrola „nad p95“ z 10 opakování má skutečnou hladinu ~12 %, ne 5 %

- **Hypotéza:** „OOS i HOLDOUT nad 95. percentilem vlastní náhody“ odpovídá falešnému průchodu ~0,25 % (tvrdí atlas i knowledge.md).
- **Zjištění:** p95 se počítá `np.quantile` z **10** náhodných opakování (`strategy_atlas.py:63` `N_RAND = 10`, `:560`; combo `combo_study.py:254`). Pro veličinu ze stejného rozdělení je P(X > p95 z 10 vzorků) = **0,121** (Monte Carlo 200 000×), pro OOS i HOLDOUT současně 0,0146, tj. ~6× víc než uvedených 0,0025. Očekávaný počet „náhodou“ v §5 atlasu (`strategy_atlas.py:667` `exp = len(elig)*0.05*0.05*0.3`) je proto **~149, ne 25** – proti pozorovaným 229. Navíc náhodné vstupy jsou rovnoměrné v čase (`:530–541`), bez shlukování napříč mincemi, které mají skutečné signály (v papíru 69 % obchodů ve shlucích ≥ 3 na stejné svíčce) → rozptyl náhodného průměru je menší, p95 nižší a překonat ho je ještě snazší.
- **Důkazy:** `analyze_out.txt` [1], [2]; `reports/strategy_atlas.md:194` („řádově 25“), `:620` („čistou náhodou ~0,25 %“); `research/knowledge.md:44–46` (✅ „porážejí náhodu … u 32–51 % kombinací (náhodou ~0,25 %)“).
- **Závažnost:** vysoká (zkresluje hlavní ✅ závěr znalostní báze „kupovat sílu funguje“).
- **Dopad:** pravidlo výběru je volnější, než se tvrdí; poměr „nález / náhoda“ je ~1,5×, ne ~9×. Zjištění o rodinách (32–51 % nad p95) zůstává zajímavé, ale srovnání má být proti ~12 % na období, ne 0,25 %.
- **Rozhodnutí:** opravit tvrzení; pravidlo (IS/OOS/HOLD) neměnit bez nového testu.
- **Změna (navržená, neprovedená):** v `report()` počítat čekání se skutečnou hladinou (`fp = 2/11` pro max z 10, resp. 0,121 pro interpolovaný p95) nebo zvýšit `N_RAND` (výpočet ~lineárně roste; 15M už trvá 4 066 s, takže spíš: p-hodnota = (počet náhod ≥ strategie + 1)/(N+1) a explicitně uvést hladinu). Opravit větu v `knowledge.md:45`.
- **Ověření:** simulace v `analyze.py` [1].
- **Nejistoty:** skutečný počet náhodných obchodů na opakování se neukládá (k = 1,4 n tahů, pak odpadnou překryvy) – u dlouhých držení může být náhodných obchodů méně → p95 širší (konzervativnější). Směr celkového efektu tedy není jistý, hladina 5 % ale určitě neplatí.
- **Stav:** CHYBA POTVRZENA

## F2 – Degenerované ATR (svíčky s nulovým rozpětím) dává v IS R až 10^26; v atlasu neopraveno

- **Hypotéza:** chyba „R ~1e64“, opravená 8. 11. v AI Labu (`ai_lab.py:74` `MIN_RISK`, `:146`), existuje i ve sdíleném motoru atlasu.
- **Zjištění:** potvrzeno. `atlas.simulate` přeskočí jen `atr <= 0` (`strategy_atlas.py:383–385`), ne ATR rozpadlé geometricky k nule na dlouhých plochých úsecích (EWM 13/14 na svíčkách O=H=L=C). V uložených výsledcích: **342 řádků atlasu má |IS Ø R| > 1000** (max 8,9·10^26, min −9,6·10^43), `maxdd_r` nesmyslné u ~690 řádků, náhodné IS p95 poškozené u ~18 800 řádků; combo: 6 spouštěčů s poškozeným `base_is_r`, 2 397 náhodných IS p95. **OOS a HOLDOUT nejsou zasažené** (0 řádků), papír také ne (nejmenší `rf` v papíru 1,05 %).
- **Důkazy:** `strategy_atlas.py:383–388`, `:458–470`; výpis v auditu (počty podle TF: 1H 112, 2H 84, 4H 52, 6H 20, 12H 18, sent_4h 56 řádků); `reports/atlas/*.csv.gz`.
- **Závažnost:** střední. 271 způsobilých kombinací má IS zničené outlierem (95 % z nich záporně) → vypadnou z pravidla „IS Ø R > 0“ a jejich IS t ≈ ±1 je vyřadí z top 50 podle IS t; u combo může poškozený `base_is_r` zkreslit `is_gain` (výběr „deep“ dílů, `combo_study.py:317`). Výběr registru (OOS/HOLD) se nemění přímo.
- **Rozhodnutí:** opravit (technická chyba, ne změna pravidel).
- **Změna (na kopii):** `fix_min_rf.diff` – `MIN_RF = 0.001` a `if not (risk / px >= MIN_RF): continue` v `simulate` (stejná mez jako `ai_lab.MIN_RISK`).
- **Ověření:** `repo/tests/test_atlas_min_risk.py`: na původním kódu test **selže** (`assert 1 == 0` – obchod s rf ~1e-6 se započítal), po opravě projde; celá sada 231 passed.
- **Nejistoty:** dopad na výběr lze vyčíslit jen novým během atlasu (síť OKX). Mez 0,1 % může u 15M v klidu výjimečně vyřadit legitimní obchod; alternativně 1e-4. Které mince/období mají ploché úseky, offline nelze určit (pravděpodobně raná data OKX 2019–2020).
- **Stav:** OPRAVENO A OTESTOVÁNO (ve větvi auditu)

## F3 – HOLDOUT není nedotčený závěrečný test: slouží k výběru, pořadí i nahrazování a opakovaně se používá

- **Hypotéza:** HOLDOUT (≥ 1. 7. 2025) se používá k výběru.
- **Zjištění:** ano, ve všech modulech se stejným dělením IS < 2024-01-01 ≤ OOS < 2025-07-01 ≤ HOLDOUT (atlas `strategy_atlas.py:56`, combo `:6`, AI Lab `ai_lab.py:71`, Mozek `brain_study.py:59`, ma_grid, context_gate):
  - atlas PROJDE vyžaduje HOLD > 0 a > p95 (`strategy_atlas.py:596–599`);
  - Laboratoř řadí kandidáty podle `min(OOS t, HOLD t)` (`lab.py:78–84`);
  - combo `basic_pass` (`combo_study.py:356–358`), pořadí a **nahrazování** strategií podle `min(OOS t, HOLD t)` (`:408`, `:423–424`) – všech 7 vyřazených combo bylo vyřazeno takto, žádné podle papíru;
  - AI Lab `round_pass` vyžaduje HOLD t ≥ 1 (`ai_lab.py:361–363`), nahrazování podle `strength = min(OOS t, HOLD t)` (`:366`);
  - Mozek: PROJDE = Sharpe > V0 v OOS **i HOLDOUT** (`brain_study.py:270`).
  Opakování: Laboratoř 58 nočních výběrů (`lab_state.json`, každý TF 7–8× přepočten s rostoucím HOLDOUT), combo 29 dílů (díly 25–29 opakují mřížky dílů 1–5), AI Lab 46 kol (~200 000 pravidel), vše proti stejným OOS a HOLDOUT. Jediný opravdu nedotčený test je Future B (F16).
- **Důkazy:** viz řádky výše; `analyze_out.txt` [2]: OOS t → HOLD t Spearman 0,087; z kombinací s OOS t ≥ 2 má HOLD t ≥ 2 jen 4,1 % (proti 15,9 % u všech).
- **Závažnost:** vysoká.
- **Dopad:** čísla „HOLDOUT“ v registru a v Agentownu jsou in-sample výběru; registr má medián HOLD/OOS 0,99 jen proto, že se vybíralo podle obou. Reálné očekávání na nových datech je ≈ 14 % OOS výhody (≈ +0,03 R).
- **Rozhodnutí:** dál zkoumat a změnit metodiku jako oddělený experiment.
- **Změna (navržená):** (a) přejmenovat HOLDOUT v těchto modulech na „druhé ověření“; (b) jako opravdu nedotčený test brát jen data **po datu přidání** (papír) – to už systém má, jen je potřeba ho vyhodnocovat správně (F5, F12); (c) v Agentownu u signálu nezobrazovat „ověření v testu +X R“ (`scanner/lab_paper.py:454`) bez korekce na výběr.
- **Ověření:** výpočty v `analyze.py` [2], [3], [6].
- **Nejistoty:** část rozpadu OOS → HOLDOUT je změna režimu (OOS 2024–6/2025 býčí), ne jen přeučení; obojí ale znamená, že OOS výsledek nepředpovídá další období.
- **Stav:** METODICKÁ SLABINA

## F4 – Vícenásobné testování bez korekce; prototyp deflace (odpověď na H17)

- **Hypotéza:** při ~418 000 testech není OOS t ≈ 2–4 důkazem výhody.
- **Zjištění:** žádný modul korekci nepoužívá (jen přísnější prahy t ≥ 2,5 / 3 v AI Labu a Future B). Prototyp z uložených výsledků:
  - očekávané maximum t z N nezávislých nulových testů (vzorec Deflated Sharpe, γ Eulerova): N = 210 (rodina × TF × směr) **2,78**; N = 33 875 způsobilých **4,15**; s empirickým rozptylem OOS t napříč kombinacemi (4,97 místo 1) **9,25**;
  - H10/H17 – long 12H MACD 19/39/9 (OOS t 2,89): DSR ≈ Φ(2,89 − 4,15) = **0,10** (N = 33 875, rozptyl 1), ≈ 0 (rozptyl 4,97), ≈ 0,54 (N = 210), ≈ 0,11 (N = 210 a t opravené o design efekt 1,86, viz F5). Vše < 0,95 → podle pravidla H17 „přijmout jen z nových dat“; nová data: 23 papírových obchodů (živě + stínově) Ø −1,18 R;
  - Holm / Benjamini–Hochberg na OOS t všech 33 875 způsobilých: 4 / 7 objevů při nezávislosti, **0 / 0** po korekci t o design efekt 1,86; žádná strategie registru nemá OOS t/1,86 nad 2,78 (max 2,22).
- **Důkazy:** `analyze_out.txt` [2], [5]; výpočet BH/Holm v auditu (statsmodels).
- **Závažnost:** vysoká.
- **Dopad:** z výzkumu (atlas, combo, AI Lab) není statisticky prokázaná výhoda žádné strategie registru; registr je seznam hypotéz k papírovému ověření (jak říká i dokumentace), ne „ověřené strategie z testu“.
- **Rozhodnutí:** dál zkoumat; doporučuji DSR/Holm jako **popisný štítek**, ne jako novou bránu (N_eff je nejisté).
- **Změna:** žádná v repu; prototyp v `analyze.py`.
- **Ověření:** čísla výše.
- **Nejistoty:** vzorec pomíjí šikmost a špičatost R (u trendových strategií velká – DSR by vyšel ještě nižší); empirický rozptyl t obsahuje i skutečné rozdíly mezi strategiemi (long × short v býčím OOS), takže varianta „9,25“ je horní mez; N_eff (počet nezávislých pokusů) offline neodhadnu bez korelací denních výnosů kombinací.
- **Stav:** METODICKÁ SLABINA

## F5 – t-statistiky předpokládají nezávislé obchody; souběžné obchody 8 mincí je nafukují ~1,9×

- **Hypotéza:** t počítané z obchodů všech mincí jako i.i.d. je nadhodnocené.
- **Zjištění:** vzorec je správný pro i.i.d. (`mean / (sd(ddof=1)/√n)`: `strategy_atlas.py:468`, `ai_lab.py:247`, `lab.py:152`) – **OVĚŘENO** – ale obchody nejsou nezávislé: v papíru průměrně 2,8 obchodu na signální svíčku, max 21, 69 % obchodů ve shlucích ≥ 3. Poměr klastrované (podle dne signálu) a i.i.d. směrodatné chyby na 550 papírových obchodech = **1,86** (z_iid −6,69 vs. z_klastr −3,59; u longu 7,89 vs. 4,25) → design efekt rozptylu ~3,5. Atlas, combo i AI Lab (fitness = IS t) používají i.i.d. t.
  Druhý problém: papírové t s malým n používá směrodatnou odchylku z papíru. Příklad z zadání „MACD 19/39/9 · 2H long, 14 obchodů, Ø −0,81 R, t −6,76“: sd v papíru jen ~0,45 R (13 ze 14 obchodů ≈ −1 R), sd v backtestu ≈ 0,112·√1528/2,123 = **2,06 R**. Proti očekávání backtestu (+0,11 R) je to z = (−0,81 − 0,11)/(2,06/√14) = **−1,67**; s 51 stínovými obchody (n 65, Ø −0,78) z = −3,49 (i.i.d.).
- **Důkazy:** `analyze_out.txt` [4]; registry.json záznam `macd|19/39/9/signal|2h|none|opp_stop|long`.
- **Závažnost:** vysoká (týká se všech prahů t ≥ 2 / 2,5 / 3 i fitness evoluce, která tím aktivně vybírá shlukované signály).
- **Dopad:** OOS t ≥ 2 odpovídá efektivně t ≈ 1,1; t −6,76 v registru přeceňuje i neúspěch.
- **Rozhodnutí:** dál zkoumat (potřeba seznamy obchodů atlasu).
- **Změna (navržená):** v `stats_for` a `split_stats` přidat klastrovanou chybu podle dne vstupu (nebo blokový bootstrap po týdnech) jako další sloupec; v papíru porovnávat s backtestovým sd (prior), ne jen t proti nule.
- **Ověření:** klastrovaný výpočet v `analyze.py` [4].
- **Nejistoty:** design efekt 1,86 je z papíru (2 měsíce, převážně 1H–4H); v backtestu s vícedenními obchody může být vyšší (překryv držení přes dny klastrování podle dne nezachytí).
- **Stav:** METODICKÁ SLABINA

## F6 – Pohled do budoucnosti (look-ahead) a únik dat

- **Hypotéza:** indikátory nebo vyšší TF používají informaci, která v čase vstupu nebyla známá.
- **Zjištění:** nenalezeno. Signál na close svíčky i, vstup na open i+1 (`strategy_atlas.py:380–386`); kanály `hi/lo` posunuté o 1 (`:175–179`); denní filtry d200/d50 posunuté o den (`:144–145`, `lab_paper.py:180–181`); režim `regime.py:33` (+1 D); Strach a chamtivost +1 D (`lab.py:49`); výstup opačným signálem až na open další svíčky (`:419–422`); stop před cílem v téže svíčce (konzervativní); trailing se posouvá až po close. Prahy AI Labu = decily jen z IS (`ai_lab.py:317–319`), v Future A posunuté s oknem (`future_lab.py:82–87`). Nezávislý přepočet MACD 12H a test „vstup o svíčku později“ (`reports/atlas_verify.txt`) shodné. Filtr `atrlo/atrhi` = klouzavé pořadí 200 svíček (kauzální).
  Drobnosti: (a) chybí „purge/embargo“ – obchod vstoupený v IS může skončit v OOS (dělí se podle vstupu, `strategy_atlas.py:453–455`); u 12H/1D s výstupem až 300 svíček se tak ceny OOS promítnou do IS. Odhad: jednotky obchodů na hranici, nízký dopad. (b) `a4_rotation` zapisuje výnos baru t+1 s časem t+4 h místo t+8 h (`ai_lab.py:219`) – posun o jednu svíčku v časové ose, ne únik; strategie stejně neprochází.
- **Důkazy:** citované řádky; `reports/atlas_verify.txt` §2.
- **Závažnost:** nízká.
- **Rozhodnutí:** ponechat; embargo doplnit při příští revizi dělení.
- **Stav:** OVĚŘENO – BEZ CHYBY (drobnosti NÍZKÁ PRIORITA)

## F7 – Survivorship a výběr mincí

- **Hypotéza:** 8 mincí vybraných dnes zkresluje výsledek, hlavně long.
- **Zjištění:** vesmír je pevný (`strategy_atlas.py:55`) a vybraný zpětně: buy & hold od 2019 +52 % (AVAX) až +3 739 % (LINK), BTC +2 055 % (`reports/atlas_verify.txt`). Žádná mince, která zkrachovala nebo byla vyřazena (LUNA, FTT, EOS ve vesmíru chybí). Historická dostupnost je ošetřena poctivě: data SOL a AVAX začínají až 09/2020 (`reports/atlas/*.meta`), nic se nedoplňuje dozadu. Atlas tvrdí „kupovat sílu funguje“ – přesně závěr, který survivorship nadhodnocuje (na přeživších mincích trend dobíhal). V papíru je long −0,74 R, short +0,47 R.
  Částečná náprava existuje: `ai_repair.py:61` EXTRA 16 dalších mincí (LTC, BCH, EOS…), ale Test v čase je od 26. 11. pozastavený (`ai_repair.py:64–67`).
- **Závažnost:** střední.
- **Rozhodnutí:** dál zkoumat.
- **Změna (navržená):** přepočítat vybrané strategie registru na mincích EXTRA (stejné prahy, bez výběru) a doplnit aspoň dvě mince s historickým propadem > 90 %, pokud je OKX má.
- **Nejistoty:** velikost efektu offline neurčím (nejsou OHLC data).
- **Stav:** METODICKÁ SLABINA

## F8 – Stabilita sousedních parametrů: implementovaná jen částečně a ne jako filtr

- **Hypotéza:** kontrola sousedních parametrů funguje, jak popisuje dokumentace.
- **Zjištění:**
  - Laboratoř (strategie z atlasu, 24 z 42 v registru) **žádnou kontrolu sousedů nemá** (`lab.py:75–87`).
  - Combo: `robust()` (`combo_study.py:363–381`) kontroluje sousední hodnoty filtrů, ale podmínkou je OOS zlepšení > 0 – je to další výběr podle OOS, ne nezávislá kontrola. Kategorické filtry (d, reg, macd) místo sousedů jen IS zlepšení.
  - Díly „sens“ (19–24) nejsou kontrolou: sousední varianty spouštěče se vyhodnotí jako **noví kandidáti** a zařadí se do registru (díl 19 přidal `boll_break:20/2.0+ema:200 1h` – sám bez sousedů), výsledek se nijak nevrací k původní strategii (`combo_study.py:332–349`, `run_part` `:515–528`). Příklad: `macd:19/39/9/signal+rsi:50 · 6H short` – všech 6 sousedů mělo OOS Ø R ≤ 0, strategie zůstala, dokud ji nenahradila jiná podle backtestu.
  - Díly 25–29 opakují mřížky 1–5 na téměř stejných datech („znovu na čerstvých datech“) → další testy proti stejnému HOLDOUT.
- **Důkazy:** citované řádky; `reports/combo/part_019–024.csv.gz` (sloupec `origin`), tabulka v auditu.
- **Závažnost:** střední.
- **Rozhodnutí:** opravit metodiku jako experiment.
- **Změna (navržená):** v `sens` neregistrovat nové kandidáty; výsledek zapsat k původní strategii a při neúspěchu většiny sousedů ji označit („citlivá“), ne nahrazovat jinou podle backtestu.
- **Stav:** METODICKÁ SLABINA

## F9 – Výběrové zkreslení při registraci a režimový filtr bez účinku

- **Hypotéza:** filtr režimů chrání před nevhodným trhem.
- **Zjištění:** povolené režimy = Ø R > 0,05 a ≥ 30 obchodů na **celé historii** včetně OOS a HOLDOUT (`lab.py:106–126`, `:211`; combo `:515–527`). Výsledek: skoro všechny strategie mají povoleny 3–4 ze 4 režimů, long strategie běžně i „medvědí“ a „panika“. V papíru je 401 z 550 obchodů v režimu „medvědí“: čekáno z `regime_stats` +0,22 R, skutečnost −0,32 R; „panika“ +0,13 vs. −0,43 R. 58denní okna s poklesem BTC ≥ 35 % tvořila 3,6 % historie a ležela jen v IS (2020–2022), takže ani OOS, ani HOLDOUT takové období neobsahují.
  Drobnost: `Sweep & reclaim 55 · 4H long` (context_gate) vstoupil s HOLDOUT t 0,045 a prázdným seznamem režimů (`registry.json`), tj. jiným, slabším pravidlem než ostatní.
- **Důkazy:** `analyze_out.txt` [4] (papír podle režimu); denní close `research/predict_input/candles/BTC.csv`.
- **Závažnost:** střední.
- **Rozhodnutí:** dál zkoumat; neměnit pravidla bez testu.
- **Stav:** METODICKÁ SLABINA

## F10 – Reprezentativnost náhodných kontrol

- **Zjištění:** atlas/combo: náhodné vstupy na stejné minci, směru, filtru a výstupu včetně signálu výstupu (`strategy_atlas.py:527–541`, `combo_study.py:235–242`) – dobrá kontrola na „drift“ trhu; slabiny: 10 opakování (F1), rovnoměrné načasování bez shlukování napříč mincemi, počet náhodných obchodů se neukládá. AI Lab: 30 náhodných genomů stejné stavby proti 30 nejlepším podle IS (`ai_lab.py:353–357`) – měří, zda výběr podle IS pomáhá v OOS; je to rozumné, ale jen v jednom kole, ne přes 46 kol. Mozek: fáze přeházené po měsících, 200× (`brain_study.py:250–259`) – vhodné.
- **Změna (navržená):** náhodné vstupy losovat jako „blok“ – zachovat dny signálů a přesunout je o náhodný posun (circular shift) – tím se zachová shlukování.
- **Stav:** METODICKÁ SLABINA

## F11 – Reálnost nákladů

- **Zjištění:** 0,05 % na stranu (MEXC futures taker 0,02 % + skluz 0,03 %), funding nezapočten (`strategy_atlas.py:25–27`, `:612`), ceny OKX spot. Stop se vyplní přesně na stopu, pokud open nepřeskočí (`:396–406`) – v rychlém propadu altcoinů optimistické. Papír používá **identický** model (`lab_paper.py:44`, `:279`), takže papír nepřináší žádnou informaci o skutečné exekuci (je to „dopředný backtest“). Odhad fundingu: ~0,01 %/8 h ≈ 0,03 %/den; pro vícedenní držení (12H MACD medián 8 dní ≈ 0,24 % na obchod, rf ~8 %) ≈ 0,03 R; pro 2H opp_stop (výhoda +0,11 R) řádově 0,02 R, tj. ~10–40 % výhody slabších strategií.
- **Závažnost:** nízká až střední (vůči F3–F5 menší).
- **Rozhodnutí:** vyžaduje data – historie fundingu 2019+ pro 8 mincí v repu není (`combo_study.py:27`).
- **Stav:** VYŽADUJE DALŠÍ DATA

## F12 – Oblast 7a: shoduje se papír s backtestem implementačně?

- **Hypotéza:** ztráta papíru je chyba implementace (jiný vstup/výstup, náklady, časování).
- **Zjištění:** ne. Papír volá stejný `atlas.family_signals` / `combo_signals` a stejný `atlas.simulate` s jediným signálním barem (`lab_paper.py:208–235`), stejné náklady (`:44`, `:279`), vstup na open další svíčky, denní kontext posunutý o den (`:173–182`). `reports/paper_audit.md` (5. 11. 2026) přepočítal 37 živých obchodů backtestovým kódem: **37/37 shoda R**. Registr: `paper.n` odpovídá počtu uzavřených živých obchodů u 20/20 strategií; v živých + stínových záznamech 0 duplicit. Zpoždění vyhodnocení signálu: medián 0,6 min, max 66 min (1 případ).
  Rozdíly, které existují záměrně: papír má navíc bránu kontextu, limit 3 pozic stejného směru, 1 pozici na minci, pojistku a bránu směru (`lab_paper.py:120–137`, `:416–422`); proto se musí porovnávat **živé + stínové** dohromady (to je množina blízká backtestu).
  Otevřené: audit 5. 11. našel jen 42 zachycených z 229 signálů – nikdo to nedořešil. Skript `paper_audit.py:83–104` ale počítá signály bez pravidla „jeden obchod strategie na minci naráz“ a i u strategií přidaných po začátku okna, takže 229 je nadhodnocené. Skutečná úplnost tedy není známá.
- **Důkazy:** citované řádky; `reports/paper_audit.md`; `analyze_out.txt` [4].
- **Závažnost:** – (implementace), střední (neznámá úplnost).
- **Rozhodnutí:** implementaci ponechat; úplnost dozkoumat.
- **Změna (navržená):** v `paper_audit.py` u „všech signálů“ uplatnit `last_exit` per strategie × mince a datum `added`, pak workflow `paper-audit.yml` (ruční spuštění, potřebuje síť OKX) a obchod po obchodu znovu porovnat všech 550 záznamů.
- **Stav:** OVĚŘENO – BEZ CHYBY (implementace); úplnost signálů VYŽADUJE DALŠÍ DATA

## F13 – Oblast 7b: je papírová ztráta mimo očekávané rozdělení?

- **Hypotéza:** papír je horší, než by odpovídalo backtestu, víc než přirozený rozptyl.
- **Zjištění:** ano, ale vysvětlitelně. Očekávání = Ø backtestu strategií vážené počtem obchodů, sd R z OOS (`sd = oos_r·√oos_n / oos_t`, medián 2,16 R).

  | vzorek | n | Ø papír | čekáno OOS | z i.i.d. | z klastr (den) |
  |---|---|---|---|---|---|
  | živě | 116 | −0,35 | +0,235 | −2,96 | −2,55 (39 dnů) |
  | živě + stín | 550 | −0,37 | +0,256 | −6,69 | −3,59 (50 dnů) |
  | long | 381 | −0,74 | +0,269 | −7,89 | −4,25 |
  | short | 169 | +0,47 | +0,229 | +2,46 | +0,87 |

  Se smrštěným očekáváním podle F3 (≈ +0,03 R) vychází z_klastr ≈ −2,3 celkem a ≈ −3,3 u longu, short ≈ +1,8. Po strategiích (n ≥ 5, 25 strategií): 8 pod −1,96, 2 nad +1,96 (i.i.d., tedy nadhodnoceno). Všech 8 mincí kleslo o 31–40 %; ztráty jsou soustředěné do týdnů prudkého poklesu (týden 23.–29. 11.: Ø −0,99 R, 52 obchodů; 21.–27. 12.: −0,91 R, 68 obchodů).
  Rozklad příčin (od nejsilnější): (1) **směrová expozice v propadu** – long ztrácí, short vydělává, režimový filtr longy nepustil pryč (F9); (2) **výběrové zkreslení** – očekávané +0,24 R je ~7× nadsazené (F3), reálně ≈ 0; (3) **korelované ztráty** – shluky až 21 obchodů na jedné svíčce, efektivní počet nezávislých pozorování ~ počet dnů (50), ne 550; (4) malý vzorek u jednotlivých strategií; (5) implementace ani náklady ne (F12). Přeučení a změnu režimu tu nelze čistě oddělit: OOS ani HOLDOUT neobsahují období podobné současnému.
- **Důkazy:** `analyze_out.txt` [4]; denní close z `research/predict_input/candles/`.
- **Závažnost:** vysoká (pro interpretaci), nejde o chybu kódu.
- **Rozhodnutí:** ponechat obchodní pravidla; změnit vyhodnocování (klastrovaně, živé + stínové, se smrštěným očekáváním).
- **Ověření:** výpočet reprodukovatelný `python3 analyze.py`.
- **Nejistoty:** klastrování podle dne podceňuje závislost vícedenních obchodů; týdenní klastry (9) jsou na test moc málo. Obchod po obchodu znovu backtestem nelze offline (chybí OHLC 1H–12H; scanner/cache není v repu) – postup viz F12.
- **Stav:** METODICKÁ SLABINA

## F14 – Pojistka zablokovala předem stanovené pravidlo vyřazení

- **Hypotéza:** pravidlo „≥ 15 obchodů a Ø < −0,5 R, nebo ≥ 30 a Ø < 0 → vyřazeno“ (`registry.py:66–67`) funguje.
- **Zjištění:** počítá se jen z živých obchodů (`lab.py:139–154`). Pojistka (`lab_paper.py:80–92`) po ≥ 5 živých obchodech se součtem ≤ −3 R posílá další signály jen stínově → živé n se zastaví pod 15 a pravidlo vyřazení **nemůže nastat**. Kdyby se počítaly všechny papírové obchody strategie (živé + stínové), vyřadilo by se dnes **8 strategií**, např. MACD 2H long (14 živě Ø −0,81, 51 stín Ø −0,77; 27 stínových kvůli pojistce), MACD 12H long (6 / −1,25 a 17 / −1,15), Průraz s objemem 55 2.5 1H (7 / −0,81 a 31 / −0,76), RSI momentum 60 2H, Bollinger 20 2.5 4H, Sweep 55 4H, Průraz s objemem 55 1.5 1H, Kombinace Bollinger 20 2.5 + ATR ≥ 0,3 1H.
- **Důkazy:** výpis v auditu (živé/stínové počty a důvody `skip`).
- **Závažnost:** střední (registr ukazuje jako „papír/aktivní“ strategie, které by podle vlastních pravidel měly skončit; v Agentownu zkresluje počet aktivních).
- **Rozhodnutí:** opravit po schválení – jde o pravidla registru, proto ne bez souhlasu.
- **Změna (navržená):** `lab.paper_stats()` doplnit o stínové obchody (všechny důvody kromě brány kontextu, nebo všechny) pro účely `registry.transition`; živé zůstanou zvlášť pro zprávy. Před nasazením: jednorázový přepočet a zápis do `history` s důvodem, původní stav zachovat.
- **Stav:** CHYBA POTVRZENA

## F15 – AI Lab přidává strategie bez povinného „Testu v čase“, když je pozastavený

- **Hypotéza:** pravidlo „od kola 18 musí nová strategie projít Testem v čase“ (`ai_lab.py:46–47`) se dodržuje.
- **Zjištění:** ne. Po pozastavení (commit `4bf3d0b4`, 26. 11.; `ai_repair.py:64–67`) se `tt = None` (`ai_lab.py:475`) a podmínka `if tt is not None and n >= TT_FROM_ROUND` (`:392`) test **přeskočí** – kandidát se přidá. Takto vstoupily **ai18 (26. 11.), ai24 (3. 12.) a ai35 (14. 12.)** – v `ai_rounds.json` nemají `time_test`, kola 19–46 mají `time_tested = 0`. Pozastavená brána tedy funguje jako otevřená.
- **Závažnost:** střední (AI Lab je oddělený, nesahá na desk; zkresluje ale složení „AI strategií“ v Agentownu).
- **Rozhodnutí:** opravit (vynutit předem stanovené pravidlo, ne měnit ho).
- **Změna (na kopii):** `fix_ai_time_gate.diff` – od kola TT_FROM_ROUND bez dostupného testu se kandidát nepřidá, důvod „Test v čase není k dispozici (pozastaven)“. Strategie ai18/ai24/ai35 se nemažou; doporučuji je v Agentownu označit „bez Testu v čase“.
- **Ověření:** `repo/tests/test_ai_lab_time_gate.py` (3 testy): na původním kódu `test_no_addition_without_time_test` selže (kolo 18 „přidáno“), po opravě vše projde; `test_ai_lab.py`, `test_ai_repair.py`, `test_future_lab.py` beze změny zelené.
- **Stav:** OPRAVENO A OTESTOVÁNO (ve větvi auditu)

## F16 – Jediný opravdu nedotčený test (Future B) metodu evoluce vyvrátil; ve znalostech chybí

- **Zjištění:** Future B (`future_lab.py:27–33`): 48 kol, 92 746 pravidel, výběr jen do 9. 11. 2025, závěrečný test vyhodnocený jednou. **Všech 10 vybraných strategií má v závěrečném testu Ø R ≤ 0** (−0,144 až −0,001), fond −98,8 %; Future A (walk-forward, 24 kol) −95,4 %. AI Lab dál přidává strategie touž metodou (IS t ~7 → OOS t ~3 → HOLD t ~1, `ai_lab.json`). V `research/knowledge.md` (sekce ❌) ani `lessons.md` výsledek není.
  Chyba výběru v B: deduplikace podle (směr, sada znaků) (`future_lab.py:122–124`, `:162–165`) propustila logicky ekvivalentní pravidla – strategie z kol 40 a 5 mají totožné obchody (n 821, Ø −0,100, t −3,21) → fond B nese stejný obchod dvakrát. Všech 10 jsou varianty „LONG daleko nad EMA200, stop 3 ATR“ → fond je v podstatě 1–3 strategie s 10× pákou na riziko; t −5,50 fondu je nafouknuté.
- **Závažnost:** vysoká (nejsilnější důkaz v repu o přeučení výzkumné metody).
- **Rozhodnutí:** zapsat do znalostí; deduplikaci opravit podle shody obchodů (např. Jaccard vstupů > 0,8 = duplicita).
- **Stav:** METODICKÁ SLABINA (deduplikace: CHYBA POTVRZENA, neopravováno – jen kosmetický dopad na už negativní výsledek)

## F17 – Pravidlo povýšení „papír → ověřeno“ je při opakované kontrole slabé

- **Zjištění:** `registry.py:68` – ≥ 30 obchodů, Ø > 0, t ≥ 1,5, kontrolováno každou noc. Simulace strategie s nulovou výhodou (sd 1,2 R, do 120 obchodů): falešně „ověřeno“ **19 %** (nezávislé obchody), **31 %** (shluky po 3, korelace 0,7). Při ~35 aktivních strategiích to dává řádově 7–11 falešných „ověřeno“.
- **Důkazy:** `promo_sim.py`.
- **Rozhodnutí:** navrhnout jako experiment (sekvenční test, klastrovaná chyba, nebo pevný horizont místo noční kontroly); pravidla bez schválení neměnit.
- **Stav:** METODICKÁ SLABINA

## F18 – Mozek města

- **Zjištění:** walk-forward učení vah (1. den měsíce jen z minulosti), fáze z předchozího dne, náhodná kontrola přeházením fází – správně. Vesmír strategií je ale vybraný podle stejných OOS/HOLDOUT, na kterých se mozek hodnotí (autoři to předem uvádějí, `brain_study.py:35–37`), a zlepšení je malé: Sharpe 2,73 vs. 2,48 (V0), p95 náhody 2,55 (`reports/brain_study.md`). Absolutní čísla (Sharpe 2,5, +67–85 % ročně) jsou in-sample výběru a v Agentownu by neměla vypadat jako očekávání.
- **Stav:** METODICKÁ SLABINA (nízká priorita)

## F19 – Časové hranice napříč moduly

- **Zjištění:** atlas, Laboratoř, combo, AI Lab, Mozek, ma_grid, context_gate a atlas_verify používají shodně IS < 2024-01-01 ≤ OOS < 2025-07-01 ≤ HOLDOUT (časy UTC, dělení podle času vstupu). Future A používá posuvné okno (učení < t − 12 m ≤ ověření < t), Future B 2024-11-09 / 2025-11-09 – záměrně. Jednotné dělení je správně pro srovnatelnost, ale znamená, že všechny moduly „vyčerpaly“ tentýž HOLDOUT (F3).
- **Stav:** OVĚŘENO – BEZ CHYBY

## F20 – ma_grid a atlas_verify

- **Zjištění:** ma_grid (27 648 kombinací, 0,15 %/stranu) nenašel nic, co by prošlo – závěr je konzervativní a s F1 se nemění. atlas_verify je nezávislá reimplementace jedné strategie a shoduje se – dobrá praxe, kterou stojí za to opakovat i u combo.
- **Stav:** OVĚŘENO – BEZ CHYBY

---

## Pět nejdůležitějších problémů (podle skutečného dopadu)

1. **Výsledky výzkumu nepředpovídají budoucnost a čísla v registru jsou nadsazená** (F3, F4, F16): OOS → HOLDOUT Spearman 0,09; po výběru zůstává ~14 % výhody; Future B (jediný nedotčený test) 10/10 strategií záporně. Očekávání „+0,2 R/obchod“ u signálů je ~7× nadsazené.
2. **Papírová ztráta je statisticky významná, ale není to chyba kódu** (F12, F13): shoda 37/37, stejný motor; jde o longy v propadu −31 až −40 %, výběrové zkreslení a korelované ztráty (z_klastr ≈ −3,6; long −4,3).
3. **t-statistiky nafouknuté ~1,9× souběžnými obchody a p95 náhody z 10 vzorků má hladinu 12 %** (F1, F5): tvrzení „náhodou 0,25 %“ v atlasu a v ✅ knowledge.md je špatně (správně ~1,5 %, čekáno ~149 místo 25 z 229).
4. **Pravidla registru se v praxi neuplatňují** (F14, F15, F17): pojistka blokuje vyřazení 8 strategií; AI Lab přidal 3 strategie bez povinného Testu v čase; povýšení má 19–31 % falešných pozitiv.
5. **Degenerované ATR v motoru atlasu** (F2): 342 řádků atlasu s IS R až 10^26 – opraveno a otestováno na kopii, potřeba nový běh atlasu.

## Doporučení: které statistické metody přidat (pořadí podle užitku / ceny)

1. **Nedotčený závěrečný test = papír po datu přidání, vyhodnocovaný správně** – nejvyšší užitek, téměř zadarmo: živé + stínové obchody, chyba klastrovaná podle dne/týdne, očekávání smrštěné podle F3, pevný horizont (např. 100 obchodů nebo 6 měsíců) místo noční kontroly. Infrastruktura už existuje (lab_shadow.jsonl), nic nového se nestaví.
2. **Klastrovaná chyba / blokový bootstrap (po dnech, resp. týdnech)** ve `stats_for`, `split_stats` a fitness evoluce – levné (jen součty podle dne), mění rozhodnutí (t ≥ 2 → efektivně ~1,1). Doporučuji jako první technickou změnu.
3. **Úplný log hypotéz včetně neúspěchů** – z velké části už je (combo_state `total_tests`, ai_rounds `tested`, CSV atlasu a combo). Chybí jednotný součet napříč moduly a zápis do Agentownu „vyzkoušeno N pravidel“ u každé strategie. Levné, zvyšuje poctivost interpretace.
4. **Deflated Sharpe / Holm–BH jako popisný štítek** – levné z uložených CSV (prototyp v `analyze.py`); odpovídá na H17 (DSR ≪ 0,95). Nedělat z toho bránu, protože N_eff je nejisté; užitek hlavně komunikační.
5. **Oprava náhodné kontroly** (víc opakování nebo blokové posuny, správně uvedená hladina) – levné na úpravu, dražší na výpočet (atlas 15M už ~68 min).
6. **PBO (CSCV)** – vyžaduje měsíční výnosy všech kombinací (42 048 × ~96 měsíců, uložit při běhu atlasu); přidaná hodnota omezená, protože přeučení už ukazují F3 a F16 přímo. Střední priorita.
7. **Walk-forward** – Future A ho už dělá (s výsledkem −95 %); pro atlas by byl výpočetně drahý a nic zásadního nepřidá. Nízká priorita.
8. **White Reality Check / Hansen SPA** – potřebuje bootstrap časových řad všech strategií; při korelovaných pokusech a omezeném výpočtu (Actions) malý přínos nad bod 2 + 4. Nedoporučuji teď.

## Co by bylo potřeba pro vyřešení zbylých nejistot

- Nový běh atlasu s opravou F2 a s ukládáním seznamů obchodů (čas vstupu/výstupu, mince, R) → klastrované t pro celý atlas, skutečný počet náhodných obchodů, N_eff z korelací denních výnosů.
- Spuštění `paper-audit.yml` s opravenou úplností (F12) → obchod po obchodu všech 550 záznamů.
- Historie fundingu MEXC/OKX pro 8 mincí (F11).
- Data mincí mimo vesmír (EXTRA v `ai_repair.py`, ideálně i zaniklé mince) (F7).

Nejde o finanční poradenství; vše je papírové a do repozitáře se nic nezapsalo.
