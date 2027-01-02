"""🌙 Noční osádka – papírový test tvrzení „8 AI agentů udělalo přes noc z 200 $ 5 285 $“ (X, popsal Finex 1. 1. 2027).

Článek popisuje čtyři role; tady je každá jako pevné pravidlo bez AI (stanoveno předem, 2. 1. 2027):
1. průzkumník – nové coiny na Solaně (věk 8–60 min; objevuje je zbytek Degentownu),
2. hlídač objemu – objem za 5 min ≥ 3× předchozí průměr a ≥ 58 % nákupů,
3. lovec podvodů – stejná kontrola bezpečnosti a stejná veta jako ostatní účty, MC ≤ 2 mil. $, žádný druhý coin se stejným názvem,
4. risk – nejvýš 20 % účtu v jednom obchodu, max 5 najednou, stop −40 % (výstupy jako ostatní účty).

Každou směnu (12 h: den 8–20 UTC, noc 20–8 UTC) začíná znovu s 200 $. Jedna vydařená noc nic nedokazuje;
rozdělení desítek směn ano. Jen měření – na Telegram neposílá signály a pravidla se mění jen po testu.
"""
from degen import paper

KEY = "osadka"
SHIFT = 12 * 3600
OFFSET = 8 * 3600
CLAIM = {"start": 200, "end": 5285, "trades": 11, "wins": 9, "source": "Finex.cz 1. 1. 2027 (příspěvek na X, bez adresy peněženky)",
         "url": "https://finex.cz/ze-200-dolaru-udelal-5-285-pres-noc-autor-ai-bota-ukazal-cisla-a-my-je-prepocitali"}
MIN_AGE, MAX_AGE = 8 * 60, 3600
ACCEL, BUY_RATIO, MIN_TX = 3.0, 0.58, 20
MIN_PREV5 = 200.0        # $ za 5 min před skokem – jinak je „zrychlení“ jen dělení skoro nulou
MIN_MCAP, MAX_MCAP = 6000, 2e6
MIN_DEPTH = 1500.0       # quote strana poolu, aby se vešla pozice ~40 $ (3 % poolu)
KEEP = 400
VALID_FROM = 1798963200    # 3. 1. 2027 8:00 UTC; 2. 1. došel limit RPC ještě se starým kódem, osádka do půlnoci nemohla kupovat


def spike(m, age):
    """Kolikrát je objem posledních 5 min větší než průměr předchozích pětiminutovek (None = nejde spočítat)."""
    v5, v1 = m.get("vol5"), m.get("vol1h")
    span = min(age, 3600) - 300
    if v5 is None or v1 is None or span < 60:
        return None
    prev = max(0.0, v1 - v5) / (span / 300)
    return v5 / prev if prev >= MIN_PREV5 else None


def wants(t, age):
    m = t.get("mkt") or {}
    b, s = m.get("buys5") or 0, m.get("sells5") or 0
    if not MIN_AGE <= age <= MAX_AGE or t.get("vetoes") or b + s < MIN_TX or b / (b + s) < BUY_RATIO:
        return False
    if not MIN_MCAP <= (m.get("mcap") or 0) <= MAX_MCAP or paper.pool(m)[0] < MIN_DEPTH:
        return False
    x = spike(m, age)
    return x is not None and x >= ACCEL


def funnel(tokens, now, age):
    """Kolik coinů teď projde kterým krokem – aby bylo vidět, jestli pravidlo není slepé."""
    c = [0, 0, 0, 0]
    for t in tokens:
        a = age(t, now)
        if t.get("mkt") and MIN_AGE <= a <= MAX_AGE:
            x = spike(t["mkt"], a)
            c = [c[0] + 1, c[1] + (x is not None), c[2] + (x is not None and x >= ACCEL), c[3] + wants(t, a)]
    return "/".join(map(str, c))


def shift_id(now):
    return int((now - OFFSET) // SHIFT)


def duplicate(acc, symbol):
    """Kopie názvu: v této směně už osádka coin se stejným názvem koupila."""
    return (symbol or "?").strip().lower() in acc.get("syms", [])


def remember(acc, symbol):
    acc["syms"] = acc.get("syms", []) + [(symbol or "?").strip().lower()]


def roll(st, mkts, now):
    """Konec směny: prodat vše, zapsat výsledek a začít znovu s 200 $. Vrací uzavřené obchody."""
    acc, sid = st["accounts"][KEY], shift_id(now)
    if acc.get("shift") == sid:
        return []
    closed = []
    if acc.get("shift") is not None:
        closed = paper.close_all(acc, mkts, "konec směny", now)
        begin = acc["shift"] * SHIFT + OFFSET
        st["shifts"] = (st.get("shifts", []) + [{
            "id": acc["shift"], "kind": "den" if acc["shift"] % 2 == 0 else "noc", "from": int(acc["t0"]), "to": int(now),
            "end": round(acc["cash"], 2), "x": round(acc["cash"] / acc["start"], 3), "n": acc["n"], "wins": acc["wins"],
            "best": max((t["ret"] for t in acc["trades"] if t["close"] >= acc["t0"]), default=None),
            # neúplná směna (nasazení uprostřed, výpadek běhu) se do statistiky nepočítá
            "full": acc["t0"] >= VALID_FROM and acc["t0"] - begin < 1800 and now - (begin + SHIFT) < 1800}])[-KEEP:]
    acc.update({"shift": sid, "t0": now, "cash": acc["start"], "open": {}, "pending": {}, "n": 0, "wins": 0,
                "realized": 0.0, "fees": 0.0, "syms": [], "trades": [], "curve": []})
    return closed


def summary(st):
    full = [s for s in st.get("shifts", []) if s["full"]]
    ends = sorted(s["end"] for s in full)
    return {"claim": CLAIM, "shifts": st.get("shifts", [])[-60:][::-1],
            "stats": {"n": len(full), "median": ends[len(ends) // 2] if ends else None, "best": ends[-1] if ends else None,
                      "worst": ends[0] if ends else None, "profit": sum(e > CLAIM["start"] for e in ends),
                      "hit": sum(e >= CLAIM["end"] for e in ends), "trades": sum(s["n"] for s in full),
                      "wins": sum(s["wins"] for s in full)},
            "rules": {"accel": ACCEL, "buy_ratio": BUY_RATIO, "max_mcap": MAX_MCAP, "age_min": [MIN_AGE // 60, MAX_AGE // 60],
                      "size": paper.SIZING[KEY]["frac"], "max_open": paper.SIZING[KEY]["max_open"], "hours": SHIFT // 3600}}
