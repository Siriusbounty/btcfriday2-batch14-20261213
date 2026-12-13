import os

LINE = (
    "$49,180 next Friday: holding $46,492 ends a nine-week losing streak, "
    "and short covering into thin year-end books lifts BTC toward $50,000, "
    "not through it."
)


def main():
    assert 1 <= len(LINE) <= 160
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
