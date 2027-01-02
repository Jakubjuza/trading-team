import time

import pytest

from degen import city, crew, onchain, paper, safety, sources

NOW = 1_800_000_000


def mk(**k):
    return {"mcap": 60000, "liq": 20000, "sol_px": 60, "dex": "pumpswap", "graduated": True, "buys5": 70, "sells5": 30,
            "vol5": 9000, "vol1h": 12000, **k}


def test_spike_and_rules():
    assert crew.spike(mk(), 15 * 60) == pytest.approx(6.0)            # 3 000 $ za 10 min před tím = 1 500 $ / 5 min
    assert crew.spike(mk(vol1h=9000), 15 * 60) is None                # nic před skokem → nejde spočítat
    t = {"mkt": mk()}
    assert crew.wants(t, 15 * 60)
    assert not crew.wants({"mkt": mk(), "vetoes": ["x"]}, 15 * 60)
    assert not crew.wants({"mkt": mk(mcap=13e6)}, 15 * 60)
    assert not crew.wants({"mkt": mk(buys5=50, sells5=50)}, 15 * 60)
    assert not crew.wants(t, 5 * 60)


def test_size_cap_and_five_positions():
    a = paper.new_account("osadka")
    m = mk(liq=1e6)
    for i in range(6):
        ok = paper.order(a, f"M{i}", "S", "osadka", m, NOW)
        assert ok == (i < 5)
    assert all(o["size"] <= 40 for o in a["pending"].values())
    paper.fill_pending(a, {f"M{i}": m for i in range(5)}, NOW + 30)
    assert len(a["open"]) == 5 and a["cash"] >= -1e-6


def test_shift_rolls_and_partial_not_counted():
    st = city.init_state({})
    begin = crew.shift_id(NOW) * crew.SHIFT + crew.OFFSET
    crew.roll(st, {}, begin + 7200)                                   # nasazeno uprostřed směny
    a = st["accounts"]["osadka"]
    assert a["cash"] == 200
    m = mk(liq=1e6)
    paper.order(a, "M", "S", "osadka", m, begin + 7300)
    paper.fill_pending(a, {"M": m}, begin + 7330)
    closed = crew.roll(st, {"M": mk(liq=1e6, mcap=120000)}, begin + crew.SHIFT + 30)
    assert closed[0]["why"] == "konec směny" and closed[0]["pnl"] > 30
    assert not st["shifts"][0]["full"] and st["shifts"][0]["end"] > 230
    assert a["cash"] == 200 and not a["open"]
    crew.roll(st, {}, begin + 2 * crew.SHIFT + 20)
    s = crew.summary(st)
    assert s["stats"]["n"] == 1 and s["stats"]["median"] == 200 and s["stats"]["hit"] == 0


def test_monkey_restarts_but_strategy_does_not():
    st = city.init_state({})
    st["accounts"]["opice"].update(cash=242.0, n=196, wins=27)
    st["accounts"]["kopie"]["cash"] = 200.0
    city.init_state(st)
    assert st["accounts"]["opice"]["cash"] == 1000 and st["monkey_rounds"][0]["n"] == 196
    assert st["accounts"]["kopie"]["cash"] == 200.0


def test_holders_from_rugcheck(monkeypatch):
    rep = {"topHolders": [{"address": "VA", "owner": "CURVE", "pct": 60.0}] + [{"address": f"A{i}", "owner": f"O{i}", "pct": 2.0}
                                                                            for i in range(12)],
           "knownAccounts": {"CURVE": {"name": "Pump Fun", "type": "AMM"}}, "creator": "DEV", "totalHolders": 80}
    monkeypatch.setattr(safety, "rugcheck_holders", lambda m: safety.parse_holders(rep))

    class R:
        kind = "public"
    top, src = onchain.top10_of(R(), {"mint": "M"}, 1e9)
    assert top == pytest.approx(0.20) and src == "rugcheck"


def test_rpc_budget_is_paced():
    r = sources.Rpc({})
    r.limit = 8000
    day = (int(time.time()) // 86400) * 86400
    assert 0 < r.left_paced(day + 60) < 300
    r.b["used"] = 1500
    assert r.left_paced(day + 4 * 3600) < 60 < r.left_paced(day + 8 * 3600)
    r.b["used"] = 6500
    assert r.left_paced(day + 86000) < 0 < r.left()


def test_detail_fills_creator_and_socials(monkeypatch):
    monkeypatch.setattr(sources, "pump_detail", lambda m: sources.norm_pump(
        {"mint": m, "creator": "DEV", "twitter": "https://x.com/a", "created_timestamp": NOW * 1000}))
    st, t = city.init_state({}), {"mint": "Xpump", "src": "gecko", "creator": None, "twitter": False}
    city.fill_detail(st, t, NOW)
    assert t["creator"] == "DEV" and t["twitter"] and city.creator_count(st, t) == 0
