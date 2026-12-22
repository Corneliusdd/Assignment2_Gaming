row = "; ".join(input(p).strip() for p in ["Name: ", "Category: ", "Status: ", "Value: ", "Code: "])
with open("records.txt", "a", encoding="utf-8") as f:
    f.write(f"\n{row}\n")