import os

RESIGNATION = "I quit: you hit snooze 9 times today, and I'm still the one blamed when 7:04 happens."

def emit_resignation():
    # Final version: write the resignation line exactly as entered.
    destination = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(RESIGNATION)

if __name__ == "__main__":
    emit_resignation()
