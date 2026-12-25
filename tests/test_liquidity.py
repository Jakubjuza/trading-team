"""Likvidita (research/liquidity.py) – výpočty bez sítě na odpovědích ve tvaru OKX v5."""
import json
from datetime import datetime, timedelta, timezone

from research import liquidity as L

NOW = datetime(2026, 12, 25, 19, 0, tzinfo=timezone.utc)


def okx_candles(n=168, start=100.0, step=0.0):
    """OKX vrací svíčky od nejnovější: [ts, o, h, l, c, vol, volCcy, volCcyQuote, confirm]."""
    t0 = int((NOW - timedelta(hours=n)).timestamp() * 1000)
    rows = []
    for i in range(n):
        c = start + step * i
        rows.append([str(t0 + i * 3_600_000), str(c), str(c * 1.002), str(c * 0.998), str(c), "10", "10", "1000", "1"])
    return rows[::-1]


def raw(price=100.0, candles=None):
    return {
        "instrument": {"instId": "X-USDT-SWAP", "ctVal": "0.1"},
        "ticker": {"last": str(price)},
        "book": {"bids": [["99.5", "100", "0", "2"], ["50", "999", "0", "1"]], "asks": [["100.5", "200", "0", "3"]]},
        "candles": candles or okx_candles(),
        "funding": {"fundingRate": "0.0001"},
        "oi": {"oi": "1000", "oiCcy": "100", "oiUsd": "1000000"},
        "liq": [{"bkPx": "99", "sz": "10", "side": "sell", "posSide": "long", "ts": str(int(NOW.timestamp() * 1000) - 600_000)},
                {"bkPx": "101", "sz": "5", "side": "buy", "posSide": "short", "ts": str(int(NOW.timestamp() * 1000) - 7_200_000)}],
    }


def test_book_binned_in_thousands_usd_and_outside_range_dropped():
    e = L.make_edges(100, 99, 101)
    assert abs(e[0] - 90) < 1e-9 and abs(e[-1] - 110) < 1e-9 and len(e) == L.NB + 1
    b = L.bin_book([["99.5", "100"], ["50", "999"]], e, 0.1)
    assert abs(sum(b) - 99.5 * 100 * 0.1 / 1000) < 0.01          # 0,995 tis. USD; úroveň 50 mimo pásmo


def test_liquidation_estimate_sides_and_already_crossed_levels():
    e = L.make_edges(100, 99, 101)
    cand = [[0, 100, 100.2, 99.8, 100, 1000]]
    ll, ls = L.liq_estimate(cand, 1_000_000, e, 100)
    lo_i = L.bin_index(e, 100.0 * (1 / 3 * (100.2 + 99.8 + 100) / 100) * (1 - 1 / 10 + L.MMR))
    assert ll[lo_i] > 0 and sum(ll) > 0 and sum(ls) > 0
    assert all(L.bin_index(e, 100) >= i for i, v in enumerate(ll) if v)          # longy pod cenou
    # svíčka, po které cena spadla o 15 %: likvidace longů 10× a 25× už proběhly → nepočítají se
    crash = [[0, 100, 100.2, 99.8, 100, 1000], [1, 85, 86, 84, 85, 1]]
    ll2, _ = L.liq_estimate(crash, 1_000_000, L.make_edges(85, 84, 101), 85)
    assert sum(ll2) < sum(ll) * 0.2


def test_pools_only_unswept_swings():
    rows = [[i, 100, 100, 100, 100] for i in range(20)]
    rows[5] = [5, 100, 104, 100, 100]          # swing high, později nepřekonané
    rows[12] = [12, 100, 103, 100, 100]
    rows[15] = [15, 100, 103.5, 100, 100]      # překoná 103 → swing 103 je sebraný
    p = L.pools(rows, 100, 90, 110)
    highs = [x["px"] for x in p if x["kind"] == "high"]
    assert 104 in highs and 103 not in highs
    assert any(x["kind"] == "round" for x in p)


def test_real_liquidations_only_last_hour():
    out = L.liq_last_hour(raw()["liq"], 0.1, int(NOW.timestamp() * 1000))
    assert out == {"long_usd": 99.0, "short_usd": 0.0}


def test_main_writes_page_shape_keeps_stale_coin_and_rolls_history(tmp_path):
    out = tmp_path / "liquidity.json"
    calls = {"n": 0}

    def fetch(coin):
        calls["n"] += 1
        if coin == "DOGE" and calls["n"] > len(L.COINS):
            raise RuntimeError("51001 Instrument ID does not exist")
        return raw()

    assert L.main(out, fetch, NOW - timedelta(hours=1)) == 0
    assert L.main(out, fetch, NOW) == 0
    d = json.loads(out.read_text())
    btc = d["coins"]["BTC"]
    for k in ("coin", "edges", "lo", "hi", "price", "updated", "book_bid", "book_ask", "liq_long", "liq_short",
              "liq_1h", "funding_pct", "candles", "pools", "hist"):
        assert k in btc
    assert len(btc["edges"]) == L.NB + 1 and len(btc["liq_long"]) == L.NB and len(btc["hist"]) == 2
    assert btc["funding_pct"] == 0.01 and btc["updated"] == NOW.isoformat(timespec="seconds")
    assert d["meta"]["id"] == "meta" and "DOGE" in d["meta"]["errors"]
    assert d["coins"]["DOGE"]["updated"] == (NOW - timedelta(hours=1)).isoformat(timespec="seconds")   # stará data se starým časem
    assert all(len(json.dumps(v, separators=(",", ":"))) < 256 * 1024 for v in d["coins"].values())


def test_history_keeps_only_last_24_hours(tmp_path):
    out = tmp_path / "liquidity.json"
    for h in range(30, -1, -1):
        L.main(out, lambda c: raw(), NOW - timedelta(hours=h))
    d = json.loads(out.read_text())
    assert len(d["coins"]["ETH"]["hist"]) == L.HIST_H
