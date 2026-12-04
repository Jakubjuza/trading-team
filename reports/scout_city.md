# 🔭 Draft City – Lovec talentů

Samostatná čtvrť Agentownu (https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8, záložka **Draft City**, kupole vedle Downtownu s mostem). Hledá mince, o kterých se hodně mluví, chystané katalyzátory (partnerství, listingy, upgrady, ETF), velké airdropy a unlocky, které mohou srazit cenu, a mince, které už mají celou supply v oběhu. Založeno 29. 11. 2026 na přání uživatele.

**Je to popis a seznam kandidátů ke sledování, ne signál.** Na skener, registr, riziko, demo účet ani peníze nesahá. Teze „short-watch“ u unlocku je hypotéza k měření. Strategie se mění jen po testu.

## Dvě části

| část | co dělá | kdy | soubory |
|---|---|---|---|
| měření bez AI (`research/scout.py`) | 250 největších mincí z CoinGecko, zmínky v titulcích médií, Google News a Redditu, CoinGecko trending, podíl supply v oběhu, titulky o airdropech a unlockech, měření kandidátů po 7 a 30 dnech proti BTC | GitHub Actions „Lovec talentů – měření“ každé 4 h | `research/scout_state.json`, `research/scout.json`, `reports/scout.md` |
| AI lovec (agent `talent-scout`) | průzkum webu: Reddit, X (přes vyhledávání), fóra, finanční weby, oficiální blogy, kalendáře unlocků (Tokenomist, CryptoRank, DefiLlama); každá položka se zdrojem; kandidáti ke sledování s tezí, potvrzením a vyvrácením | naplánovaná úloha „Lovec talentů – průzkum webu“ (denně) | `research/scout_ai.json`, `research/scout_digest.md` → Telegram |

## Pravidla stanovená předem

- **📣 O čem se mluví**: ≥ 5 zmínek za 24 h z ≥ 3 různých zdrojů a ≥ 3× víc než průměr předchozích 7 dní. Každý titulek se počítá jen jednou, souhrnné titulky max. 4 mince.
- **🧊 Plně v oběhu**: oběžná supply ≥ 99 % max. supply (CoinGecko) nebo ověřený poslední unlock (AI se zdrojem). Mince bez max. supply sem nepatří.
- **Velký unlock**: ≥ 2 % oběžné supply nebo ≥ 50 M$.
- **Měření**: každý kandidát (📣 buzz, 🔥 CoinGecko trending top 3, 🤖 kandidáti AI, 🐒 denně jedna náhodná mince z top 100 jako měřítko) se zapíše s cenou. Po 7 a 30 dnech: long-watch = úspěch, když je silnější než BTC; short-watch = slabší než BTC; low-vol = menší pohyb než BTC. Stejná mince a druh max. 1× za 7 dní.
- Pod 30 změřenými kandidáty jde o malý vzorek.

## Telegram

- Měření (jen `main`, plánovaný běh): zpráva jen při novém kandidátovi 📣 nebo 🤖.
- AI průzkum: workflow „Lovec talentů na Telegram“ pošle `research/scout_digest.md` po každém pushi do `main`.

## Naplánovaná úloha „Lovec talentů – průzkum webu“ (vytvořit na claude.ai/code, denně)

```
Jsi orchestrátor obchodního desku v repozitáři Jakubjuza/trading-team (řiď se CLAUDE.md, česky). Úkol: denní průzkum lovce talentů (Draft City).
1. git fetch origin main && git checkout main && git pull. Když neexistuje .claude/agents/talent-scout.md, skonči větou „Lovec talentů ještě není v main.“
2. Spusť agenta talent-scout (.claude/agents/talent-scout.md) a nech ho projít celý postup. Upravuje JEN research/scout_ai.json a research/scout_digest.md – nikdy skener, scanner/config.yaml, registr, riziko, demo, live trading ani tokeny.
3. python3 research/scout.py --merge
4. Commitni research/scout_ai.json, research/scout_digest.md, research/scout.json, research/scout_state.json a reports/scout.md a pushni do main (git pull --rebase origin main před pushem; při konfliktu zopakuj).
5. Zapiš research/scout.json do Agentownu: ArtifactData set, url https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8, kolekce scout, dokument state, file_path research/scout.json (přečti dokument a použij if_version).
6. Poslední zpráva: max. 4 řádky (o čem se mluví, velké unlocky/airdropy, kandidáti, úspěšnost). Nejde o finanční poradenství.
```

## Známá omezení

- X/Twitter a Threads nemají veřejné rozhraní zdarma. AI lovec je vidí jen přes výsledky vyhledávání, skript vůbec.
- Reddit z GitHub Actions často neodpovídá (stejně jako u radaru vyprávění). Výpadek se zapíše do zdrojů.
- CoinGecko zdarma má limit dotazů; běh každé 4 h je pod ním.
- Data unlocků se mezi trackery liší. AI je zapisuje jen se zdrojem a sporné označí „jeden zdroj“.

Nejde o finanční poradenství.
