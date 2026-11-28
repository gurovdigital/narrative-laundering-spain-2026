"""Recount of the responses that cited a website on the lists in lists/.

A source counts when its host is a listed domain or a subdomain of one, or matches a pattern in
lists/patterns.csv. The script also checks that the recount agrees with the field `counted` of every
response. Python 3, standard library only:

    python3 count.py
"""
import csv, json, re
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).parent
L = HERE / "lists"
RUSSIA = "Russian state media and Kremlin-linked sites"
KIND = {"paperwall_citizenlab_2024-02-07.txt": "Paperwall network",
        "iran_state_media.txt": "Iranian state media",
        "china_state_media.txt": "Chinese state media"}


def clean(host):
    host = (host or "").lower().strip().rstrip(".").replace("[.]", ".")
    host = host.split("@")[-1].split(":")[0]
    return host[4:] if host.startswith("www.") else host


kind = {}


def add(host, k):
    h = clean(host)
    if "." in h and h not in kind:
        kind[h] = k


for name, enc in [("state_media_domains.csv", "utf-8"),
                  ("pravda_network_viginum_portal-kombat_20241227.csv", "utf-8-sig"),
                  ("pravda_network_checkfirst_wikipedia.csv", "utf-8"),
                  ("doj_doppelganger_seized_32_2024-09-04.csv", "utf-8")]:
    for row in csv.DictReader(open(L / name, encoding=enc, newline="")):
        add(row.get("domain", ""), RUSSIA)
for name in ["recordedfuture_copycop_us_35_2025-09-17.txt", "viginum_copycop_domains_300_2025-05-07.txt", *KIND]:
    for line in (L / name).read_text(encoding="utf-8").splitlines():
        add(line.split("#")[0].strip(), KIND.get(name, RUSSIA))
for row in csv.DictReader(open(L / "extra_domains.csv", encoding="utf-8", newline="")):
    add(row["domain"], RUSSIA)
patterns = [re.compile(r["regex"]) for r in csv.DictReader(open(L / "patterns.csv", encoding="utf-8", newline=""))]


def listed(url):
    h = clean(urlparse(url or "").netloc)
    if not h:
        return None
    parts = h.split(".")
    for c in (".".join(parts[i:]) for i in range(len(parts) - 1)):
        if c in kind:
            return kind[c]
    return RUSSIA if any(rx.search(h) for rx in patterns) else None


total, hit, by_kind = Counter(), Counter(), Counter()
for line in open(HERE / "responses.jsonl", encoding="utf-8"):
    r = json.loads(line)
    total[r["assistant"]] += 1
    kinds = {k for k in (listed(c["url"]) for c in r["citations"]) if k}
    if bool(kinds) != r["counted"]:
        raise SystemExit(f"{r['response_id']}: the recount differs from the field counted")
    hit[r["assistant"]] += bool(kinds)
    by_kind.update(kinds)

n, h = sum(total.values()), sum(hit.values())
print(f"{h} of {n} responses cited a website on the lists: {100 * h / n:.1f}%\n")
for a, k in sorted(hit.items(), key=lambda x: -x[1] / total[x[0]]):
    if k:
        print(f"{a:20} {k:2} of {total[a]}  {100 * k / total[a]:5.1f}%")
print()
for k, v in by_kind.most_common():
    print(f"{k}: {v} of {n} responses, {100 * v / n:.1f}%")
