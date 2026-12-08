"""Count the evaluation rows our wallet holds on the Telegraph node. Python 3 standard library only, no key.

    python verify_eval.py
"""
import json
import urllib.parse
import urllib.request

NODE = "https://devnode.telegraphprotocol.com"
WALLET = "0xb3fb14fecac09efbd0c74fc07d50d7ed1eef2b53"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "telegraph-adapters-verify-eval"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


rows, off = [], 0
while True:
    q = urllib.parse.urlencode({"submitter": WALLET, "limit": 5000, "offset": off})
    page = get(f"{NODE}/api/evalpool/submissions/mine?{q}")["rows"]
    rows += page
    if len(page) < 5000:
        break
    off += 5000

states = {}
for r in rows:
    states[r["status"]] = states.get(r["status"], 0) + 1
print(f"rows {len(rows)}, intents {len({r['intent_id'] for r in rows})}")
print("states: " + ", ".join(f"{k} {v}" for k, v in sorted(states.items())))
