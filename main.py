from pathlib import Path

LINE = (
    "Session expired for your security: the bank that texts you "
    "about a $3 coffee deleted the form you spent lunch filling, "
    "then asked if you are a robot."
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
