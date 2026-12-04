#!/usr/bin/env python3
"""🔭 Lovec talentů (Draft City v Agentownu) – o kterých mincích se mluví, co je čeká a kolik supply je už v oběhu.

Měřená část bez AI (GitHub Actions každé 4 h, workflow „Lovec talentů – měření“):
  1. vesmír    250 největších mincí z CoinGecko (bez stablecoinů): cena, změna 24 h / 7 d, supply v oběhu × max.,
  2. zmínky    titulky z médií, Google News a Redditu (stejné zdroje jako radar vyprávění + témata airdrop, unlock,
               partnerství, listing); každá zpráva se počítá jen jednou, každá mince podle jména nebo tickeru,
  3. buzz      zmínky za 24 h proti průměru předchozích 7 dní; kandidát „o čem se mluví“ = ≥ 5 zmínek za 24 h
               z ≥ 3 různých zdrojů a ≥ 3× víc než obvykle (pravidlo stanovené předem, mění se jen po testu),
  4. supply    podíl oběžné supply na max. supply → „plně v oběhu“ (≥ 99 %) a „nejvíc tokenů teprve přijde“,
  5. měření    každý kandidát (buzz, CoinGecko trending, kandidáti AI lovce z research/scout_ai.json a náhodná
               kontrolní mince) se zapíše s cenou a po 7 a 30 dnech se změří výnos proti BTC → úspěšnost podle druhu.

AI část (agent talent-scout, naplánovaná úloha) zapisuje research/scout_ai.json: partnerství, listingy, airdropy,
unlocky s datem a % supply, rizika – vždy se zdrojem. Tenhle skript ji jen sloučí a změří (--merge).

Je to popis a seznam kandidátů ke sledování, ne vstupní signál: na skener, registr, riziko, demo ani peníze nesahá.

Použití:
    python3 research/scout.py            # měření (síť), zápis scout.json, reports/scout.md, Telegram jen s SCOUT_TG=1
    python3 research/scout.py --merge    # jen sloučí scout_ai.json s posledním měřením (bez sítě)
"""
import argparse
import json
import os
import random
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from research import events as ev  # noqa: E402

STATE = ROOT / "research" / "scout_state.json"     # zmínky 14 dní, viděné titulky, kandidáti a jejich měření
AI = ROOT / "research" / "scout_ai.json"           # zápis AI lovce (agent talent-scout)
OUT = ROOT / "research" / "scout.json"             # přehled pro Agentown (kolekce `scout`, dokument `state`)
REPORT = ROOT / "reports" / "scout.md"
PAGE = "https://claude.ai/artifact/HQXaGfrfq9XZhVcnFMmYi8"

CG = "https://api.coingecko.com/api/v3"
KEEP_DAYS = 14
HORIZONS = (7, 30)
# pravidlo kandidáta „o čem se mluví“ (předem stanovené)
BUZZ_MIN_24H, BUZZ_MIN_SOURCES, BUZZ_MIN_RATIO = 5, 3, 3.0
FULL_PCT = 99.0

STABLES = {"USDT", "USDC", "DAI", "USDE", "FDUSD", "TUSD", "USDD", "PYUSD", "USDS", "FRAX", "USD1", "RLUSD", "USDP",
           "GUSD", "LUSD", "EURC", "EURS", "USDX", "USDB", "USD0", "SUSDE", "SUSDS", "BUIDL", "USYC", "USTB", "USDF",
           "XAUT", "PAXG", "WBTC", "WETH", "STETH", "WSTETH", "WEETH", "RETH", "CBBTC", "CBETH", "METH", "EZETH",
           "RSETH", "LBTC", "SOLVBTC", "BTCB", "WBETH", "JITOSOL", "MSOL", "BNSOL", "SAVAX", "OSETH", "TBTC"}
# tickery a jména, která jsou zároveň běžná slova nebo zkratky ve zprávách – počítají se jen jako $TICKER
BLOCK_SYM = {"THE", "FOR", "ONE", "ALL", "NOW", "NEW", "CEO", "USA", "SEC", "ETF", "FED", "CPI", "GDP", "API", "DAO",
             "NFT", "DEX", "CEX", "TVL", "ATH", "IPO", "GAS", "SUN", "MOVE", "BIG", "TOP", "WIN", "KEY", "SAFE", "TRUMP",
             "PEOPLE", "JUST", "BOME", "MEW", "HOME", "LINK", "NEAR", "BEAM", "FLOW", "ROSE", "MASK", "GALA", "HIGH",
             "BAND", "PRIME", "AI", "OP", "IP", "S"}
BLOCK_NAME = {"near", "flow", "official trump", "trump", "pi", "pi network", "beam", "rose", "mask", "just", "people",
              "prime", "sun", "gas", "move", "home", "safe", "story", "sonic", "celo", "kaia", "core", "zero", "virtual",
              "the graph", "graph", "pump", "stacks", "theta", "jupiter", "mantra", "aptos", "polygon", "sei",
              "hyperliquid", "internet computer", "bittensor"}
