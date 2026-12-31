"""H11, H13, H20 (research/knowledge.md): rozklad 🧭 Ensemble na signál × škálování a rozšířené kanály.
Pravidla, náklady a období podle research/experiments/ensemble.py; nic se neladí.
H13: stejný signál s pevnou vahou 1/8 (přepočteno na stejnou Ø expozici). H20: škálované držení (vždy long),
stejná Ø expozice. H11: kanály 5–360 dní (dnešních pět + 5 a 360); sousedi = bez jednoho z kanálů.

    python3 research/experiments/h11_h13_h20_ensemble.py scanner/cache
"""
import numpy as np
import pandas as pd

import ensemble as E

frames = {c: E.load(c) for c in E.COINS}
idx = frames["BTC"].index
rets = pd.DataFrame({c: f["Close"].pct_change() for c, f in frames.items()}).reindex(idx)
start = idx[200]
ones = {c: pd.Series(1.0, index=f.index) for c, f in frames.items()}
scale = {c: np.minimum(1, 0.40 / (f["Close"].pct_change().rolling(30).std() * np.sqrt(365))) for c, f in frames.items()}


def signals(windows):
    old, E.WINDOWS = E.WINDOWS, windows
    try:
        return {c: E.coin_signal(f) for c, f in frames.items()}
    finally:
        E.WINDOWS = old


def weights(sig, scaled):
    return pd.DataFrame({c: (sig[c] * (scale[c] if scaled else scale[c].notna()) / len(E.COINS)).reindex(idx).fillna(0)
                         for c in E.COINS})


def run(name, w, expo=None):
    m = w.index >= start
    if expo is not None:
        w = w * (expo / w[m].sum(axis=1).mean())
    cost = w.diff().abs().sum(axis=1).fillna(0) * E.COST
    r = ((w.shift(1) * rets.fillna(0)).sum(axis=1) - cost)[m]
    a, i, o, h = E.stats(r), E.stats(r, end=E.OOS), E.stats(r, E.OOS, E.HOLD), E.stats(r, E.HOLD)
    print(f"{name:28} expo {w[m].sum(axis=1).mean():.1%} | celé {a['Sharpe']} dd {a['max propad']} | IS {i['Sharpe']} | "
          f"OOS {o['Sharpe']} dd {o['max propad']} | odložený rok {h['Sharpe']} dd {h['max propad']} {h['výnos/rok']}")
    return w[m].sum(axis=1).mean()


print(f"data {idx[0]:%Y-%m-%d} – {idx[-1]:%Y-%m-%d}")
base = signals(E.WINDOWS)
expo = run("ensemble dnes", weights(base, True))
run("H13 pevná váha", weights(base, False), expo)
run("H20 škálované držení", weights(ones, True), expo)
wide = [5, *E.WINDOWS, 360]
run("H11 5–360 (7 kanálů)", weights(signals(wide), True))
for x in wide:
    run(f"  bez {x}", weights(signals([w for w in wide if w != x]), True))
