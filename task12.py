import json
PATH = "records.json"
def load_records(path=PATH):
    """Load records from JSON or return an empty list."""
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_records(records, path=PATH):
    """Save records to JSON."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)

def add_record(records):
    """Append one validated record if user does not cancel with q."""
    raw = input("Value in pts (or q): ").strip()
    if raw.lower() == "q":
        return
    try:
        value = int(raw)
        if value < 0:
            print("Must be >= 0")
            return
    except ValueError:
        print("Invalid number")
        return

    records.append({
        "name": input("Name: ").strip(),
        "category": input("Category: ").strip(),
        "status": input("Status: ").strip(),
        "value": value,
        "code": input("Code: ").strip(),
    })

def show_summary(records):
    """Print count and average value or an empty message."""
    if not records:
        print("No records available")
        return
    total = sum(r["value"] for r in records)
    print(f"Count: {len(records)} | Avg: {total / len(records):.2f} pts")

def main():
    """Run load, optional append, save, and summary."""
    records = load_records()
    add_record(records)
    save_records(records)
    show_summary(records)

if __name__ == "__main__":
    main()