from pathlib import Path

TEXT = (
    'BTC closes Dec 6 at $42,900: the drop to $43,767 after probing $42,000 '
    'shows forced selling, and weak bounces keep sellers in control. '
    'Invalidation: a daily close above $47,800.'
)

def main() -> None:
    # Write the validated 177-character prediction line for grading.
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
