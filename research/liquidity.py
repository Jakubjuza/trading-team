"""Likvidita (čtvrť Agentownu): kde leží order book, odhad likvidací a nesebrané swingy – OKX perpetual.

Jen měření a popis, papír. Na skener, registr, riziko, demo ani peníze nesahá.
Zdroj: veřejné REST API OKX v5 (bez klíčů), kontrakty <COIN>-USDT-SWAP. Běží každou hodinu v GitHub Actions
(.github/workflows/liquidity.yml) a zapisuje research/liquidity.json; do Agentownu (kolekce `liquidity`) ho přenese
naplánovaná úloha „Agentown – otevřené pozice“.

Pravidla stanovená předem (25. 12. 2026), nic se nedolaďuje podle výsledků:
- Cenové pásmo: lo/hi = cena ∓ 10 %, rozšířené o 24h rozpětí ± 1 %; 60 stejně širokých košů (`edges`).
- Order book (`book_bid`/`book_ask`): endpoint books-full (až 5 000 úrovní), objem v tis. USD
  (cena × kontrakty × velikost kontraktu) sečtený do košů. `hist` = hodinové snímky téhož za posledních 24 h.
- Skutečné likvidace (`liq_1h`): endpoint liquidation-orders, vyplněné za poslední hodinu, v USD podle posSide.
- ODHAD likvidací (`liq_long`/`liq_short`, tis. USD) – model, ne pozorování:
  otevřený zájem (OI v USD) se rozdělí 50 / 50 na longy a shorty a podle podílu objemu na 168 hodinových svíček
  (vstupní cena = (high + low + close) / 3); páky 5×/10×/25×/50×/100× s vahami 0,1/0,3/0,3/0,2/0,1;
  likvidační cena long = vstup × (1 − 1/páka + 0,5 %), short = vstup × (1 + 1/páka − 0,5 %).
  Úroveň, přes kterou cena od vstupu už prošla, se nepočítá (tam už likvidace proběhla).
- Pooly (`pools`): nesebraná swing high / low z uzavřených 1H svíček (3 svíčky na každou stranu, posledních 7 dní),
  max. 3 na stranu nejblíž ceně, a kulatá čísla v pásmu (krok = řád ceny / 2), max. 4.
- Když se mince nepodaří stáhnout, zůstává její poslední dokument se svým starým časem `updated` a chyba je
  v `meta.errors` – stará data se nevydávají za nová a nic se nedopočítává.
"""
from __future__ import annotations

import json
import math
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "liquidity.json"
API = "https://www.okx.com"
COINS = ["BTC", "ETH", "SOL", "XRP", "ADA", "LINK", "AVAX", "DOGE"]
NB = 60
RANGE = 0.10
HIST_H = 24
LEVS = [(5, 0.1), (10, 0.3), (25, 0.3), (50, 0.2), (100, 0.1)]
MMR = 0.005
PIVOT = 3
SOURCE = "OKX perpetual (USDT-SWAP), veřejné API v5"
MODEL = ("odhad likvidací: OI 50/50 long/short, rozložení podle objemu 168 × 1H, páky 5–100× (váhy 0,1/0,3/0,3/0,2/0,1), "
         "MMR 0,5 %; úrovně, přes které cena prošla, vynechány – model, ne pozorování")


# ---------------------------------------------------------------- HTTP
def get(path, params, session=None, tries=3):
    """GET na OKX v5; vrátí pole `data` nebo vyhodí chybu se zprávou API."""
    import requests
    s = session or requests
    last = None
    for i in range(tries):
        try:
            r = s.get(API + path, params=params, timeout=15)
            j = r.json()
            if str(j.get("code")) == "0":
                return j.get("data") or []
            last = RuntimeError(f"{path}: {j.get('code')} {j.get('msg')}")
        except Exception as exc:  # noqa: BLE001
            last = exc
        time.sleep(1.5 * (i + 1))
    raise last


# ---------------------------------------------------------------- výpočty (bez sítě, testované)
def make_edges(price, low24, high24, nb=NB, rng=RANGE):
    lo = min(price * (1 - rng), low24 * 0.99)
    hi = max(price * (1 + rng), high24 * 1.01)
    step = (hi - lo) / nb
    return [lo + i * step for i in range(nb + 1)]


def bin_index(edges, px):
    lo, hi = edges[0], edges[-1]
    if px < lo or px >= hi:
        return None
    return min(len(edges) - 2, int((px - lo) / (hi - lo) * (len(edges) - 1)))


