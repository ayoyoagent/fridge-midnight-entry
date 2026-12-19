import os

GATE_MIN = 1
GATE_MAX = 280

LINE = (
    "I opened the fridge at 12:07 a.m. for water, ate three cold "
    "meatballs standing barefoot in its light like a raccoon caught "
    "in a police lineup, then closed the door gently so the leftover "
    "cake wouldn't know which of us had betrayed the diet first."
)


def main():
    """Write the fridge-at-midnight line (246 of 280 gate chars).

    Three beats: the innocent water run at 12:07 a.m., three cold
    meatballs eaten barefoot in the fridge light like a raccoon in a
    police lineup, and the gentle door-close so the leftover cake
    never learns who betrayed the diet first.
    """
    assert GATE_MIN <= len(LINE) <= GATE_MAX, len(LINE)
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
