while True:
    raw = input("Value in pts (or q): ").strip()
    if raw.lower() == "q":
        val = None
        break
    try:
        val = int(raw)
        if val >= 0:
            break
        print("Must be >= 0")
    except ValueError:
        print("Enter a number")