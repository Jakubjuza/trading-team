# 🤖 AI průzkumník – novinky, testy a zapojení

Vede agent `ai-scout` (`.claude/agents/ai-scout.md`), týdenní úloha „AI průzkumník – novinky a vylepšení“.
Skupiny: **A** nástroj / postup agentů (po testu zapojí sám, max. 2 za týden, každá změna = 1 commit „ai-scout: …“),
**B** obchodní metoda (jen hypotéza do `research/knowledge.md`, test dělá rutina „Kontrola a ladění skeneru“),
**C** peníze a riziko (jen návrh uživateli). ✅ prošlo a zapojeno · 🧪 čeká na test / data · ❌ neprošlo nebo neověřitelné.

| Datum | Zdroj | Co přináší | Skupina | Test | Výsledek |
|---|---|---|---|---|---|
| 26. 10. 2026 | příspěvek „6 Grok bots turned $89 into $68,024“ (Instagram @seb.ai) | 6 rolí agentů (scout, zprávy, sentiment, graf, riziko, rozhodnutí) | A | role už desk má; výnos bez výpisu z účtu | ❌ reklama; varianta zapojena jako skill `rychly-tym` (větev `rychly-tym`, zatím mimo main) |
| 29. 11. 2026 | knihovna cizích agentů (`research/agent_library.md`; arXiv, GitHub, tisk k Alpha Areně) | 15 agentů/studií, 8 lekcí (6× A reflexe, paměť, kontrolní skupina, únik dat; 1× B Mozek; 1× C páka) | A/B | lekce zatím netestované, nic nezapojeno | 🧪 čeká na test podle bodu 2 |
| 2. 1. 2027 | Finex.cz 1. 1. 2027: „8 agentů na Claude Opus 5.6, 200 $ → 5 285 $ přes noc“ (příspěvek na X) | role průzkumník, objem, lovec podvodů, risk 20 % | B | bez adresy peněženky; 0 z 200 000 náhodných nocí z vlastních obchodů na 5 285 $ nedosáhlo | 🧪 papírový účet Noční osádka v Degentownu, hodnotit po ≥ 30 směnách |

Nejde o finanční poradenství.
