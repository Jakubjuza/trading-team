"""Regrese: atlas.simulate nesmí počítat obchody s degenerovaným rizikem (ATR rozpadlé na nulových svíčkách)."""
import numpy as np
import pandas as pd

from research.experiments import strategy_atlas as atlas


def _frame(n=400, flat_from=50, flat_to=330, seed=3):
    rng = np.random.default_rng(seed)
    c = 100 * np.exp(np.cumsum(rng.normal(0, 0.01, n)))
    c[flat_from:flat_to] = c[flat_from]                       # dlouhý úsek bez obchodů: O = H = L = C
    o = np.r_[c[0], c[:-1]]
    o[flat_from:flat_to] = c[flat_from]
    h = np.maximum(o, c) * (1 + np.where((np.arange(n) >= flat_from) & (np.arange(n) < flat_to), 0, 0.003))
    l = np.minimum(o, c) * (1 - np.where((np.arange(n) >= flat_from) & (np.arange(n) < flat_to), 0, 0.003))
    idx = pd.date_range("2020-01-01", periods=n, freq="1h", tz="UTC")
    return pd.DataFrame({"Open": o, "High": h, "Low": l, "Close": c, "Volume": 1.0}, index=idx)


def test_degenerate_atr_trade_is_skipped():
    df = _frame()
    z = atlas.Ind(df)
    i = 320                                                   # signál na konci plochého úseku: ATR ~ (13/14)^270 × původní
    assert z.atr[i] / z.c[i] < 1e-6
    ent = np.array([i], np.int64)
    ii, xx, gg, rf = atlas.simulate(z.o, z.h, z.l, z.c, z.atr, ent, np.zeros(len(z.c), bool), 1, 0.0, 0.0, 0.0, False, 50)
    assert len(ii) == 0                                       # dřív: 1 obchod s R = g / rf řádově 1e6+
    r = (gg - 2 * atlas.COSTS[atlas.MAIN]) / rf
    assert np.all(np.abs(r) < 1e3)


def test_normal_trade_unchanged():
    df = _frame(flat_from=10, flat_to=10)                     # bez plochého úseku
    z = atlas.Ind(df)
    ent = np.array([100, 200], np.int64)
    ii, xx, gg, rf = atlas.simulate(z.o, z.h, z.l, z.c, z.atr, ent, np.zeros(len(z.c), bool), 1, 2.0, 0.0, 3.0, False, 50)
    assert len(ii) == 2 and np.all(rf >= atlas.MIN_RF)
