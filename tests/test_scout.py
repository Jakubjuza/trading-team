import json
import random
from datetime import datetime, timedelta, timezone

import pytest

from research import scout

NOW = datetime(2026, 11, 29, 12, tzinfo=timezone.utc)

MARKETS = [
    {"id": "bitcoin", "symbol": "btc", "name": "Bitcoin", "market_cap_rank": 1, "current_price": 90000.0,
     "circulating_supply": 19.9e6, "max_supply": 21e6, "total_supply": 19.9e6, "price_change_percentage_24h": 1.0},
    {"id": "tether", "symbol": "usdt", "name": "Tether", "market_cap_rank": 3, "current_price": 1.0,
     "circulating_supply": 1e11, "max_supply": None, "total_supply": 1e11},
    {"id": "litecoin", "symbol": "ltc", "name": "Litecoin", "market_cap_rank": 20, "current_price": 80.0,
     "circulating_supply": 83.9e6, "max_supply": 84e6, "total_supply": 84e6},
    {"id": "starknet", "symbol": "strk", "name": "Starknet", "market_cap_rank": 80, "current_price": 0.2,
     "circulating_supply": 3e9, "max_supply": 10e9, "total_supply": 10e9},
    {"id": "near", "symbol": "near", "name": "NEAR Protocol", "market_cap_rank": 30, "current_price": 3.0,
     "circulating_supply": 1.2e9, "max_supply": None, "total_supply": 1.25e9},
]


def universe():
    return scout.parse_markets(MARKETS)


def test_parse_markets_drops_stables():
    syms = [c["sym"] for c in universe()]
    assert "USDT" not in syms and syms[0] == "BTC"


def test_matchers_name_ticker_and_blocked_words():
    ms = dict(scout.matchers(universe()))
    assert ms["LTC"].search("Litecoin jumps 10% after ETF filing")
    assert ms["LTC"].search("Traders pile into LTC")
    assert ms["STRK"].search("$STRK unlock next week")
    assert not ms["NEAR"].search("Bitcoin near $90k as traders wait")        # běžné slovo se nepočítá
    assert ms["NEAR"].search("NEAR Protocol partners with Google Cloud")
    assert not ms["LTC"].search("Bitcoin rallies")


def test_tags():
    assert "unlock" in scout.tags_of("Starknet to unlock 127M STRK tokens")
    assert "airdrop" in scout.tags_of("New airdrop claim portal opens for TGE")
    assert "partnership" in scout.tags_of("Chainlink partners with Swift")


def _items(n, title, hours_ago=1, src_prefix="Src"):
    return [{"title": f"{title} #{i}", "link": f"https://x/{i}", "time": (NOW - timedelta(hours=hours_ago)).isoformat(),
             "source": f"{src_prefix}{i % 4}"} for i in range(n)]


def test_mentions_dedup_and_buzz_rule():
    st = {}
    u = universe()
    scout.add_mentions(st, _items(6, "Litecoin soars on ETF hopes"), u, NOW)
    scout.add_mentions(st, _items(6, "Litecoin soars on ETF hopes"), u, NOW)       # stejné titulky podruhé
    assert sum(1 for m in st["mentions"] if m["sym"] == "LTC") == 6
    rows = {r["sym"]: r for r in scout.buzz_table(st, u, NOW)}
    assert rows["LTC"]["hot"] and rows["LTC"]["sources"] == 4


def test_buzz_needs_rise_over_baseline():
    st = {}
    u = universe()
    for d in range(1, 8):                                                           # 6 zmínek denně už týden
        scout.add_mentions(st, _items(6, f"Litecoin news day {d}", hours_ago=24 * d + 2), u, NOW)
    scout.add_mentions(st, _items(6, "Litecoin today"), u, NOW)
    rows = {r["sym"]: r for r in scout.buzz_table(st, u, NOW)}
    assert rows["LTC"]["n24"] == 6 and not rows["LTC"]["hot"]


def test_supply_table():
    sup = scout.supply_table(universe())
    assert [r["sym"] for r in sup["fully"]] == ["LTC"]                               # 83,9/84 = 99,9 %
    assert sup["dilute"][0]["sym"] == "STRK" and sup["dilute"][0]["pct"] == 30.0
    assert sup["uncapped"] == 1


def test_picks_and_evaluation_vs_btc():
    st = {}
    u = universe()
    scout.add_mentions(st, _items(6, "Litecoin soars on ETF hopes"), u, NOW)
    buzz = scout.buzz_table(st, u, NOW)
    ai = {"watch": [{"coin": "STRK", "kind": "unlock", "thesis": "short-watch", "why": "velký unlock"}]}
    added = scout.new_picks(st, buzz, [], u, ai, NOW, rng=random.Random(1))
    kinds = sorted(p["kind"] for p in added)
    assert kinds == ["ai-unlock", "buzz", "control"]
    again = scout.new_picks(st, buzz, [], u, ai, NOW + timedelta(hours=4), rng=random.Random(1))
    assert again == []                                                              # žádné duplicity
    later = NOW + timedelta(days=7, hours=1)
    prices = {"bitcoin": 99000.0, "litecoin": 96.0, "starknet": 0.18, "near": 3.0}   # BTC +10 %, LTC +20 %, STRK −10 %
    scout.evaluate(st, prices, later)
    ev = {p["kind"]: p["eval"].get("7d") for p in st["picks"]}
    assert ev["buzz"]["hit"] and ev["buzz"]["rel"] == pytest.approx(10.0)
    assert ev["ai-unlock"]["hit"] and ev["ai-unlock"]["rel"] == pytest.approx(-20.0)
    stats = scout.pick_stats(st["picks"])
    assert stats["buzz"]["n7"] == 1 and stats["ai"]["hit7"] == 100.0


