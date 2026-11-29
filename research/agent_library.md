# 📚 Knihovna cizích agentů – co se naučili jiní

Vede agent `ai-scout` (krok 1b). Cíl: převzít poučení od tradingových agentů a týmů, které fázi učení už prošly, místo
abychom vše objevovali sami. Zapisuje se jen to, co bylo vidět v uvedeném zdroji; neověřené výnosy jsou označené.
První naplnění 29. 11. 2026 (15 položek). Nedostupné z této relace: forklog.com, magnusross.github.io, freqtrade.io
(čísla Alpha Areny proto jen z citací v tisku, ne z oficiální stránky nof1).

**Kvalita důkazu** (od nejsilnějšího): **L-A** živý auditovaný / veřejně dohledatelný účet > **L-P** živý papír >
**OOS** test mimo vzorek s náklady > **BT** backtest > **T** tvrzení bez dat. ⚠ = výnos bez auditu.

| Agent (odkaz) | Typ / architektura | Jak se učí | Doložené výsledky · důkaz | Známá selhání |
|---|---|---|---|---|
| [TradingAgents](https://arxiv.org/abs/2412.20138) ([kód](https://github.com/TauricResearch/TradingAgents)) | multi-agent LLM „firma“: analytici (fundament, sentiment, zprávy, technika), debata bull × bear výzkumníků, trader, risk tým | reflexní agent zmíněn, mechanismus v článku nepopsán | lepší CR, Sharpe, MDD než baseline na AAPL/GOOGL/AMZN, 1. 1.–29. 3. 2024 · **BT** (3 měsíce, náklady neuvedeny, 1 běh) | velmi krátké období jen v růstu; živé obchodování slíbeno „v budoucnu“; repo dnes jen výzkum („does not place trades“) |
| [ai-hedge-fund](https://github.com/virattt/ai-hedge-fund) | agenti-investoři nad API modelů, papír s hash-řetězeným deníkem, krok schválení před provedením, backtester | neučí se, pevné role | žádné výsledky, výslovně „educational only“ · **T** | ~65 tis. hvězd ≠ důkaz výkonu |
| [FinMem](https://arxiv.org/abs/2311.13743) | 1 LLM agent: profil (role + nastavitelná rizikovost), pracovní + vrstvená dlouhodobá paměť | paměťové události řazené váhou recency × relevance × důležitost, důležité se přesouvají do hlubších vrstev | autoři hlásí lepší výkon po ladění rozpětí vnímání a charakteru · **BT** | ladění na týchž datech; ve srovnání FINSABER výhody LLM strategií mizí |
| [FinCon](https://arxiv.org/abs/2407.06567) (NeurIPS 2024) | hierarchie manažer–analytici | „konceptuální verbální posilování“: po epizodě sebekritika přepíše přesvědčení manažera; přesvědčení jdou jen agentům, kterých se týkají; uvnitř epizody hlídá riziko CVaR | ablace podle autorů ukazují přínos · **BT** (čísla v abstraktu nejsou) | stejné riziko úniku informací z modelu (viz Profit Mirage) |
| [FinAgent](https://arxiv.org/abs/2402.18485) (KDD 2024) | multimodální agent (čísla, text, obrázek grafu) + nástroje s technickými strategiemi | dvouúrovňová reflexe: nízká (co udělala cena) a vysoká (byla rozhodnutí dobrá); oddělené paměti | 6 datových sad vč. krypta, lepší než 9–12 baseline · **BT** | ve FINSABER (v4) opravené výsledky FinAgent |
| [CryptoTrade](https://arxiv.org/abs/2407.09546) (EMNLP 2024, [kód](https://github.com/Xtra-Computing/CryptoTrade)) | tržní analytik + zpravodajský analytik + trader + reflexní agent; BTC/ETH/SOL denně | reflexní agent čte výsledky předchozích rozhodnutí | býčí trh: horší než buy&hold u BTC (26 vs 40 %) a SOL (100 vs 177 %); medvědí: menší ztráta u BTC a SOL, u ETH horší · **BT** (2023, poplatek bez sazby) | přínos reflexe doložen 1 během (ETH, 28 % vs 17 % bez reflexe) a číslo nesedí s hlavní tabulkou |
| [Freqtrade / FreqAI](https://github.com/freqtrade/freqtrade) | open-source krypto bot, Telegram, dry-run, backtest, hyperopt | FreqAI se průběžně přeučuje na posuvném okně | rámec, ne strategie · **T** | součástí jsou příkazy `lookahead-analysis` a `recursive-analysis` – chyby nahlížení do budoucna jsou tak časté, že na ně má vlastní nástroj |
| [FinRL Contests 2023/24](https://arxiv.org/abs/2501.10709) ([2025](https://open-finance-lab.github.io/FinRL_Contest_2025)) | RL agenti (DQN, Double/Dueling DQN, PPO…) a jejich ensembly; BTC úloha | RL na historii; 2025: těžba faktorů + ensemble | ensembly: MDD lepší až o 4,17 %, Sharpe až +0,21 · **BT** | u BTC „near-identical results“ ensemble vs. jednotlivci – agenti nebyli dost různí |
| [Alpha Arena S1](https://www.gncrypto.news/news/qwen-wins-alpha-arena-season-1-with-22-percent-returns/) (nof1) | 6 frontier LLM, každý 10 000 USD, perpetuály na Hyperliquidu, bez zásahu člověka, 18. 10.–3. 11. 2025 | bez paměti minulých akcí (uvádí sami organizátoři) | Qwen 3 Max 1. místo (+22 % dle tisku; jiný zdroj +4,9 %), GPT-5 poslední (~−63 %), většina ve ztrátě · **L-A** (účty on-chain), čísla ⚠ jen z tisku ([Decrypt](https://decrypt.co/345006), [Yahoo](https://finance.yahoo.com/news/ai-crypto-trading-showdown-deepseek-202512124.html)) | přepákování, přeobchodování; 17 dní a 1 běh – organizátoři sami: „jeden běh neurčí nejlepší model“ |
| [Agent Market Arena](https://arxiv.org/abs/2510.11695) | živý benchmark krypto + akcie; 4 rámce (InvestorAgent, TradeAgent, HedgeFundAgent, DeepFundAgent s pamětí) × 5 modelů | podle rámce (DeepFund: paměť) | **rámec určuje chování víc než model** · **L-P** (≥ 2 měsíce) | čísla v abstraktu nejsou |
| [LiveTradeBench](https://arxiv.org/abs/2511.03628) | 21 LLM, živé ceny + zprávy, alokace portfolia, akcie USA a Polymarket | – | 50 dní živě: skóre na LMArena **nepředpovídá** výsledek v obchodování · **L-P** | – |
| [StockBench](https://arxiv.org/abs/2510.02209) | LLM agenti, denní nákup/prodej/držení, data jen do okamžiku rozhodnutí | – | agenti umí být v zisku, ale **zřídka porazí jednoduché baseline** (buy&hold) · **OOS** (po cutoffu modelů) | jen velké akcie DJIA, několik měsíců |
| [FINSABER](https://arxiv.org/abs/2505.07078) ([kód](https://github.com/waylonli/FINSABER)) | srovnávací rámec časovacích LLM strategií, 2004–2024, 100+ symbolů | – | výhody z dřívějších studií se při širším a delším testu **výrazně ztrácejí**; LLM příliš opatrné v býčím, příliš agresivní v medvědím trhu · **BT** (dlouhý) | dřívější studie: survivorship a data-snooping |
| [Profit Mirage / FactFin](https://arxiv.org/abs/2510.07920) | studie úniku informací + rámec s kontrafaktuálními úpravami dat | MCTS + kontrafaktuální simulátor | po posunu kalendáře za cutoff modelu téměř žádný publikovaný LLM agent neporazí **náhodnou baseline** · **OOS** | backtest LLM na datech před cutoffem měří paměť modelu, ne úsudek |
| [KTD-Fin](https://arxiv.org/abs/2605.28359) | 10 frontier LLM agentů, CSI300 2024–2026, maskované tickery a data | – | po rozkladu (Barra) výnos **většinou vysvětlí pasivní trh a styl**, málo důkazů trvalé alfy výběru · **OOS** | maskování mění zdůvodnění agentů (dřív „vzpomínaly“) |

## Lekce pro Agentown

1. **A – Každé poučení měřit proti kontrolní skupině.** StockBench, Profit Mirage i Alpha Arena ukazují, že zisk agenta
   bez srovnání s náhodným vstupem / buy&hold nic neříká. Návaznost: `journal-reviewer` ke každému obchodu v
   `research/lessons.md` přidá „co by udělal náhodný vstup ve stejný den a pasivní BTC“; `mentor` hodnotí agenty proti
   téže kontrole. Urychlí učení: méně falešných poučení z šťastné série.
2. **A – Rozložit výsledek na trh (beta BTC) a vlastní přínos.** KTD-Fin: výnos agentů většinou vysvětlí trh a styl.
   U nás 5 denních shortů v jednom medvědím pohybu (lessons.md) – část zisku je beta. Návaznost: `journal-reviewer`
   zapíše u poučení pohyb BTC za dobu obchodu; `head-trader` neváží poučení, která stojí jen na jednom režimu.
3. **A – Paměť s vahou a stárnutím (FinMem) a dvouúrovňová reflexe (FinAgent).** Poučení řadit podle recency ×
   relevance (stejný setup/režim) × důležitost (n, |Ø R|) a oddělit „co udělala cena“ od „bylo rozhodnutí dobré“.
   Návaznost: formát `research/lessons.md` a postup `journal-reviewer` (už má max. 12 a „Vyvrácené“ – chybí váha a
   rozdělení na úroveň ceny a rozhodnutí).
4. **A – Přesvědčení posílat jen oddělení, kterého se týká (FinCon).** Poučení v `research/lessons.md` označit tagem
   oddělení (kvant, orderflow, události…) a v pro-analyze dát každému analytikovi jen jeho řádky + head-traderovi vše.
   Méně šumu a tokenů; lépe měřitelné, které oddělení se z poučení zlepšilo (`mentor`).
5. **A – Rámec a proces jsou důležitější než model (AMA, LiveTradeBench).** Nehonit nové modely kvůli žebříčkům;
   změny promptu či struktury agentů testovat živě na papíře proti staré verzi (krok 2 ai-scout, `research/ai_watch.md`).
6. **A – Strategie vymyšlené AI hodnotit na datech po cutoffu modelu (Profit Mirage, Freqtrade lookahead-analysis).**
   Pravidla AI Labu a Opravny vymyslel model, který mohl historii 2019–2025 „znát“; IS/OOS/HOLDOUT před cutoffem
   je proto slabší důkaz. Návaznost: `research/ai_lab.py` a `research/ai_repair.py` – v reportu oddělit výsledek
   před a po knowledge cutoffu modelu a za rozhodující brát živý papír od LIVE_START; v `tests/` přidat kontrolu, že
   signál na svíčce t nepoužívá data z t+1.
7. **B – Mozek přidá hodnotu jen při různorodých strategiích (FinRL: ensemble = jednotlivci, když agenti nejsou
   různí).** Hypotéza k testu: přínos vážení `research/brain.py` proti „všechno pořád“ je kladný jen v obdobích, kdy
   průměrná korelace denních výnosů strategií < 0,5 (rolling 60 dní); data `brain_study.json`, kritérium jako
   brain_study. Jen zápis do `research/knowledge.md` → rutina „Kontrola a ladění skeneru“.
8. **C – Živé účty AI ztrácely hlavně pákou a přeobchodováním (Alpha Arena S1).** Návrh pro uživatele: pro demo /
   případný živý účet stanovit předem strop páky a počtu obchodů za den; nic se nemění bez rozhodnutí uživatele.

Nejde o finanční poradenství.
