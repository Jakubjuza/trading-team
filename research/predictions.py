#!/usr/bin/env python3
"""🔮 Price Prediction Agent – podklady, zápis a hlavně ZPĚTNÉ MĚŘENÍ cenových predikcí (bez AI).

AI agent `price-predictor` (skill `predikce`) dává pro každou minci pravděpodobnosti tří výsledků
(růst / do strany / pokles) za 7 a 30 dní – zvlášť za každou vrstvu (technika, tradeři a deriváty, sentiment,
makro a ekonomická politika, geopolitika a události, on-chain, historie) a celkově – a 3–4 cenové scénáře.
Tento skript:

  prepare COIN    → objektivní podklad: cena, prahy „do strany“ podle dnešní volatility, historická četnost
                    růst/strana/pokles při stejném prahu (vrstva Historie = základ, který musí AI porazit)
                    a dosavadní úspěšnost jednotlivých vrstev.
  log FILE        → zkontroluje predikci (JSON) a připíše ji do research/predictions.jsonl.
  score           → vyhodnotí predikce, kterým uplynul horizont: Brierovo skóre každé vrstvy proti
                    historickému základu, trefa nejpravděpodobnějšího výsledku, trefa scénářů.
                    Zapíše research/predictions_stats.json, reports/predictions.md a research/predict_city.json
                    (pro Agentown: kolekce `predictions`, dokument `state`).

Definice výsledku (stejná pro AI i základ): výnos za h dní r = ln(close_h / close_0), práh t = K · σ · √h,
kde σ = směrodatná odchylka denních log výnosů za posledních 30 dní v okamžiku predikce.
  růst: r > t · pokles: r < −t · do strany: jinak.   K = 0,43 → při normálním rozdělení každý výsledek ~1/3.

Je to měření, ne signál: na desk, skener, registr, riziko, demo ani peníze nesahá.
Testy dřív ukázaly, že směr z režimu (reports/scenarios.md) ani index nálady (reports/mood.md) BTC nepředpovídal –
proto se každá vrstva měří zvlášť a vrstva bez přidané hodnoty se to dozví z čísel.

    python3 research/predictions.py prepare BTC
    python3 research/predictions.py log /tmp/pred_BTC.json
    python3 research/predictions.py score
    python3 research/predictions.py snapshot BTC ETH …   (GitHub Actions: svíčky + podklady do research/predict_input/)

Sandbox naplánované úlohy nemusí mít přístup k Yahoo/Krakenu. Proto workflow predictions.yml každé ráno uloží
denní close do research/predict_input/candles/COIN.csv a podklady prep_COIN.json; `prepare` i `score` je použijí,
když živé stažení selže.
"""
import argparse
import json
import math
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

LOG = ROOT / "research" / "predictions.jsonl"
STATS = ROOT / "research" / "predictions_stats.json"
CITY = ROOT / "research" / "predict_city.json"
REPORT = ROOT / "reports" / "predictions.md"
INPUT = ROOT / "research" / "predict_input"
DESK_COINS = ("BTC", "ETH", "SOL", "XRP", "DOGE", "AVAX", "LINK", "ADA")

HORIZONS = {"7d": 7, "30d": 30}
K = 0.43
VOL_DAYS = 30
OUTCOMES = ("up", "side", "down")
LAYERS = {
    "technika": "Technika a indikátory",
    "traderi": "Tradeři a deriváty",
    "sentiment": "Sentiment a vyprávění",
    "makro": "Makro a ekonomická politika",
    "geopolitika": "Geopolitika a události",
    "onchain": "On-chain a toky",
    "historie": "Historie (základ)",
}
MIN_N = 30            # od kolika vyhodnocených predikcí se vrstva hodnotí jako přidává / nepřidává
UNIFORM = {o: 1 / 3 for o in OUTCOMES}


