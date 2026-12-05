from pathlib import Path

TEXT = "Dec 31, 2026: the world ends when every group chat finally agrees on a dinner time, which experts confirm is still safely impossible."

def main() -> None:
    # Write the validated entry line for grading.
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
