"""Regrese: kalibrace (city.json → calibration) musí měřit skóre z okamžiku rozboru,
ne skóre přepočítané v signals_step až po pohybu ceny (únik budoucnosti do štítku)."""
from degen import city, onchain

MINT = "LeaK1111111111111111111111111111111111111pump"


class FakeRpc:
    kind = "public"

    def left(self):
        return 1000

    def left_paced(self):
        return self.left()


def test_label_keeps_score_from_analysis_time(monkeypatch):
    now = 1_800_000_000.0
    monkeypatch.setattr(onchain, "analyze", lambda rpc, t, deadline=None: {"top10": None, "bundle": 0.0, "dev": 0.0,
                                                                            "buyers": []})
    st = city.init_state({})
    st["tokens"][MINT] = {
        "mint": MINT, "symbol": "LEAK", "first_seen": now - 120, "created": now - 120, "mcap0": 10000,
        "signals": {}, "replies": 0, "hist": [],
        "mkt": {"mcap": 10000, "buys5": 20, "sells5": 20, "liq": None},
    }
    city.analyze_step(st, FakeRpc(), now, deadline=now + 1e12)
    t = st["tokens"][MINT]
    assert t["analyzed"] == now
    s0 = t["score"]
    # o minutu později coin zdvojnásobí cenu a kupci převažují – výsledek, který skóre z rozboru nemohlo znát
    later = now + 60
    t["mkt"] = {"mcap": 20500, "buys5": 80, "sells5": 5, "liq": None}
    t["hist"].append([int(later), 20500, None])
    city.signals_step(st, later)          # přepočítá živé skóre (coin je mladší než 15 min) – pro signály v pořádku
    assert t["score"] > s0
    city.label_step(st, later)
    lab = st["labels"][-1]
    assert lab["label"] == "TP"
    assert lab["score"] == s0, f"kalibrace zapsala přepočítané skóre {lab['score']} místo {s0} z rozboru"
    assert lab.get("mint") == MINT and lab.get("analyzed") == int(now)
    cal = city.calibration(st)
    assert cal["buckets"][0]["n"] == 1 and cal["buckets"][0]["TP"] == 1   # 0–49, ne 50–69