def test_pick_without_price_gets_price_later():
    st = {}
    u = [dict(c, price=None) for c in universe()]
    scout.new_picks(st, [], [], u, {"watch": [{"coin": "LTC", "thesis": "low-vol"}]}, NOW, control=False)
    p = st["picks"][0]
    assert p["p0"] is None
    scout.evaluate(st, {"bitcoin": 90000.0, "litecoin": 80.0}, NOW + timedelta(hours=5))
    assert p["p0"] == 80.0 and p["eval"] == {}


def test_run_offline_with_fake_get(tmp_path, monkeypatch):
    monkeypatch.setattr(scout, "AI", tmp_path / "scout_ai.json")
    rss = ("<rss><channel>" + "".join(
        f"<item><title>Litecoin rally {i} as ETF nears</title><link>https://n/{i}</link>"
        f"<pubDate>Sun, 29 Nov 2026 10:0{i}:00 GMT</pubDate></item>" for i in range(3)) + "</channel></rss>")

    def get(url):
        if "coins/markets" in url:
            return json.dumps(MARKETS)
        if "search/trending" in url:
            return json.dumps({"coins": [{"item": {"id": "starknet", "symbol": "STRK", "name": "Starknet"}}]})
        if "simple/price" in url:
            return "{}"
        if "reddit" in url:
            raise OSError("blocked")
        return rss

    st = {}
    out, added = scout.run(st, NOW, get=get, rng=random.Random(2))
    assert out["sources"]["Reddit r/altcoin"].startswith("chyba")
    assert out["totals"]["mentions24"] > 0 and any(r["sym"] == "LTC" for r in out["buzz"])
    assert any(p["kind"] == "trending" for p in added)
    md = scout.report(out)
    assert "Lovec talentů" in md and "Nejde o finanční poradenství." in md
    out2, _ = scout.run(st, NOW + timedelta(minutes=5), merge_only=True)
    assert out2["supply"]["fully"] and out2["buzz"]


def test_ai_pick_without_id_resolved_on_next_run(tmp_path, monkeypatch):
    ai = tmp_path / "scout_ai.json"
    ai.write_text(json.dumps({"watch": [{"coin": "LTC", "thesis": "low-vol", "why": "plně v oběhu"}]}))
    monkeypatch.setattr(scout, "AI", ai)
    st = {}
    scout.run(st, NOW, merge_only=True)
    assert st["picks"][0]["cid"] is None

    def get(url):
        if "coins/markets" in url:
            return json.dumps(MARKETS)
        if "search/trending" in url:
            return json.dumps({"coins": []})
        raise OSError("offline")

    scout.run(st, NOW + timedelta(hours=4), get=get, rng=random.Random(3))
    p = next(p for p in st["picks"] if p["sym"] == "LTC")
    assert p["cid"] == "litecoin" and p["p0"] == 80.0


def test_new_tips_only_new_items_with_links():
    old = {"items": [{"kind": "unlock", "coin": "ARB", "date": "2026-12-16", "title": "Unlock ARB",
                      "sources": [{"url": "https://a"}]}], "watch": [{"coin": "ARB", "kind": "unlock", "thesis": "short-watch"}]}
    new = {"items": old["items"] + [{"kind": "airdrop", "coin": None, "name": "Projekt <X>", "title": "TGE & airdrop",
                                     "sources": [{"title": "Blog", "url": "https://blog.example/x"}]}],
           "watch": old["watch"] + [{"coin": "NIGHT", "kind": "buzz", "thesis": "long-watch", "why": "momentum"}],
           "premarket": [{"asset": "XYZ", "venue": "Bybit", "quote": 1.2, "unit": "USD za token", "premium_pct": 50.0,
                          "reference": {"kind": "listing_price", "value": 0.8}, "status": "listováno",
                          "sources": [{"url": "https://p"}]}]}
    items, watch, pre = scout.new_tips(new, old)
    assert [i["kind"] for i in items] == ["airdrop"] and [w["coin"] for w in watch] == ["NIGHT"] and len(pre) == 1
    msgs = scout.tip_messages(items, watch, pre)
    assert len(msgs) == 1 and "<b>Draft City" in msgs[0]
    assert '<a href="https://blog.example/x">Blog</a>' in msgs[0] and "Projekt &lt;X&gt;" in msgs[0]
    assert "+50 %" in msgs[0] and "NIGHT" in msgs[0]
    assert scout.tip_messages([], [], []) == []


def test_tip_messages_split_long():
    items = [{"kind": "risk", "coin": f"C{i}", "title": "x" * 300, "sources": [{"url": f"https://s/{i}"}]} for i in range(30)]
    msgs = scout.tip_messages(items, [], [])
    assert len(msgs) > 1 and all(len(m) <= 3800 for m in msgs)