# ---------------------------------------------------------------- výpočty
def sigma(close, end=None, days=VOL_DAYS):
    """σ denních log výnosů za `days` dní končících svíčkou `end` (včetně)."""
    c = close if end is None else close.loc[:end]
    r = np.log(c).diff().dropna().iloc[-days:]
    return float(r.std()) if len(r) >= days // 2 else float("nan")


def threshold(sig, days):
    return K * sig * math.sqrt(days)


def outcome(ret_log, thr):
    if ret_log > thr:
        return "up"
    if ret_log < -thr:
        return "down"
    return "side"


def base_rates(close, days):
    """Historická četnost růst/strana/pokles při prahu z tehdejší volatility (bez pohledu do budoucnosti)."""
    lr = np.log(close).diff()
    sig = lr.rolling(VOL_DAYS).std()
    fwd = np.log(close.shift(-days) / close)
    ok = sig.notna() & fwd.notna()
    thr = K * sig[ok] * math.sqrt(days)
    f = fwd[ok]
    n = int(ok.sum())
    if n == 0:
        return {"n": 0, **UNIFORM}
    return {"n": n, "up": round(float((f > thr).mean()), 3), "down": round(float((f < -thr).mean()), 3),
            "side": round(float(((f >= -thr) & (f <= thr)).mean()), 3)}


def brier(p, o):
    return sum((float(p.get(k, 0)) - (1.0 if k == o else 0.0)) ** 2 for k in OUTCOMES)


def normalize(p):
    s = sum(float(p.get(k, 0)) for k in OUTCOMES)
    return {k: float(p.get(k, 0)) / s for k in OUTCOMES} if s > 0 else dict(UNIFORM)


# ---------------------------------------------------------------- data
def snapshot_close(coin, input_dir=None):
    """Denní close uložené workflow predictions.yml (záloha, když sandbox nemá přístup k datům)."""
    f = Path(input_dir or INPUT) / "candles" / f"{coin}.csv"
    if not f.exists():
        return None
    df = pd.read_csv(f, index_col=0)
    df.index = pd.to_datetime(df.index, utc=True)
    return df["Close"].astype(float)


def live_frames(coins):
    try:
        from research import scenarios
        return scenarios.load_frames(coins)
    except Exception as exc:  # chybějící knihovna, síť …
        print(f"živá data nedostupná ({exc.__class__.__name__})", file=sys.stderr)
        return {}


def load_close(coin, frames=None, input_dir=None):
    if frames is not None:
        return frames[coin]["Close"]
    fr = live_frames([coin])
    if coin in fr:
        return fr[coin]["Close"]
    close = snapshot_close(coin, input_dir)
    if close is None:
        raise SystemExit(f"CHYBA: {coin} – svíčky nejsou dostupné živě ani v {INPUT.relative_to(ROOT)}/candles/")
    print(f"[{coin}] použita záloha svíček z predict_input (poslední close {close.index[-1].date()})", file=sys.stderr)
    return close