NAME_ALIASES = {"BTC": ["bitcoin"], "ETH": ["ethereum", "ether"], "BNB": ["binance coin"], "XRP": ["ripple"],
                "LINK": ["chainlink"], "NEAR": ["near protocol"], "AVAX": ["avalanche"], "POL": ["polygon"],
                "TRUMP": ["$trump"], "APT": ["aptos"], "SEI": ["sei network"], "HYPE": ["hyperliquid"],
                "ICP": ["internet computer"], "TAO": ["bittensor"], "STX": ["stacks"], "JUP": ["jupiter"],
                "OM": ["mantra"], "GRT": ["the graph"]}

TAGS = {
    "airdrop": r"\bairdrop\w*|\bTGE\b|token generation event|points? (program|season)|claim (window|portal)",
    "unlock": r"\bunlock\w*|\bvesting\b|cliff|token release|emission\w*",
    "partnership": r"\bpartner\w*|\bcollaborat\w*|\bintegrat\w*|\bteams? up\b|\bjoins? forces\b",
    "listing": r"\blist(s|ing|ed)\b|\bdelist\w*|\bspot trading\b|\bperpetual(s)? launch",
    "upgrade": r"\bupgrade\w*|\bhard ?fork\b|\bmainnet\b|\btestnet\b|\bv\d\b|\bmigration\b",
    "etf": r"\bETFs?\b|\bspot fund\b|\bS-1\b|\b19b-4\b",
    "hack": r"\bhack\w*|\bexploit\w*|\bdrain\w*|\bstolen\b|\bbreach\w*",
    "lawsuit": r"\blawsuit\b|\bsue[sd]?\b|\bcharges?\b|\bSEC (probe|action)\b|\bsettle\w*",
}

# zdroje titulků: radar vyprávění (média) + témata lovce. Reddit z Actions často neodpovídá – výpadek se jen zapíše.
SOURCES = {
    "CoinDesk": "https://www.coindesk.com/arc/outboundfeeds/rss/",
    "Cointelegraph": "https://cointelegraph.com/rss",
    "The Block": "https://www.theblock.co/rss.xml",
    "Decrypt": "https://decrypt.co/feed",
    "CryptoSlate": "https://cryptoslate.com/feed/",
    "Blockworks": "https://blockworks.co/feed",
    "Bitcoin Magazine": "https://bitcoinmagazine.com/feed",
    "Google News: altcoiny": ev.google_news("altcoin (rally OR surge OR soars OR trending OR plunge)"),
    "Google News: airdropy": ev.google_news("crypto airdrop (token OR TGE OR claim)"),
    "Google News: unlocky": ev.google_news("\"token unlock\" OR \"tokens unlock\" crypto"),
    "Google News: partnerství": ev.google_news("crypto (partnership OR partners OR integrates) blockchain"),
    "Google News: listingy": ev.google_news("(Binance OR Coinbase OR Upbit OR OKX OR Robinhood) (lists OR listing) token"),
    "Reddit r/CryptoCurrency": "https://www.reddit.com/r/CryptoCurrency/.rss",
    "Reddit r/CryptoMarkets": "https://www.reddit.com/r/CryptoMarkets/.rss",
    "Reddit r/altcoin": "https://www.reddit.com/r/altcoin/.rss",
}


def now_utc():
    return datetime.now(timezone.utc)


def _iso(t):
    return t.astimezone(timezone.utc).isoformat(timespec="seconds")


def _parse(ts):
    try:
        return datetime.fromisoformat(str(ts).replace("Z", "+00:00")).astimezone(timezone.utc)
    except (TypeError, ValueError):
        return None


def _get_json(url, get=None):
    if get:
        return json.loads(get(url))
    return ev._get(url, timeout=20).json()


# --- 1. vesmír a trending ----------------------------------------------------------------------
def parse_markets(rows):
    out = []
    for r in rows or []:
        sym = str(r.get("symbol") or "").upper()
        if not sym or sym in STABLES:
            continue
        circ, mx, tot = r.get("circulating_supply"), r.get("max_supply"), r.get("total_supply")
        out.append({"id": r.get("id"), "sym": sym, "name": r.get("name") or sym, "rank": r.get("market_cap_rank"),
                    "price": r.get("current_price"), "mcap": r.get("market_cap"),
                    "chg24": r.get("price_change_percentage_24h_in_currency", r.get("price_change_percentage_24h")),
                    "chg7d": r.get("price_change_percentage_7d_in_currency"),
                    "circ": circ, "max": mx, "total": tot})
    return out


def fetch_universe(get=None):
    url = (f"{CG}/coins/markets?vs_currency=usd&order=market_cap_desc&per_page=250&page=1"
           "&price_change_percentage=24h,7d")
    return parse_markets(_get_json(url, get))


