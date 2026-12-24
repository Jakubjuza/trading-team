"""H3 (research/knowledge.md): skip_weekends: true zvlášť pro pullback_1d a donchian_1d.
Předem stanoveno: jiné parametry se nemění; IS/OOS 70/30, náhodné vstupy, náklady z config.
Přijmout jen při OOS ≥ 100 obchodů, OOS Ø R ≥ +0,05 R nad baseline, OOS > náhoda, IS nehorší,
zlepšení v obou polovinách OOS a na většině mincí."""
import json, sys
from pathlib import Path
import pandas as pd
import yaml
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scanner.evaluate import (DEFAULT_COSTS, load_history, evaluate_params, backtest, stats)
from scanner.calibrate import HISTORY_DAYS, strategies, strategy_params

cfg = yaml.safe_load((ROOT / "scanner/config.yaml").read_text(encoding="utf-8"))
costs = {**DEFAULT_COSTS, **cfg.get("costs", {})}
cost = costs["fee_pct"] + costs["slippage_pct"]
res = {}
for strat in strategies(cfg):
    sh = {}
    for t in cfg["tickers"]:
        d = load_history(t["symbol"], t["source"], strat["timeframe"], HISTORY_DAYS.get(strat["timeframe"], 730),
                         cfg.get("exchange", "kraken"), ROOT / "scanner/cache")
        if d is not None and len(d) > 300:
            sh[t["symbol"]] = (d, t.get("direction", cfg["direction"]))
    base = {**strategy_params(strat), "_setup": strat["setup"]}
    out = {}
    for name, p in (("base", base), ("skip_weekends", {**base, "skip_weekends": True})):
        sp = evaluate_params(sh, p, cost, split_at=0.7, with_random=True)
        # OOS po polovinách a po mincích
        halves, coins, wk = {"h1": [], "h2": []}, {}, {"weekday": [], "weekend": []}
        for sym, (df, dirs) in sh.items():
            cut = int(len(df) * 0.7); mid = cut + (len(df) - cut) // 2
            for dname in [dirs]:
                for k, (a, b) in (("h1", (cut, mid)), ("h2", (mid, len(df)))):
                    tr = backtest(df, p, dname, cost, a, b, setup=strat["setup"])
                    halves[k] += tr
                    coins.setdefault(sym, []).extend(tr)
                    for t in tr:
                        wk["weekend" if pd.Timestamp(t["time"]).weekday() >= 5 else "weekday"].append(t)
        out[name] = {"is": sp["is"], "oos": sp["oos"], "oos_h1": stats(halves["h1"]), "oos_h2": stats(halves["h2"]),
                     "oos_coins": {s: stats(v)["avg_r"] for s, v in coins.items()},
                     "oos_weekday": stats(wk["weekday"]), "oos_weekend": stats(wk["weekend"])}
    res[strat["name"]] = out
print(json.dumps(res, indent=1, ensure_ascii=False))