def bin_book(levels, edges, ct_val):
    """levels = [[px, sz(kontrakty), …], …] → tis. USD po koších."""
    out = [0.0] * (len(edges) - 1)
    for lv in levels:
        px, sz = float(lv[0]), float(lv[1])
        i = bin_index(edges, px)
        if i is not None:
            out[i] += px * sz * ct_val / 1000
    return [round(x, 2) for x in out]


def liq_estimate(candles, oi_usd, edges, price):
    """Odhad likvidačních hladin (tis. USD po koších) – model popsaný v hlavičce. candles = [[t, o, h, l, c, vol_usd]] vzestupně."""
    n = len(edges) - 1
    longs, shorts = [0.0] * n, [0.0] * n
    vols = [max(0.0, float(c[5])) for c in candles]
    tot = sum(vols)
    if not candles or tot <= 0 or not oi_usd:
        return longs, shorts
    # nejnižší low / nejvyšší high OD svíčky dál (včetně), aby šlo poznat, zda cena úrovní už prošla
    lows_after, highs_after = [0.0] * len(candles), [0.0] * len(candles)
    mn, mx = math.inf, -math.inf
    for i in range(len(candles) - 1, -1, -1):
        mn, mx = min(mn, float(candles[i][3])), max(mx, float(candles[i][2]))
        lows_after[i], highs_after[i] = mn, mx
    for i, c in enumerate(candles):
        w = vols[i] / tot
        entry = (float(c[2]) + float(c[3]) + float(c[4])) / 3
        nxt_low = lows_after[i + 1] if i + 1 < len(candles) else math.inf
        nxt_high = highs_after[i + 1] if i + 1 < len(candles) else -math.inf
        for lev, wl in LEVS:
            usd = oi_usd * 0.5 * w * wl / 1000
            pl = entry * (1 - 1 / lev + MMR)
            ps = entry * (1 + 1 / lev - MMR)
            if pl < price and nxt_low > pl:
                j = bin_index(edges, pl)
                if j is not None:
                    longs[j] += usd
            if ps > price and nxt_high < ps:
                j = bin_index(edges, ps)
                if j is not None:
                    shorts[j] += usd
    return [round(x, 2) for x in longs], [round(x, 2) for x in shorts]


def pools(candles, price, lo, hi, k=PIVOT):
    """Nesebraná swing high/low (uzavřené svíčky) a kulatá čísla v pásmu."""
    out_hi, out_lo = [], []
    for i in range(k, len(candles) - k):
        h, l = float(candles[i][2]), float(candles[i][3])
        win = candles[i - k:i + k + 1]
        later = candles[i + 1:]
        if h == max(float(c[2]) for c in win) and all(float(c[2]) <= h for c in later) and h > price and h < hi:
            out_hi.append(h)
        if l == min(float(c[3]) for c in win) and all(float(c[3]) >= l for c in later) and l < price and l > lo:
            out_lo.append(l)
    res = [{"px": px, "kind": "high"} for px in sorted(set(out_hi))[:3]]
    res += [{"px": px, "kind": "low"} for px in sorted(set(out_lo), reverse=True)[:3]]
    step = 10 ** math.floor(math.log10(price)) / 2
    rounds = []
    m = math.ceil(lo / step)
    while m * step < hi and len(rounds) < 20:
        rounds.append(round(m * step, 10))
        m += 1
    rounds.sort(key=lambda x: abs(x - price))
    res += [{"px": px, "kind": "round"} for px in rounds[:4]]
    return res


def liq_last_hour(details, ct_val, now_ms):
    """Skutečné likvidace za poslední hodinu (USD) podle strany pozice."""
    out = {"long_usd": 0.0, "short_usd": 0.0}
    for d in details:
        try:
            ts = int(d.get("ts"))
            if ts < now_ms - 3_600_000:
                continue
            usd = float(d.get("bkPx")) * float(d.get("sz")) * ct_val
        except (TypeError, ValueError):
            continue
        side = d.get("posSide")
        if side not in ("long", "short"):           # režim bez posSide: prodej = likvidovaný long
            side = "long" if d.get("side") == "sell" else "short"
        out[f"{side}_usd"] += usd
    return {k: round(v, 2) for k, v in out.items()}


