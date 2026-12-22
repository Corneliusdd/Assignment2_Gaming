fields = [
    input("Name: ").strip(),
    input("Category: ").strip(),
    input("Status: ").strip(),
    input("Value: ").strip(),
    input("Code: ").strip(),
]
row = "; ".join(fields)

with open("records.txt", "a", encoding="utf-8") as f:
    f.write(f"\n{row}\n")

with open("records.txt", encoding="utf-8") as f:
    print(f.read().rstrip())