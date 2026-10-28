"""Einmaliger Test: Welche Statistik-Felder bietet die Buffer-API (Follower, Reichweite …)?
Schreibt das Ergebnis nach Supabase Storage (logs/buffer-probe.txt), damit es ohne GitHub-Zugang lesbar ist."""

import json
import os

import requests

API = "https://api.buffer.com"
out = []


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    out.append(s)


def gql(key, q, v=None):
    r = requests.post(API, json={"query": q, "variables": v or {}},
                      headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"}, timeout=60)
    return r.json()


TYPE_Q = """query T($n: String!) { __type(name: $n) { name fields { name type { name kind ofType { name kind } } } } }"""

for n, key in enumerate([os.environ.get("BUFFER_API_KEY"), os.environ.get("BUFFER_API_KEY_2")], start=1):
    if not key:
        continue
    log(f"===== Konto {n} =====")
    schema = gql(key, "{ __schema { queryType { fields { name } } } }")
    fields = [f["name"] for f in (schema.get("data") or {}).get("__schema", {}).get("queryType", {}).get("fields", [])]
    log("Abfragen:", ", ".join(fields) or json.dumps(schema)[:500])
    for t in ["Channel", "Post", "Organization", "ChannelMetrics", "Metrics", "Analytics", "PostMetrics", "Insights"]:
        res = gql(key, TYPE_Q, {"n": t}).get("data", {}).get("__type")
        if res:
            log(f"Typ {t}:", ", ".join(f"{f['name']}:{(f['type'].get('name') or (f['type'].get('ofType') or {}).get('name'))}" for f in res["fields"]))
    # Alle Typnamen, die nach Statistik klingen
    types = gql(key, "{ __schema { types { name } } }").get("data", {}).get("__schema", {}).get("types", [])
    hits = [t["name"] for t in types if any(w in t["name"].lower() for w in ("metric", "analytic", "insight", "stat", "follower", "audience", "engagement"))]
    log("Statistik-Typen:", ", ".join(hits) or "keine")
    for t in hits[:15]:
        res = gql(key, TYPE_Q, {"n": t}).get("data", {}).get("__type")
        if res and res.get("fields"):
            log(f"  {t}:", ", ".join(f["name"] for f in res["fields"]))

key = os.environ["SUPABASE_SERVICE_KEY"].strip()
h = {"apikey": key, "Content-Type": "text/plain", "x-upsert": "true"}
if key.startswith("eyJ"):
    h["Authorization"] = f"Bearer {key}"
requests.post(f"{os.environ['SUPABASE_URL'].rstrip('/')}/storage/v1/object/social-videos/logs/buffer-probe.txt",
              headers=h, data="\n".join(out).encode("utf-8"), timeout=30)