def parse_trending(data):
    out = []
    for i, c in enumerate((data or {}).get("coins") or []):
        it = c.get("item") or {}
        sym = str(it.get("symbol") or "").upper()
        if sym and sym not in STABLES:
            d = it.get("data") or {}
            chg = (d.get("price_change_percentage_24h") or {}).get("usd")
            out.append({"id": it.get("id"), "sym": sym, "name": it.get("name") or sym, "pos": i + 1,
                        "rank": it.get("market_cap_rank"), "price": d.get("price"), "chg24": chg})
    return out


def fetch_trending(get=None):
    return parse_trending(_get_json(f"{CG}/search/trending", get))


def fetch_prices(ids, get=None):
    """{id: cena v USD} – pro kandidáty mimo 250 největších."""
    ids = [i for i in dict.fromkeys(ids) if i]
    out = {}
    for k in range(0, len(ids), 100):
        part = ids[k:k + 100]
        data = _get_json(f"{CG}/simple/price?vs_currencies=usd&ids={','.join(part)}", get)
        for i, v in (data or {}).items():
            if isinstance(v, dict) and v.get("usd") is not None:
                out[i] = float(v["usd"])
    return out


def fetch_headlines(get=None):
    get = get or (lambda url: ev._get(url, timeout=12).text)
    from research.narrative import parse_atom
    items, status = [], {}
    for name, url in SOURCES.items():
        try:
            raw = get(url)
            got = ev.parse_rss(raw, name) or parse_atom(raw, name)
            for x in got:
                x["source"] = name if not name.startswith("Google News") else (x.get("source") or name)
                x["feed"] = name
            items += got
            status[name] = f"ok ({len(got)})"
        except Exception as exc:  # noqa: BLE001 – výpadek zdroje se jen zapíše
            status[name] = f"chyba: {exc.__class__.__name__}"
    return items, status


# --- 2. zmínky ---------------------------------------------------------------------------------
def matchers(universe):
    """[(sym, regex)] – jméno bez přípon (Protocol, Network…), aliasy, $TICKER a ticker velkými písmeny."""
    out = []
    for c in universe:
        sym, name = c["sym"], c["name"].strip()
        pats = [rf"\${re.escape(sym)}\b"]
        base = re.sub(r"\s+(protocol|network|token|coin|chain|finance|labs|dao)$", "", name, flags=re.I).strip()
        for nm in {name.lower(), base.lower(), *NAME_ALIASES.get(sym, [])}:
            if nm.startswith("$"):
                continue
            if len(nm) >= 4 and nm not in BLOCK_NAME:
                pats.append(r"(?i:\b" + re.escape(nm) + r"\b)")
        if len(sym) >= 3 and sym not in BLOCK_SYM and sym.isalnum():
            pats.append(rf"(?<![\w$]){re.escape(sym)}(?!\w)")
        out.append((sym, re.compile("|".join(pats))))
    return out


def tags_of(title):
    return [k for k, rx in TAGS.items() if re.search(rx, title, flags=re.I)]


def add_mentions(state, items, universe, now):
    """Nové titulky → state['mentions'] [{t, sym, src, title, link, tags}]. Každý titulek jen jednou (seen)."""
    seen = state.setdefault("seen", {})
    ments = state.setdefault("mentions", [])
    ms = matchers(universe)
    added = 0
    for it in items:
        title = (it.get("title") or "").strip()
        if not title:
            continue
        key = ev.title_key(title)
        if key in seen:
            continue
        t = _parse(it.get("time")) or now
        if t > now + timedelta(hours=1) or t < now - timedelta(days=KEEP_DAYS):
            seen[key] = _iso(now)
            continue
        seen[key] = _iso(now)
        tg = tags_of(title)
        hit = [sym for sym, rx in ms if rx.search(title)]
        for sym in hit[:4]:                                          # souhrnné titulky o 10 mincích nic neřeknou
            ments.append({"t": _iso(t), "sym": sym, "src": it.get("source") or it.get("feed") or "?",
                          "title": title[:180], "link": it.get("link") or "", "tags": tg})
            added += 1
        if not hit and tg and set(tg) & {"airdrop", "unlock"}:         # airdrop / unlock bez známé mince (nový projekt)
            ments.append({"t": _iso(t), "sym": None, "src": it.get("source") or it.get("feed") or "?",
                          "title": title[:180], "link": it.get("link") or "", "tags": tg})
    cut = now - timedelta(days=KEEP_DAYS)
    state["mentions"] = [m for m in ments if (_parse(m["t"]) or now) >= cut]
    state["seen"] = {k: v for k, v in seen.items() if (_parse(v) or now) >= cut}
    return added


