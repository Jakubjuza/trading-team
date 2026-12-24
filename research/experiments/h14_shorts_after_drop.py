"""H14 (research/knowledge.md): shorty denních strategií po propadu BTC (20D výnos <= -15 %) vs. ostatní shorty.
Předem stanoveno: práh -15 %, sousední -10 / -20 %; IS/OOS 70/30 po mincích, náhodné vstupy, náklady z config.
Přijmout „vynechat“ jen při rozdílu >= 0,15 R, >= 100 OOS obchodech, výhodě nad náhodou a v sousedních prazích.

    python3 research/experiments/h14_shorts_after_drop.py
"""
import sys
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scanner import setups as st  # noqa: E402
from scanner.calibrate import HISTORY_DAYS, strategies, strategy_params  # noqa: E402
from scanner.evaluate import DEFAULT_COSTS, backtest, evaluate_params, load_history, stats  # noqa: E402

cfg = yaml.safe_load((ROOT / "scanner/config.yaml").read_text(encoding="utf-8"))
costs = {**DEFAULT_COSTS, **cfg.get("costs", {})}
COST = costs["fee_pct"] + costs["slippage_pct"]
hist = {}
for t in cfg["tickers"]:
    d = load_history(t["symbol"], t["source"], "1d", HISTORY_DAYS.get("1d", 730), cfg["exchange"], ROOT / "scanner/cache")
    hist[t["symbol"]] = (d, t.get("direction", cfg["direction"]))
btc20 = hist["BTC/USDT"][0]["Close"].pct_change(20)   # známo na zavření signální svíčky
orig_find = st.find


def after_drop(t, thr):
    r = btc20.get(pd.Timestamp(t), float("nan"))
    return r <= thr


def fmt(s):
    return f"{s['avg_r']:+.3f} ± {s['ci']:.3f} (n={s['n']})"


for strat in strategies(cfg):
    p = {**strategy_params(strat), "_setup": strat["setup"]}
    print(f"\n### {strat['name']}")
    for thr in (-0.10, -0.15, -0.20):
        g = {(k, d): [] for k in ("is", "oos") for d in (True, False)}
        for df, dirs in hist.values():
            cut = int(len(df) * 0.7)
            for k, (a, b) in (("is", (0, cut)), ("oos", (cut, len(df)))):
                for tr in backtest(df, p, dirs, COST, a, b, setup=strat["setup"]):
                    if tr["direction"] == "short":
                        g[k, after_drop(tr["time"], thr)].append(tr)
        for k in ("is", "oos"):
            print(f"práh {thr:.0%} {k}: shorty po propadu {fmt(stats(g[k, True]))} | ostatní shorty {fmt(stats(g[k, False]))}")
    for thr in (None, -0.10, -0.15, -0.20):
        if thr is None:
            st.find = orig_find
        else:
            st.find = lambda *a, _t=thr, **k: [s for s in orig_find(*a, **k)
                                               if not (s.direction == "short" and after_drop(s.hold_time, _t))]
        r = evaluate_params(hist, p, COST, split_at=0.7, with_random=True)
        print(f"varianta {'dnes' if thr is None else f'vynechat {thr:.0%}'}: IS {fmt(r['is'])} | OOS {fmt(r['oos'])} "
              f"náhoda {r['oos']['random_r']:+.3f}")
    st.find = orig_find
