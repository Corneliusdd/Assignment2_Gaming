import json

try:
    with open("username.json", encoding="utf-8") as f:
        print("Welcome back,", json.load(f))

except FileNotFoundError:
    user = input("Your name: ").strip()
    if user:
        with open("username.json", "w", encoding="utf-8") as f:
            json.dump(user, f)
