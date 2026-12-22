def show_file_summary(filename):
    try:
        with open(filename, encoding="utf-8") as f:
            nonempty = [l.strip() for l in f if l.strip()]
    except FileNotFoundError:
        print("Missing file:", filename)
    else:
        print(filename, len(nonempty), sum(len(l.split()) for l in nonempty))

for name in ["records.txt", "notes.txt", "missing.txt"]:
    show_file_summary(name)