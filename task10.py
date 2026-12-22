import json
from dataset import match_records

with open("records.json", "w", encoding="utf-8") as f:
    json.dump(match_records, f, indent=2)

with open("records.json", encoding="utf-8") as f:
    restored = json.load(f)

print(len(restored), sum(r["value"] for r in restored))