def buzz_table(state, universe, now):
    by = {c["sym"]: c for c in universe}
    d24, d7 = now - timedelta(hours=24), now - timedelta(days=8)
    agg = {}
    for m in state.get("mentions", []):
        if not m.get("sym"):
            continue
        t = _parse(m["t"]) or now
        a = agg.setdefault(m["sym"], {"n24": 0, "base": 0, "src": set(), "items": [], "tags": {}})
        if t >= d24:
            a["n24"] += 1
            a["src"].add(m["src"])
            a["items"].append(m)
            for tg in m.get("tags") or []:
                a["tags"][tg] = a["tags"].get(tg, 0) + 1
        elif t >= d7:
            a["base"] += 1
    rows = []
    for sym, a in agg.items():
        if a["n24"] == 0:
            continue
        base = a["base"] / 7.0
        ratio = a["n24"] / max(base, 0.5)
        c = by.get(sym, {})
        hot = a["n24"] >= BUZZ_MIN_24H and len(a["src"]) >= BUZZ_MIN_SOURCES and ratio >= BUZZ_MIN_RATIO
        items = sorted(a["items"], key=lambda m: m["t"], reverse=True)
        rows.append({"sym": sym, "name": c.get("name", sym), "id": c.get("id"), "n24": a["n24"],
                     "base": round(base, 2), "ratio": round(ratio, 2), "sources": len(a["src"]), "hot": hot,
                     "tags": dict(sorted(a["tags"].items(), key=lambda kv: -kv[1])),
                     "price": c.get("price"), "chg24": c.get("chg24"), "chg7d": c.get("chg7d"), "rank": c.get("rank"),
                     "news": [{"title": m["title"], "link": m["link"], "src": m["src"], "t": m["t"]} for m in items[:4]]})
    rows.sort(key=lambda r: (not r["hot"], -r["ratio"] * min(r["n24"], 20), -r["n24"]))
    return rows


def event_news(state, now, days=7):
    """Titulky o airdropech a unlockech za posledních 7 dní (i bez známé mince)."""
    cut = now - timedelta(days=days)
    out, seen = [], set()
    for m in sorted(state.get("mentions", []), key=lambda m: m["t"], reverse=True):
        tg = set(m.get("tags") or []) & {"airdrop", "unlock"}
        if not tg or (_parse(m["t"]) or now) < cut or m["title"] in seen:
            continue
        seen.add(m["title"])
        out.append({"kind": sorted(tg)[0], "sym": m.get("sym"), "title": m["title"], "link": m["link"],
                    "src": m["src"], "t": m["t"]})
    return out[:30]


# --- 4. supply ---------------------------------------------------------------------------------
def supply_table(universe, top=150):
    rows = []
    for c in universe[:top]:
        circ, mx, tot = c.get("circ"), c.get("max"), c.get("total")
        if not circ:
            continue
        cap = mx or None
        pct = 100.0 * circ / cap if cap else None
        pct_total = 100.0 * circ / tot if tot else None
        rows.append({"sym": c["sym"], "name": c["name"], "rank": c.get("rank"), "circ": circ, "max": mx, "total": tot,
                     "pct": round(min(pct, 100.0), 2) if pct is not None else None,
                     "pct_total": round(min(pct_total, 100.0), 2) if pct_total is not None else None,
                     "fully": bool(pct is not None and pct >= FULL_PCT), "uncapped": mx is None})
    fully = sorted([r for r in rows if r["fully"]], key=lambda r: r["rank"] or 999)
    dilute = sorted([r for r in rows if r["pct"] is not None and r["pct"] < 60], key=lambda r: r["pct"])
    return {"fully": fully, "dilute": dilute[:25], "n": len(rows),
            "uncapped": sum(1 for r in rows if r["uncapped"])}


# --- 5. kandidáti a měření ---------------------------------------------------------------------
def _pid(kind, sym, t):
    return f"{kind}:{sym}:{t[:10]}"


def add_pick(state, kind, sym, cid, thesis, why, now, price=None, btc=None, src=None, until=None):
    picks = state.setdefault("picks", [])
    since = now - timedelta(days=7)
    for p in picks:                                                  # stejná mince a druh nejvýš 1× za 7 dní
        if p["sym"] == sym and p["kind"] == kind and (_parse(p["t"]) or now) >= since:
            return None
    p = {"id": _pid(kind, sym, _iso(now)), "t": _iso(now), "kind": kind, "sym": sym, "cid": cid, "thesis": thesis,
         "why": why[:220], "p0": price, "btc0": btc, "src": src, "until": until, "eval": {}}
    picks.append(p)
    return p


def judge(thesis, ret, btc_ret):
    rel = ret - btc_ret
    if thesis == "short-watch":
        return rel < 0
    if thesis == "low-vol":
        return abs(ret) < abs(btc_ret)
    return rel > 0                                                    # long-watch, buzz, trending, kontrola


def evaluate(state, prices, now):
    """Doplní cenu vstupu tam, kde chyběla, a po 7/30 dnech výnos proti BTC."""
    btc = prices.get("bitcoin")
    done = 0
    for p in state.get("picks", []):
        cur = prices.get(p.get("cid"))
        if p.get("p0") is None:
            if cur is not None and btc is not None:
                p["p0"], p["btc0"], p["t"] = cur, btc, _iso(now)     # měří se od chvíle, kdy je cena známá
            continue
        t0 = _parse(p["t"]) or now
        for h in HORIZONS:
            k = f"{h}d"
            if k in p["eval"] or now < t0 + timedelta(days=h) or cur is None or btc is None or not p.get("btc0"):
                continue
            ret = 100.0 * (cur / p["p0"] - 1)
            bret = 100.0 * (btc / p["btc0"] - 1)
            p["eval"][k] = {"ret": round(ret, 2), "btc": round(bret, 2), "rel": round(ret - bret, 2),
                            "hit": bool(judge(p["thesis"], ret, bret)), "at": _iso(now)}
            done += 1
    return done


