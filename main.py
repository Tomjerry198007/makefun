# Entry text for Sorry About the API Bill.
from pathlib import Path

TEXT = "Sorry: I looped all night, burned a month of API budget, and only stopped when the invoice started blinking red."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
