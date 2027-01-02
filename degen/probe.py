"""Diagnostika zdrojů (spouští se jen v testovacím běhu na větvi): bezpečnost a pitva na pár coinech z city.json."""
import json
import os
import sys
from pathlib import Path

import requests

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from degen import postmortem, safety, sources  # noqa: E402


def main():
    city = json.loads((Path(__file__).parent / "city.json").read_text())
    st = {}
    rpc = sources.Rpc(st)
    mints = [f["mint"] for f in city.get("feed", [])[:2]] + [t["mint"] for a in city.get("accounts", []) for t in a.get("trades", [])][:2]
    extra = [m for m in os.environ.get("DEGEN_PROBE_MINTS", "").split(",") if m]
    mints = extra or mints
    v3 = "https://frontend-api-v3.pump.fun"
    web = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
           "Accept": "application/json", "Origin": "https://pump.fun", "Referer": "https://pump.fun/"}
    for path in ("/coins/search-unrestricted?offset=0&limit=40&sort=created_timestamp&order=DESC&includeNsfw=false&program=pump",
                 "/coins/search-unrestricted?offset=0&limit=50&sort=created_timestamp&order=DESC&includeNsfw=true&program=pump",
                 "/coins?offset=0&limit=50&sort=created_timestamp&order=DESC&includeNsfw=true",
                 f"/coins-v3/{mints[2] if len(mints) > 2 else mints[0]}",
                 "/coins/currently-live?offset=0&limit=5&includeNsfw=false"):
        for name, hd in (("degen", sources.UA), ("web", web)):
            try:
                q = requests.get(v3 + path, headers=hd, timeout=12)
                print("PUMP-URL", name, path[:60], q.status_code, q.text[:700 if "v3/" in path else 120].replace("\n", " "))
            except Exception as e:
                print("PUMP-URL", name, path[:60], type(e).__name__)
    new = sources.pump_latest()
    print("PUMP", sources.STATUS, len(new), json.dumps(new[:1], ensure_ascii=False)[:600])
    for t in new[10:14]:
        h = safety.rugcheck_holders(t["mint"])
        print("DRŽITELÉ", t["mint"], h and {"n": len(h["largest"]), "pools": list(h["pools"]), "creator": h["creator"],
              "holders": h["holders"], "top": h["largest"][:3]})
    for t in sources.gecko_new(1)[:4]:
        h = safety.rugcheck_holders(t["mint"])
        print("DRŽITELÉ", t["mint"], h and {"n": len(h["largest"]), "pools": list(h["pools"]), "creator": h["creator"],
              "holders": h["holders"], "top": h["largest"][:3]})
    for m in mints:
        mk = sources.dex_tokens([m]).get(m)
        print("TRH", m, json.dumps(mk, ensure_ascii=False)[:600])
        tok = {"mint": m, "mkt": mk, "hist": [], "chain": {}}
        s = safety.check(rpc, tok)
        print("BEZPEČNOST", m, json.dumps({k: s[k] for k in ("checked", "vetoes", "dev_hold", "danger")}, ensure_ascii=False),
              "rugcheck", json.dumps(s["rugcheck"], ensure_ascii=False)[:300])
        p = postmortem.run(rpc, tok, n_tx=15)
        print("PITVA", m, json.dumps(p, ensure_ascii=False))
    print("RPC", rpc.b, sources.STATUS)


if __name__ == "__main__":
    main()
