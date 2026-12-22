with open("records.txt", encoding="utf-8") as f:
    lines = f.readlines()

records = []
for line in lines:
    if line.strip():
        name, cat, status, val, code = [p.strip() for p in line.split(";")]
        records.append({"name": name, "category": cat, "status": status, "value": int(val), "code": code})
print(records)