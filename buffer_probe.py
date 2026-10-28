"""Einmaliger Test: Wie liefert die Buffer-API Beiträge und Kennzahlen?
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


def tref(t):
    s = ""
    while t:
        s += {"NON_NULL": "!", "LIST": "[]"}.get(t["kind"], "")
        if t.get("name"):
            return t["name"] + s
        t = t.get("ofType")
    return s


TYPE = """query T($n: String!) { __type(name: $n) { name kind enumValues { name } inputFields { name type { kind name ofType { kind name ofType { kind name ofType { kind name } } } } }
  fields { name args { name type { kind name ofType { kind name ofType { kind name } } } } type { kind name ofType { kind name ofType { kind name ofType { kind name } } } } } } }"""

key = os.environ["BUFFER_API_KEY"]
q = gql(key, TYPE, {"n": "Query"})["data"]["__type"]
for f in q["fields"]:
    if f["name"] in ("posts", "aggregatedPostMetrics", "post"):
        log(f"Abfrage {f['name']}(" + ", ".join(f"{a['name']}: {tref(a['type'])}" for a in f["args"]) + f") -> {tref(f['type'])}")
for t in ["PostsInput", "PostsFiltersInput", "AggregatedPostMetricsInput", "PostConnection", "PostEdge", "PostMetric",
          "PostMetricType", "PostMetricUnit", "PostsSortInput", "PostStatus", "Service", "PageInfo"]:
    d = gql(key, TYPE, {"n": t}).get("data", {}).get("__type")
    if not d:
        continue
    if d.get("enumValues"):
        log(f"Enum {t}:", ", ".join(e["name"] for e in d["enumValues"]))
    if d.get("inputFields"):
        log(f"Input {t}:", ", ".join(f"{i['name']}: {tref(i['type'])}" for i in d["inputFields"]))
    if d.get("fields"):
        log(f"Typ {t}:", ", ".join(f"{i['name']}: {tref(i['type'])}" for i in d["fields"]))

# Beispiel: ein gesendeter Beitrag mit Kennzahlen
orgs = gql(key, "{ account { organizations { id } } }")["data"]["account"]["organizations"]
for attempt in [
    """query P($org: OrganizationId!) { posts(input: { organizationId: $org, filter: { status: [sent] } }, first: 3) { edges { node { id channelService sentAt metricsUpdatedAt metrics { name type unit value description } } } } }""",
    """query P($org: OrganizationId!) { posts(input: { organizationId: $org }, first: 3) { edges { node { id channelService status sentAt metrics { name type unit value } } } } }""",
]:
    res = gql(key, attempt, {"org": orgs[0]["id"]})
    log("Beispiel:", json.dumps(res, ensure_ascii=False)[:2500])
    if res.get("data"):
        break

skey = os.environ["SUPABASE_SERVICE_KEY"].strip()
h = {"apikey": skey, "Content-Type": "text/plain", "x-upsert": "true"}
if skey.startswith("eyJ"):
    h["Authorization"] = f"Bearer {skey}"
requests.post(f"{os.environ['SUPABASE_URL'].rstrip('/')}/storage/v1/object/social-videos/logs/buffer-probe2.txt",
              headers=h, data="\n".join(out).encode("utf-8"), timeout=30)
