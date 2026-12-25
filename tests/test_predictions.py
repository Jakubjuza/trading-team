"""🔮 Price Prediction Agent – zápis a měření predikcí, bez sítě, syntetická data."""
import json
import math

import numpy as np
import pandas as pd
import pytest

from research import predictions as pr


def daily(n=400, vol=0.03, seed=1, start="2025-11-01", drift=0.0):
    rng = np.random.default_rng(seed)
    c = 100 * np.exp(np.cumsum(rng.normal(drift, vol, n)))
    idx = pd.date_range(start, periods=n, freq="1D", tz="UTC")
    return pd.DataFrame({"Close": c}, index=idx)


def probs(u, s, d):
    return {"up": u, "side": s, "down": d}


def make_pred(price, created, final=probs(0.5, 0.3, 0.2), thr=5.0, layers=None, scenarios=None):
    return {"coin": "BTC", "price": price, "created": created,
            "horizons": {"7d": {"thr_pct": thr, "final": final, "base_rates": probs(1 / 3, 1 / 3, 1 / 3),
                                "layers": layers or {"technika": final, "makro": None}}},
            "scenarios": scenarios or []}


def test_base_rates_near_third_for_random_walk():
    br = pr.base_rates(daily(n=3000)["Close"], 7)
    assert br["n"] > 2500
    for o in pr.OUTCOMES:
        assert 0.25 < br[o] < 0.42
    assert abs(br["up"] + br["side"] + br["down"] - 1) < 0.01


def test_prepare_thresholds_symmetric():
    out = pr.prepare("BTC", frames={"BTC": daily()}, stats={})
    h = out["horizons"]["30d"]
    assert h["down_below"] < out["price"] < h["up_above"]
    assert math.isclose(math.log(h["up_above"] / out["price"]), -math.log(h["down_below"] / out["price"]), rel_tol=1e-3)
    assert out["horizons"]["30d"]["thr_pct"] > out["horizons"]["7d"]["thr_pct"]


def test_validate_rejects_bad_sums_and_unknown_layers():
    p = make_pred(100, "2026-01-01T00:00:00+00:00", final=probs(0.6, 0.3, 0.3))
    assert any("součet" in e for e in pr.validate(p))
    p = make_pred(100, "2026-01-01T00:00:00+00:00", layers={"astrologie": probs(1, 0, 0)})
    assert any("neznámá vrstva" in e for e in pr.validate(p))
    assert pr.validate(make_pred(100, "2026-01-01T00:00:00+00:00")) == []


def test_log_appends(tmp_path):
    path = tmp_path / "p.jsonl"
    pr.log_prediction(make_pred(100, "2026-01-01T00:00:00+00:00"), path=path)
    pr.log_prediction(make_pred(101, "2026-01-02T00:00:00+00:00"), path=path)
    assert len(pr.read_log(path)) == 2
    with pytest.raises(ValueError):
        pr.log_prediction(make_pred(100, "x", final=probs(1, 1, 1)), path=path)


def test_resolve_waits_for_horizon_and_classifies():
    idx = pd.date_range("2026-01-01", periods=10, freq="1D", tz="UTC")
    close = pd.Series([100, 101, 102, 103, 104, 105, 106, 110, 111, 112], index=idx, dtype=float)
    p = make_pred(100, "2026-01-01T00:00:00+00:00", thr=5.0,
                  scenarios=[{"name": "býčí", "horizon": "7d", "p": 0.5, "low": 108, "high": 120},
                             {"name": "medvědí", "horizon": "7d", "p": 0.5, "low": 80, "high": 108}])
    res = pr.resolve(p, "7d", close)
    assert res["end_price"] == 110 and res["outcome"] == "up" and res["scenario_hit"] == "býčí"
    assert pr.resolve(p, "7d", close.iloc[:5]) is None          # horizont ještě neuplynul


def test_resolve_measures_from_close_known_at_creation_not_stale_input():
    """Audit 25. 12. 2026: predikce z 19. 12. stála na close ze 16. 12.; horizont se měří od close známého při vzniku."""
    idx = pd.date_range("2026-01-01", periods=15, freq="1D", tz="UTC")
    close = pd.Series([100, 100, 100, 110, 110, 110, 110, 110, 110, 110, 110, 110, 111, 111, 111], index=idx, dtype=float)
    p = make_pred(100, "2026-01-05T06:40:00+00:00", thr=5.0)   # podklad 100 z 1.–3. 1., ale 4. 1. už bylo 110
    res = pr.resolve(p, "7d", close)
    assert res["start_price"] == 110 and res["outcome"] == "side"   # +0,9 %, ne +11 % z dnů, které agent viděl


def test_score_rewards_confident_correct_and_skips_null_layers():
    idx = pd.date_range("2026-01-01", periods=20, freq="1D", tz="UTC")
    close = pd.Series(np.linspace(100, 130, 20), index=idx)
    good = make_pred(100, "2026-01-01T00:00:00+00:00", final=probs(0.8, 0.15, 0.05))
    good["id"] = "a"
    bad = make_pred(100, "2026-01-01T00:00:00+00:00", final=probs(0.05, 0.15, 0.8))
    bad["id"] = "b"
    rows, stats = pr.score([good, bad], {"BTC": close})
    assert rows[0]["brier_final"] < rows[0]["brier_base"] < rows[1]["brier_final"]
    assert "makro" not in rows[0]["layers"]                       # null = vrstva bez dat se nehodnotí
    assert stats["horizons"]["7d"]["n"] == 2
    assert "málo dat" in stats["horizons"]["7d"]["verdict"]


def test_verdict_after_enough_data():
    assert pr.verdict(40, 0.1).startswith("✅")
    assert pr.verdict(40, -0.05).startswith("❌")


def test_city_state_keeps_latest_per_coin():
    a = make_pred(100, "2026-01-01T00:00:00+00:00")
    b = make_pred(120, "2026-01-05T00:00:00+00:00")
    st = pr.city_state([a, b], {"n": 0})
    assert len(st["coins"]) == 1 and st["coins"][0]["price"] == 120
    json.dumps(st, ensure_ascii=False)


def test_snapshot_roundtrip_used_as_fallback(tmp_path, monkeypatch):
    df = daily()
    done = pr.snapshot(["BTC", "ETH"], input_dir=tmp_path, frames={"BTC": df})
    assert done == ["BTC"]
    assert (tmp_path / "prep_BTC.json").exists() and not (tmp_path / "prep_ETH.json").exists()
    monkeypatch.setattr(pr, "live_frames", lambda coins: {})
    close = pr.load_close("BTC", input_dir=tmp_path)
    assert len(close) == len(df) and abs(close.iloc[-1] - df["Close"].iloc[-1]) < 1e-6
    with pytest.raises(SystemExit):
        pr.load_close("ETH", input_dir=tmp_path)