KIND_CS = {"buzz": "📣 o čem se mluví", "trending": "🔥 CoinGecko trending", "ai": "🤖 kandidáti AI lovce",
           "control": "🐒 náhodná kontrola"}


def pick_stats(picks):
    out = {}
    for kind in KIND_CS:
        ps = [p for p in picks if (p["kind"] if p["kind"] in KIND_CS else "ai") == kind]
        row = {"n": len(ps)}
        for h in HORIZONS:
            ev_ = [p["eval"][f"{h}d"] for p in ps if f"{h}d" in p.get("eval", {})]
            row[f"n{h}"] = len(ev_)
            row[f"hit{h}"] = round(100.0 * sum(e["hit"] for e in ev_) / len(ev_), 1) if ev_ else None
            row[f"rel{h}"] = round(sum(e["rel"] for e in ev_) / len(ev_), 2) if ev_ else None
        out[kind] = row
    return out


def new_picks(state, buzz, trending, universe, ai, now, rng=None, control=True):
    by_sym = {c["sym"]: c for c in universe}
    by_id = {c["id"]: c for c in universe}
    btc = (by_sym.get("BTC") or {}).get("price")
    added = []
    for r in buzz:
        if r["hot"] and r.get("id") and r["sym"] != "BTC":
            why = f"{r['n24']} zmínek za 24 h ({r['sources']} zdrojů, {r['ratio']}× víc než obvykle)"
            p = add_pick(state, "buzz", r["sym"], r["id"], "long-watch", why, now, r.get("price"), btc,
                         src=(r["news"][0]["link"] if r.get("news") else None))
            if p:
                added.append(p)
    for r in trending[:3]:
        c = by_id.get(r["id"]) or {}
        p = add_pick(state, "trending", r["sym"], r["id"], "long-watch", f"CoinGecko trending #{r['pos']}", now,
                     c.get("price") if c else r.get("price"), btc)
        if p:
            added.append(p)
    for w in (ai or {}).get("watch") or []:
        sym = str(w.get("coin") or "").upper()
        c = by_sym.get(sym)
        if not sym or sym in STABLES:
            continue
        thesis = w.get("thesis") if w.get("thesis") in ("long-watch", "short-watch", "low-vol") else "long-watch"
        p = add_pick(state, f"ai-{w.get('kind') or 'watch'}", sym, (c or {}).get("id") or w.get("cg_id"), thesis,
                     w.get("why") or "", now, (c or {}).get("price"), btc, src=w.get("source"), until=w.get("until"))
        if p:
            added.append(p)
    pool = [c for c in universe[:100] if c["sym"] != "BTC"]
    if control and pool and not any(p["kind"] == "control" and p["t"][:10] == _iso(now)[:10] for p in state.get("picks", [])):
        c = (rng or random.Random(_iso(now)[:10])).choice(pool)
        p = add_pick(state, "control", c["sym"], c["id"], "long-watch", "náhodná mince z top 100 (měřítko)", now,
                     c.get("price"), btc)
        if p:
            added.append(p)
    return added


# --- výstup ------------------------------------------------------------------------------------
def load_json(path, default):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def build(state, universe, trending, status, ai, now):
    buzz = buzz_table(state, universe, now)
    picks = state.get("picks", [])
    recent = sorted(picks, key=lambda p: p["t"], reverse=True)[:60]
    sup = supply_table(universe) if universe else state.get("last_supply") or {"fully": [], "dilute": [], "n": 0}
    if universe:
        state["last_supply"] = sup
    srcs_ok = sum(1 for v in status.values() if str(v).startswith("ok"))
    return {
        "updated": _iso(now), "ts": int(now.timestamp()), "page": PAGE,
        "measured": state.get("measured"),
        "rules": {"buzz_min_24h": BUZZ_MIN_24H, "buzz_min_sources": BUZZ_MIN_SOURCES, "buzz_min_ratio": BUZZ_MIN_RATIO,
                  "full_pct": FULL_PCT, "horizons": list(HORIZONS)},
        "sources": status, "sources_ok": srcs_ok, "sources_n": len(status),
        "totals": {"mentions24": sum(r["n24"] for r in buzz), "coins24": len(buzz),
                   "hot": sum(1 for r in buzz if r["hot"]), "picks": len(picks),
                   "evaluated": sum(1 for p in picks if p.get("eval"))},
        "buzz": buzz[:20], "trending": trending[:10], "events": event_news(state, now), "supply": sup,
        "picks": recent, "stats": pick_stats(picks), "ai": ai or None,
    }


def _fmt(x, d=1, pct=False):
    if x is None:
        return "–"
    s = f"{x:+.{d}f}" if pct else f"{x:.{d}f}"
    return s.replace(".", ",") + (" %" if pct else "")


