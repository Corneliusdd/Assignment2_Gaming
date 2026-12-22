q = input("Search: ").strip().lower()

if not q:
    print("Empty search term")
else:
    with open("records.txt", encoding="utf-8") as f:
        lines = f.readlines()

    found = [line.strip() for line in lines if line.strip() and q in line.lower()]
    print("\n".join(found) if found else "No matching records")