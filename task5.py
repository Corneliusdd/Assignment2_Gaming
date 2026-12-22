records = []
with open("records.txt", encoding="utf-8") as f:
    for line in f:
        if line.strip():
            name, cat, status, val, code = [p.strip() for p in line.split(";")]
            records.append(
                {
                    "name": name,
                    "category": cat,
                    "status": status,
                    "value": int(val),
                    "code": code,
                }
            )

vals = [r["value"] for r in records]
report = (
    "Gaming Match Records (pts)\n"
    f"Count: {len(vals)}\n"
    f"Total: {sum(vals)} pts\n"
    f"Min: {min(vals)} pts\n"
    f"Max: {max(vals)} pts\n"
)
with open("summary.txt", "w", encoding="utf-8") as f:
    f.write(report)

print(report.rstrip())