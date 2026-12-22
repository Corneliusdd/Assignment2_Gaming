with open("records.txt", encoding="utf-8") as f:
    for i, line in enumerate(f, 1):
        if line.strip():
            print(f"{i}. {line.rstrip()}")