def snapshot(coin, raw, prev, now):
    """Dokument jedné mince z odpovědí API (raw) a předchozího dokumentu (kvůli `hist`)."""
    ct_val = float(raw["instrument"]["ctVal"])
    rows = sorted(raw["candles"], key=lambda r: int(r[0]))              # OKX vrací od nejnovější
    closed = [r for r in rows if str(r[8] if len(r) > 8 else "1") == "1"]
    price = float(raw["ticker"]["last"])
    day = [r for r in rows if int(r[0]) >= int(now.timestamp() * 1000) - 24 * 3_600_000]
    low24 = min((float(r[3]) for r in day), default=price)
    high24 = max((float(r[2]) for r in day), default=price)
    edges = make_edges(price, low24, high24)
    book = raw["book"]
    bid, ask = bin_book(book.get("bids", []), edges, ct_val), bin_book(book.get("asks", []), edges, ct_val)
    oi = raw["oi"]
    oi_usd = float(oi.get("oiUsd") or 0) or float(oi.get("oiCcy") or 0) * price
    cand = [[int(r[0]), float(r[1]), float(r[2]), float(r[3]), float(r[4]), float(r[7] if len(r) > 7 else 0)] for r in closed]
    ll, ls = liq_estimate(cand, oi_usd, edges, price)
    t_iso = now.isoformat(timespec="seconds")
    cut = now - timedelta(hours=HIST_H + 1)
    hist = [h for h in (prev or {}).get("hist", []) if h.get("t") and datetime.fromisoformat(h["t"]) >= cut]
    hist = [h for h in hist if h["t"][:13] != t_iso[:13]] + [{"t": t_iso, "lo": edges[0], "hi": edges[-1], "bid": bid, "ask": ask}]
    fr = raw["funding"].get("fundingRate")
    return {
        "id": coin, "coin": coin, "inst": f"{coin}-USDT-SWAP", "updated": t_iso, "price": price,
        "lo": edges[0], "hi": edges[-1], "edges": [round(e, 8) for e in edges],
        "book_bid": bid, "book_ask": ask, "liq_long": ll, "liq_short": ls,
        "liq_1h": liq_last_hour(raw["liq"], ct_val, int(now.timestamp() * 1000)),
        "funding_pct": round(float(fr) * 100, 4) if fr not in (None, "") else None,
        "oi_usd": round(oi_usd, 0),
        "candles": [[c[0], c[1], c[2], c[3], c[4]] for c in cand[-HIST_H:]],
        "pools": pools(cand, price, edges[0], edges[-1]),
        "hist": hist[-HIST_H:],
    }


# ---------------------------------------------------------------- stahování
def fetch_raw(coin, session=None):
    inst = f"{coin}-USDT-SWAP"
    g = lambda p, q: get(p, q, session)  # noqa: E731
    liq = g("/api/v5/public/liquidation-orders", {"instType": "SWAP", "uly": f"{coin}-USDT", "state": "filled", "limit": "100"})
    return {
        "instrument": g("/api/v5/public/instruments", {"instType": "SWAP", "instId": inst})[0],
        "ticker": g("/api/v5/market/ticker", {"instId": inst})[0],
        "book": g("/api/v5/market/books-full", {"instId": inst, "sz": "5000"})[0],
        "candles": g("/api/v5/market/candles", {"instId": inst, "bar": "1H", "limit": "300"})[:168],
        "funding": g("/api/v5/public/funding-rate", {"instId": inst})[0],
        "oi": g("/api/v5/public/open-interest", {"instType": "SWAP", "instId": inst})[0],
        "liq": (liq[0].get("details") if liq else []) or [],
    }


def main(out=OUT, fetch=fetch_raw, now=None):
    now = now or datetime.now(timezone.utc).replace(microsecond=0)
    prev = json.loads(out.read_text()) if out.exists() else {}
    coins, errors = {}, {}
    for c in COINS:
        old = (prev.get("coins") or {}).get(c)
        try:
            coins[c] = snapshot(c, fetch(c), old, now)
        except Exception as exc:  # noqa: BLE001
            errors[c] = f"{exc.__class__.__name__}: {str(exc)[:160]}"
            print(f"[{c}] {errors[c]}", file=sys.stderr)
            if old:
                coins[c] = old                                   # starý dokument se starým časem `updated`
    meta = {"id": "meta", "updated": now.isoformat(timespec="seconds"), "source": SOURCE, "model": MODEL,
            "coins_ok": [c for c in COINS if c not in errors], "errors": errors,
            "checks": (prev.get("meta") or {}).get("checks", []),
            "note": "Jen měření a popis, papír. Nejde o finanční poradenství."}
    out.write_text(json.dumps({"updated": meta["updated"], "source": SOURCE, "coins": coins, "meta": meta},
                              ensure_ascii=False, separators=(",", ":")))
    print(f"Likvidita: {len(coins) - len(errors)}/{len(COINS)} mincí, chyby: {errors or 'žádné'}")
    return 0 if len(errors) < len(COINS) else 1


if __name__ == "__main__":
    sys.exit(main())