def snapshot(coins, input_dir=None, frames=None, now=None):
    """Uloží denní close a podklad prepare pro každou minci (běží v GitHub Actions s přístupem k síti)."""
    d = Path(input_dir or INPUT)
    (d / "candles").mkdir(parents=True, exist_ok=True)
    frames = frames if frames is not None else live_frames(list(coins))
    done = []
    for c in coins:
        if c not in frames:
            print(f"[{c}] svíčky se nepodařilo stáhnout", file=sys.stderr)
            continue
        close = frames[c]["Close"].astype(float)
        close.round(8).to_frame("Close").to_csv(d / "candles" / f"{c}.csv", index_label="Date")
        prep = prepare(c, frames=frames, now=now)
        (d / f"prep_{c}.json").write_text(json.dumps(prep, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        done.append(c)
    return done


# ---------------------------------------------------------------- prepare
def prepare(coin, frames=None, stats=None, now=None):
    close = load_close(coin, frames)
    sig = sigma(close)
    price = float(close.iloc[-1])
    hz = {}
    for name, days in HORIZONS.items():
        t = threshold(sig, days)
        hz[name] = {"days": days, "thr_pct": round((math.exp(t) - 1) * 100, 2),
                    "up_above": round(price * math.exp(t), 6), "down_below": round(price * math.exp(-t), 6),
                    "base_rates": base_rates(close, days)}
    stats = stats if stats is not None else (json.loads(STATS.read_text()) if STATS.exists() else {})
    return {"coin": coin, "as_of": (now or datetime.now(timezone.utc)).isoformat(timespec="seconds"),
            "price": price, "last_close_date": close.index[-1].date().isoformat(),
            "sigma_daily_pct": round(sig * 100, 2), "horizons": hz,
            "layer_track_record": stats.get("layers", {}),
            "definition": f"růst = close za h dní > up_above, pokles < down_below, jinak do strany "
                          f"(práh {K}·σ{VOL_DAYS}d·√h; při normálním rozdělení ~1/3 každý)"}


# ---------------------------------------------------------------- log
def validate(pred):
    err = []
    for f in ("coin", "price", "horizons"):
        if f not in pred:
            err.append(f"chybí pole {f}")
    for name, h in (pred.get("horizons") or {}).items():
        if name not in HORIZONS:
            err.append(f"neznámý horizont {name}")
            continue
        for key in ("thr_pct", "final", "layers"):
            if key not in h:
                err.append(f"{name}: chybí {key}")
        groups = {"final": h.get("final", {})}
        groups.update({f"vrstva {k}": v for k, v in (h.get("layers") or {}).items()})
        for k in (h.get("layers") or {}):
            if k not in LAYERS:
                err.append(f"{name}: neznámá vrstva {k} (povolené: {', '.join(LAYERS)})")
        for label, p in groups.items():
            if p is None:          # vrstva bez dat se zapisuje jako null a nehodnotí se
                continue
            vals = [p.get(o) for o in OUTCOMES]
            if any(not isinstance(v, (int, float)) or v < 0 or v > 1 for v in vals):
                err.append(f"{name} {label}: pravděpodobnosti up/side/down musí být 0–1")
            elif abs(sum(vals) - 1) > 0.02:
                err.append(f"{name} {label}: součet {sum(vals):.2f} ≠ 1")
    sc = pred.get("scenarios") or []
    if sc and abs(sum(float(s.get("p", 0)) for s in sc) - 1) > 0.02:
        err.append("součet pravděpodobností scénářů ≠ 1")
    return err


def log_prediction(pred, path=LOG, now=None):
    err = validate(pred)
    if err:
        raise ValueError("; ".join(err))
    now = now or datetime.now(timezone.utc)
    pred.setdefault("created", now.isoformat(timespec="seconds"))
    pred.setdefault("id", f"{pred['coin']}_{pred['created']}")
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(pred, ensure_ascii=False) + "\n")
    return pred["id"]


def read_log(path=LOG):
    if not Path(path).exists():
        return []
    return [json.loads(x) for x in Path(path).read_text(encoding="utf-8").splitlines() if x.strip()]


# ---------------------------------------------------------------- score
def resolve(pred, name, close):
    """Výsledek predikce pro horizont, nebo None, když ještě neuplynul / chybí data."""
    h = pred["horizons"][name]
    start = pd.Timestamp(pred["created"]).tz_convert("UTC")
    due = start + timedelta(days=HORIZONS[name])
    after = close[close.index >= due.normalize()]
    if after.empty:
        return None
    end_price = float(after.iloc[0])
    # Základ = poslední denní close známý v okamžiku predikce (svíčka uzavřená o půlnoci dne vzniku).
    # pred["price"] bývá z podkladu starého 2–3 dny (snapshot v Actions dobíhá až po úloze) – výnos od něj
    # by do horizontu započítal dny, které agent už viděl (audit 25. 12. 2026). Bez té svíčky zůstává pred["price"].
    prev = close[close.index == start.normalize() - timedelta(days=1)]
    base = float(prev.iloc[0]) if not prev.empty else float(pred["price"])
    r = math.log(end_price / base)
    t = math.log(1 + float(h["thr_pct"]) / 100)
    sc_hit = None
    for s in pred.get("scenarios") or []:
        if s.get("horizon", name) == name and s.get("low") is not None and float(s["low"]) <= end_price <= float(s["high"]):
            sc_hit = s.get("name")
    return {"outcome": outcome(r, t), "end_price": end_price, "start_price": base, "ret_pct": round((math.exp(r) - 1) * 100, 2),
            "scenario_hit": sc_hit}


def score(preds, closes):
    """closes = {coin: Series denních close}. Vrátí (vyhodnocené řádky, statistiky)."""
    rows = []
    for p in preds:
        c = closes.get(p["coin"])
        if c is None:
            continue
        for name, h in p["horizons"].items():
            res = resolve(p, name, c)
            if res is None:
                continue
            base = (h.get("base_rates") or UNIFORM)
            row = {"id": p["id"], "coin": p["coin"], "horizon": name, **res,
                   "final": h["final"], "brier_base": brier(normalize(base), res["outcome"]),
                   "brier_uniform": brier(UNIFORM, res["outcome"]), "layers": {}}
            row["brier_final"] = brier(normalize(h["final"]), res["outcome"])
            row["hit_final"] = max(OUTCOMES, key=lambda o: h["final"].get(o, 0)) == res["outcome"]
            for k, lp in (h.get("layers") or {}).items():
                if lp:
                    row["layers"][k] = brier(normalize(lp), res["outcome"])
            rows.append(row)
    return rows, summarize(rows)


def _skill(b, b_ref):
    return round(1 - b / b_ref, 3) if b_ref else None


def verdict(n, skill):
    if n < MIN_N:
        return f"🧪 málo dat ({n}/{MIN_N})"
    return "✅ přidává" if skill is not None and skill > 0.02 else "❌ zatím nepřidává"


def summarize(rows):
    out = {"n": len(rows), "horizons": {}, "layers": {}}
    if not rows:
        return out
    df = pd.DataFrame(rows)
    for name, g in df.groupby("horizon"):
        bf, bb = g["brier_final"].mean(), g["brier_base"].mean()
        sc = g["scenario_hit"].notna().mean() if "scenario_hit" in g else None
        out["horizons"][name] = {"n": int(len(g)), "brier_final": round(bf, 4), "brier_base": round(bb, 4),
                                 "brier_uniform": round(g["brier_uniform"].mean(), 4),
                                 "skill_vs_base": _skill(bf, bb), "hit_rate": round(float(g["hit_final"].mean()), 3),
                                 "scenario_coverage": None if sc is None else round(float(sc), 3),
                                 "verdict": verdict(len(g), _skill(bf, bb))}
    for k in LAYERS:
        b, base = [], []
        for r in rows:
            if k in r["layers"]:
                b.append(r["layers"][k])
                base.append(r["brier_base"])
        if b:
            s = _skill(np.mean(b), np.mean(base))
            out["layers"][k] = {"n": len(b), "brier": round(float(np.mean(b)), 4), "skill_vs_base": s,
                                "verdict": verdict(len(b), s)}
    return out


def city_state(preds, stats, now=None):
    """Poslední predikce každé mince + úspěšnost – pro Agentown (kolekce `predictions`, dokument `state`)."""
    latest = {}
    for p in preds:
        latest[p["coin"]] = p
    coins = []
    for coin, p in sorted(latest.items()):
        coins.append({"coin": coin, "created": p["created"], "price": p["price"],
                      "horizons": {n: {"final": h["final"], "thr_pct": h["thr_pct"],
                                       "layers": h.get("layers", {})} for n, h in p["horizons"].items()},
                      "scenarios": p.get("scenarios", []), "summary": p.get("summary", ""),
                      "consensus": p.get("consensus", "")})
    return {"updated": (now or datetime.now(timezone.utc)).isoformat(timespec="seconds"),
            "district": "🔮 Věštírna – Price Prediction Agent", "coins": coins, "track_record": stats,
            "note": "Pravděpodobnosti od AI, měřené dopředu proti historickému základu. Popis, ne signál. "
                    "Nejde o finanční poradenství."}


def pct(x):
    return f"{x * 100:.0f} %"


def report(stats, rows):
    L = ["# 🔮 Price Prediction Agent – úspěšnost predikcí", "",
         "Brierovo skóre (0 = dokonalé, nižší = lepší) proti **historickému základu** (jak často mince při stejné "
         "volatilitě rostla / šla do strany / padala). Skill > 0 = lepší než základ. Hodnotí se od "
         f"{MIN_N} vyhodnocených predikcí. Popis, ne signál.", ""]
    if not stats.get("n"):
        L.append("Zatím žádná predikce s uplynulým horizontem.")
        return "\n".join(L) + "\n"
    L += ["## Celkově", "", "| horizont | n | Brier AI | Brier základ | skill | trefa nejpravděp. | scénáře trefeny | verdikt |",
          "|---|---|---|---|---|---|---|---|"]
    for n, h in stats["horizons"].items():
        cov = "–" if h["scenario_coverage"] is None else pct(h["scenario_coverage"])
        L.append(f"| {n} | {h['n']} | {h['brier_final']} | {h['brier_base']} | {h['skill_vs_base']} | "
                 f"{pct(h['hit_rate'])} | {cov} | {h['verdict']} |")
    L += ["", "## Vrstvy", "", "| vrstva | n | Brier | skill vs. základ | verdikt |", "|---|---|---|---|---|"]
    for k, v in stats["layers"].items():
        L.append(f"| {LAYERS[k]} | {v['n']} | {v['brier']} | {v['skill_vs_base']} | {v['verdict']} |")
    L += ["", "## Posledních 10 vyhodnocených", "", "| mince | horizont | výsledek | změna | AI (↑/→/↓) |",
          "|---|---|---|---|---|"]
    for r in rows[-10:]:
        f = r["final"]
        L.append(f"| {r['coin']} | {r['horizon']} | {r['outcome']} | {r['ret_pct']} % | "
                 f"{pct(f['up'])}/{pct(f['side'])}/{pct(f['down'])} |")
    return "\n".join(L) + "\n"


def run_score(frames=None):
    preds = read_log()
    coins = sorted({p["coin"] for p in preds})
    if frames is None and coins:
        frames = live_frames(coins)
    closes = {c: f["Close"] for c, f in (frames or {}).items()}
    for c in coins:
        if c not in closes and (sc := snapshot_close(c)) is not None:
            closes[c] = sc
    rows, stats = score(preds, closes)
    STATS.write_text(json.dumps(stats, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(report(stats, rows), encoding="utf-8")
    CITY.write_text(json.dumps(city_state(preds, stats), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return stats


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepare")
    p.add_argument("coin")
    p = sub.add_parser("log")
    p.add_argument("file", type=Path)
    sub.add_parser("score")
    p = sub.add_parser("snapshot")
    p.add_argument("coins", nargs="*", default=list(DESK_COINS))
    a = ap.parse_args()
    if a.cmd == "prepare":
        print(json.dumps(prepare(a.coin.upper().split("/")[0]), ensure_ascii=False, indent=1))
    elif a.cmd == "log":
        try:
            print("OK:", log_prediction(json.loads(a.file.read_text(encoding="utf-8"))))
        except ValueError as e:
            sys.exit(f"CHYBA: {e}")
        CITY.write_text(json.dumps(city_state(read_log(), json.loads(STATS.read_text()) if STATS.exists() else {}),
                                   ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    elif a.cmd == "snapshot":
        done = snapshot([c.upper() for c in a.coins])
        print("OK:", " ".join(done) or "nic")
        if not done:
            sys.exit(1)
    else:
        s = run_score()
        print(json.dumps(s.get("horizons", {}), ensure_ascii=False))


if __name__ == "__main__":
    main()
