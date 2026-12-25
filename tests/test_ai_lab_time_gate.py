"""Regrese: od kola TT_FROM_ROUND nesmí kolo přidat strategii bez Testu v čase (pozastavený test = zavřená brána)."""
import json

from research import ai_lab as al


def _fake_evo(frames, F, seed=None):
    st = {"is": {"n": 900, "mean_r": 0.2, "t": 6.0}, "oos": {"n": 400, "mean_r": 0.15, "t": 3.2},
          "hold": {"n": 300, "mean_r": 0.08, "t": 1.4}}
    g = {"conds": [["rsi14", ">", 0.9]], "dir": 1, "hold": 8, "stop": 2.0}
    return {"tested": 10, "thr": {"rsi14": {0.9: 70.0}}, "top": [{"genome": g, "fitness": 5.0, "splits": st, "oos_ok": True}],
            "winner": None, "random_oos_ok": 0, "top_oos_ok": 1}


def _prefill(path, n):
    path.write_text(json.dumps({"rounds": [{"n": i + 1} for i in range(n)], "registry": []}))


def test_no_addition_without_time_test(monkeypatch, tmp_path):
    monkeypatch.setattr(al, "ROUNDS", tmp_path / "r.json")
    monkeypatch.setattr(al, "evolve", _fake_evo)
    monkeypatch.setattr(al, "genome_text", lambda g, thr=None: "pravidlo")
    _prefill(tmp_path / "r.json", al.TT_FROM_ROUND - 1)            # další kolo = TT_FROM_ROUND
    R = al.run_round({}, {}, None, None, tt=None)
    assert R["registry"] == [] and R["rounds"][-1]["added"] is None
    assert "Test v čase" in R["rounds"][-1]["reason"]


def test_addition_before_time_test_era_unchanged(monkeypatch, tmp_path):
    monkeypatch.setattr(al, "ROUNDS", tmp_path / "r.json")
    monkeypatch.setattr(al, "evolve", _fake_evo)
    monkeypatch.setattr(al, "genome_text", lambda g, thr=None: "pravidlo")
    _prefill(tmp_path / "r.json", 2)
    R = al.run_round({}, {}, None, None, tt=None)
    assert len(R["registry"]) == 1


def test_addition_with_passing_time_test(monkeypatch, tmp_path):
    monkeypatch.setattr(al, "ROUNDS", tmp_path / "r.json")
    monkeypatch.setattr(al, "evolve", _fake_evo)
    monkeypatch.setattr(al, "genome_text", lambda g, thr=None: "pravidlo")
    _prefill(tmp_path / "r.json", al.TT_FROM_ROUND - 1)
    R = al.run_round({}, {}, None, None, tt=lambda g: {"pass": True})
    assert len(R["registry"]) == 1
