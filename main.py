from pathlib import Path

TEXT = "Traffic was fine; my motivation missed its connecting train and arrived without luggage."

def main() -> None:
    # Write the validated entry line for grading.
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
