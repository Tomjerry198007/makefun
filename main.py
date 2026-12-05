from pathlib import Path

TEXT = "You are a warm chair with unreliable snack timing, acceptable only because you know where the sunbeam lands."

def main() -> None:
    # Write the validated entry line for grading.
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
