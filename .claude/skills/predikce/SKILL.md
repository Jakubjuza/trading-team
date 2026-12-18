---
name: predikce
description: 🔮 Price Prediction Agent – podrobný rozbor cenových predikcí jedné nebo více kryptoměn (indikátory, tradeři a deriváty, sentiment a o čem se mluví, makro a ekonomická politika, geopolitika, on-chain, historie) s pravděpodobnostmi ↑/→/↓ za 7 a 30 dní a cenovými scénáři; každá predikce se měří dopředu. Použij, když uživatel napíše „predikce“, „/predikce BTC“ nebo chce predikci ceny mince.
---

# 🔮 Predikce ceny (Věštírna v Agentownu)

Vstup: jedna nebo více mincí (výchozí = 8 mincí desku: BTC, ETH, SOL, XRP, DOGE, AVAX, LINK, ADA).

1. Nejdřív vyhodnoť staré predikce: `python3 research/predictions.py score` (obnoví research/predictions_stats.json,
   reports/predictions.md a research/predict_city.json).
2. Pro každou minci:
   - `python3 research/predictions.py prepare COIN > /tmp/prep_COIN.json` (když živá data nejdou, vezme sám
     svíčky z `research/predict_input/candles/`, které každé ráno ukládá workflow predictions.yml)
   - `python3 research/factsheet.py COIN/USDT --out /tmp/fs_COIN.json`; když selže nebo má většinu sekcí
     s `error`, použij `research/predict_input/fs_COIN.json` (dnešní ranní běh v GitHub Actions – zkontroluj datum)
     a v rozboru napiš, že datový list je z rána.
   - Minci vynech jen tehdy, když chybí živá data i záloha v `research/predict_input/`.
   - spusť agenta **price-predictor** s oběma cestami (u více mincí paralelně, max. 4 najednou).
   - `python3 research/predictions.py log /tmp/pred_COIN.json` – když hlásí CHYBU, vrať agentovi k opravě (max. 1×).
3. Commit `predikce: COIN… (datum)` – research/predictions.jsonl, research/predict_city.json, reports/predikce_*.md.
   Agentown čte research/predict_city.json (kolekce `predictions`, dokument `state`, čtvrť 🔮 Věštírna).
4. Odpověď uživateli (krátce, na mobil): pro každou minci
   - `COIN $cena · 7 d ↑ x % → y % ↓ z % · 30 d ↑ … → … ↓ …`
   - kam se přiklání většina (1 řádek se zdrojem),
   - nejpravděpodobnější scénář 30 d s pásmem v $ a spouštěčem,
   - hlavní riziko / událost s datem,
   a na konci 1 řádek o spolehlivosti z reports/predictions.md (nebo „zatím málo vyhodnocených predikcí“).
   Podrobný rozbor jen na vyžádání (reports/predikce_COIN.md).

Pravidla: popis, ne signál – na desk, skener, registr, riziko, demo ani peníze nesahá. Fakta jen se zdrojem.
Vrstva, která po ≥ 30 vyhodnoceních nepřidává nad historický základ (verdikt ❌), se do celku nezapočítává – to
rozhodují čísla, ne názor. Nejde o finanční poradenství.