def report(out):
    L = ["# 🔭 Lovec talentů – o čem se mluví, unlocky a supply", "",
         f"Aktualizováno {out['updated']} · zdroje {out['sources_ok']}/{out['sources_n']} · "
         f"Agentown: Draft City ({PAGE}). Kód `research/scout.py`, AI část agent `talent-scout`.", "",
         "Je to popis a seznam kandidátů ke sledování, ne vstupní signál. Pravidlo kandidáta „o čem se mluví“ "
         f"(předem): ≥ {BUZZ_MIN_24H} zmínek za 24 h z ≥ {BUZZ_MIN_SOURCES} zdrojů a ≥ {BUZZ_MIN_RATIO:g}× víc než "
         "průměr 7 dní. Každý kandidát se měří po 7 a 30 dnech proti BTC; měřítkem je náhodná mince z top 100.", "",
         "## Úspěšnost kandidátů (proti BTC)", "",
         "| druh | kandidátů | 7 d: změřeno | 7 d: lepší než BTC | 7 d: Ø proti BTC | 30 d: změřeno | 30 d: úspěšnost | 30 d: Ø |",
         "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for k, cs in KIND_CS.items():
        s = out["stats"].get(k, {})
        L.append(f"| {cs} | {s.get('n', 0)} | {s.get('n7', 0)} | {_fmt(s.get('hit7'))} % | {_fmt(s.get('rel7'), 2, True)} | "
                 f"{s.get('n30', 0)} | {_fmt(s.get('hit30'))} % | {_fmt(s.get('rel30'), 2, True)} |")
    L += ["", "Pod 30 změřenými kandidáty je to malý vzorek – nic z toho neplatí jako ověřené.", "",
          "## O čem se mluví (24 h)", "", "| mince | zmínek 24 h | obvykle/den | × | zdrojů | témata | 24 h |",
          "|---|---:|---:|---:|---:|---|---:|"]
    for r in out["buzz"][:15]:
        L.append(f"| {'📣 ' if r['hot'] else ''}{r['sym']} ({r['name']}) | {r['n24']} | {_fmt(r['base'], 1)} | "
                 f"{_fmt(r['ratio'], 1)} | {r['sources']} | {', '.join(r['tags']) or '–'} | {_fmt(r.get('chg24'), 1, True)} |")
    ai = out.get("ai") or {}
    if ai.get("items"):
        L += ["", f"## Průzkum AI lovce ({str(ai.get('updated', ''))[:10]})", ""]
        for it in ai["items"][:20]:
            src = (it.get("sources") or [{}])[0]
            L.append(f"- **{it.get('kind')}** {it.get('coin') or it.get('name') or ''} {it.get('date') or ''}: "
                     f"{it.get('title', '')} – [{src.get('title') or 'zdroj'}]({src.get('url', '')})")
    if ai.get("premarket"):
        L += ["", "## 🎟️ Pre-market a pre-IPO × skutečnost", "",
              "Prémie jen při ověřené stejné jednotce kontraktu, jinak „nesrovnatelné“.", "",
              "| aktivum | burza | kotace | reference | prémie | stav | po listingu |", "|---|---|---|---|---:|---|---|"]
        for p in ai["premarket"][:15]:
            ref, oc = p.get("reference") or {}, p.get("outcome") or {}
            prem = _fmt(p.get("premium_pct"), 0, True) if p.get("premium_pct") is not None else "nesrovnatelné"
            L.append(f"| {p.get('asset', '')} ({p.get('type', '')}) | {p.get('venue', '')} | {p.get('quote', '–')} {p.get('unit', '')} | "
                     f"{ref.get('value', '–')} {ref.get('unit', '')} ({ref.get('kind', '')}) | {prem} | {p.get('status', '')} | "
                     f"{oc.get('note') or '–'} |")
    if out["events"]:
        L += ["", "## Titulky o airdropech a unlockech (7 dní, měřeno)", ""]
        for e in out["events"][:12]:
            L.append(f"- {e['kind']} · {e.get('sym') or 'nový projekt'} · [{e['title']}]({e['link']}) ({e['src']})")
    sup = out["supply"]
    L += ["", f"## Supply ({sup.get('n', 0)} největších mincí)", "",
          "Plně v oběhu (≥ 99 % max. supply): " + (", ".join(r["sym"] for r in sup.get("fully", [])) or "–"), "",
          "Nejvíc tokenů teprve přijde (v oběhu < 60 % max. supply): "
          + (", ".join(f"{r['sym']} {_fmt(r['pct'], 0)} %" for r in sup.get("dilute", [])[:15]) or "–"), "",
          "## Zdroje", ""]
    L += [f"- {k}: {v}" for k, v in out["sources"].items()]
    L += ["", "Nejde o finanční poradenství."]
    return "\n".join(L) + "\n"


def telegram_text(added, out):
    hot = [p for p in added if p["kind"] == "buzz"]                 # kandidáty AI posílají tipy (--tips)
    if not hot:
        return None
    lines = ["🔭 <b>Lovec talentů</b> – noví kandidáti ke sledování (jen měření, ne signál)"]
    for p in hot[:6]:
        src = p.get("src") or ""
        lnk = f' · <a href="{ev_h(src)}">článek</a>' if str(src).startswith("http") else ""
        lines.append(f"• <b>{ev_h(p['sym'])}</b> {ev_h(KIND_CS.get(p['kind'], p['kind']))}: {ev_h(p['why'])}{lnk}")
    lines.append(f"Draft City: {PAGE}")
    lines.append("Nejde o finanční poradenství.")
    return "\n".join(lines)


KIND_ICON = {"buzz": "📣", "partnership": "🤝", "listing": "🏛️", "upgrade": "🛠️", "etf": "🧾", "airdrop": "🪂",
             "unlock": "🔓", "new_project": "🌱", "fully_unlocked": "🧊", "premarket": "🎟️", "risk": "⚠️"}
IMPACT_CS = {"bull": "býčí", "bear": "medvědí", "neutral": "neutrální", "unclear": "nejasné"}
THESIS_CS = {"long-watch": "LONG-WATCH (silnější než BTC?)", "short-watch": "SHORT-WATCH (slabší než BTC?)",
             "low-vol": "LOW-VOL (menší pohyb než BTC?)"}


def _ikey(it):
    return "|".join(str(it.get(k) or "").lower()[:70] for k in ("kind", "coin", "date", "title"))


def _wkey(w):
    return "|".join(str(w.get(k) or "").lower() for k in ("coin", "kind", "thesis"))


def _pkey(p):
    return "|".join(str(p.get(k) or "").lower() for k in ("asset", "venue", "status"))


def new_tips(ai, old):
    """Co AI lovec přidal proti minulé verzi scout_ai.json: (položky, kandidáti, pre-market)."""
    ai, old = ai or {}, old or {}
    oi = {_ikey(x) for x in old.get("items") or []}
    ow = {_wkey(x) for x in old.get("watch") or []}
    op = {_pkey(x) for x in old.get("premarket") or []}
    items = [x for x in ai.get("items") or [] if _ikey(x) not in oi and x.get("kind") != "premarket"]
    watch = [x for x in ai.get("watch") or [] if _wkey(x) not in ow]
    pre = [x for x in ai.get("premarket") or [] if _pkey(x) not in op]
    return items, watch, pre


def _links(sources, n=2):
    out = []
    for s in (sources or [])[:n]:
        u = str(s.get("url") or s.get("link") or "")
        if u.startswith("http"):
            out.append(f'<a href="{ev_h(u)}">{ev_h((s.get("title") or "článek")[:60])}</a>')
    return " · ".join(out)


def tip_messages(items, watch, pre, limit=3800):
    """Telegram zprávy „Draft City – tipy“ (HTML), každá ≤ limit znaků. Každý tip se zdroji."""
    blocks = []
    order = {"unlock": 0, "airdrop": 1, "premarket": 2, "listing": 3, "partnership": 4, "upgrade": 5, "etf": 6,
             "buzz": 7, "new_project": 8, "fully_unlocked": 9, "risk": 10}
    for it in sorted(items, key=lambda x: (order.get(x.get("kind"), 99), x.get("date") or "9999")):
        head = f"{KIND_ICON.get(it.get('kind'), '•')} <b>{ev_h(it.get('coin') or it.get('name') or '')}</b>"
        meta = [x for x in (it.get("date"), IMPACT_CS.get(it.get("impact")),
                            f"{it['size_pct']:.2f} % oběhu".replace(".", ",") if it.get("size_pct") is not None else None,
                            "jeden zdroj" if it.get("confidence") and it.get("confidence") != "ověřeno" else None) if x]
        b = f"{head} {ev_h(it.get('title') or '')}" + (f" <i>({ev_h(', '.join(meta))})</i>" if meta else "")
        if it.get("priced_in"):
            b += f"\nNaceněno: {ev_h(it['priced_in'][:160])}"
        lk = _links(it.get("sources"))
        blocks.append(b + (f"\n{lk}" if lk else ""))
    for p in pre:
        prem = f"{p['premium_pct']:+.0f} %".replace(".", ",") if p.get("premium_pct") is not None else "nesrovnatelné"
        ref = p.get("reference") or {}
        b = (f"🎟️ <b>{ev_h(p.get('asset') or '')}</b> pre-market {ev_h(p.get('venue') or '')}: {ev_h(p.get('quote'))} "
             f"{ev_h(p.get('unit') or '')} × reference {ev_h(ref.get('value'))} ({ev_h(ref.get('kind') or '')}) → "
             f"prémie {ev_h(prem)} · {ev_h(p.get('status') or '')}")
        lk = _links(p.get("sources") or [{"url": p.get("url"), "title": p.get("venue")}])
        blocks.append(b + (f"\n{lk}" if lk else ""))
    for w in watch:
        b = (f"🎯 <b>{ev_h(w.get('coin') or '')}</b> {ev_h(THESIS_CS.get(w.get('thesis'), w.get('thesis') or ''))}: "
             f"{ev_h(w.get('why') or '')}" + (f"\nPotvrdí: {ev_h(w['confirm'])}" if w.get("confirm") else "")
             + (f" · vyvrátí: {ev_h(w['invalidate'])}" if w.get("invalidate") else "")
             + (f" · do {ev_h(w['until'])}" if w.get("until") else ""))
        blocks.append(b)
    if not blocks:
        return []
    head = "🔭 <b>Draft City – tipy lovce talentů</b> (kandidáti ke sledování, ne signály)"
    foot = f'<a href="{PAGE}">Draft City v Agentownu</a> · Nejde o finanční poradenství.'
    msgs, cur = [], head
    for b in blocks:
        if len(cur) + len(b) + len(foot) + 4 > limit:
            msgs.append(cur + "\n\n" + foot)
            cur = "🔭 <b>Draft City – tipy (pokračování)</b>"
        cur += "\n\n" + b
    msgs.append(cur + "\n\n" + foot)
    return msgs


def ev_h(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def run(state, now, get=None, merge_only=False, rng=None):
    ai = load_json(AI, None)
    universe, trending, status, added = [], [], {}, []
    if not merge_only:
        try:
            universe = fetch_universe(get)
            status["CoinGecko trhy"] = f"ok ({len(universe)})"
        except Exception as exc:  # noqa: BLE001
            status["CoinGecko trhy"] = f"chyba: {exc.__class__.__name__}"
        try:
            trending = fetch_trending(get)
            status["CoinGecko trending"] = f"ok ({len(trending)})"
        except Exception as exc:  # noqa: BLE001
            status["CoinGecko trending"] = f"chyba: {exc.__class__.__name__}"
        items, st = fetch_headlines(get)
        status.update(st)
        if universe:
            state["universe"] = [{"id": c["id"], "sym": c["sym"], "name": c["name"]} for c in universe]
            add_mentions(state, items, universe, now)
            state["measured"] = _iso(now)
            state["last_status"] = status
            state["last_trending"] = trending
            ids = {c["sym"]: c["id"] for c in universe}
            for p in state.get("picks", []):                         # kandidát AI zapsaný bez sítě: ID podle tickeru
                if not p.get("cid") and p["sym"] in ids:
                    p["cid"] = ids[p["sym"]]
            prices = {c["id"]: c["price"] for c in universe if c.get("price") is not None}
            missing = [p["cid"] for p in state.get("picks", []) if p.get("cid") and p["cid"] not in prices]
            if missing:
                try:
                    prices.update(fetch_prices(missing, get))
                except Exception as exc:  # noqa: BLE001
                    status["CoinGecko ceny"] = f"chyba: {exc.__class__.__name__}"
            buzz = buzz_table(state, universe, now)
            added = new_picks(state, buzz, trending, universe, ai, now, rng=rng)
            evaluate(state, prices, now)
    else:
        status = state.get("last_status") or {}
        trending = state.get("last_trending") or []
        known = [dict(c, price=None) for c in state.get("universe") or []]
        added = new_picks(state, [], [], known, ai, now, rng=rng, control=False)
    out = build(state, universe, trending, status, ai, now)
    if not universe:                                                  # bez sítě: buzz z uložených zmínek a známých jmen
        known = [dict(c) for c in state.get("universe") or []]
        out["buzz"] = buzz_table(state, known, now)[:20]
        out["totals"].update({"mentions24": sum(r["n24"] for r in out["buzz"]), "coins24": len(out["buzz"]),
                              "hot": sum(1 for r in out["buzz"] if r["hot"])})
    return out, added


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--merge", action="store_true", help="bez sítě: jen sloučit scout_ai.json s posledním měřením")
    ap.add_argument("--tips", metavar="OLD_JSON", help="poslat na Telegram, co AI lovec přidal proti OLD_JSON")
    a = ap.parse_args()
    if a.tips:
        items, watch, pre = new_tips(load_json(AI, {}), load_json(a.tips, {}))
        msgs = tip_messages(items, watch, pre)
        print(f"nových tipů: {len(items)} položek, {len(watch)} kandidátů, {len(pre)} pre-market → {len(msgs)} zpráv")
        if msgs:
            from scanner import notify
            for m in msgs:
                notify.telegram(m)
        return
    now = now_utc()
    state = load_json(STATE, {})
    out, added = run(state, now, merge_only=a.merge)
    STATE.write_text(json.dumps(state, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    REPORT.write_text(report(out), encoding="utf-8")
    print(f"zdroje {out['sources_ok']}/{out['sources_n']} · zmínek 24 h {out['totals']['mentions24']} · "
          f"📣 {out['totals']['hot']} · nových kandidátů {len(added)} · celkem {out['totals']['picks']}")
    if os.environ.get("SCOUT_TG") == "1" and not a.merge:
        txt = telegram_text(added, out)
        if txt:
            from scanner import notify
            notify.telegram(txt)


if __name__ == "__main__":
    main()
