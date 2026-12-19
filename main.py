"""The Funniest Excuse for Missing a Meeting — one sayable line for the boss."""

import os

LINE = (
    "Sorry, I rehearsed my update in the shower, absolutely nailed it, "
    "and apparently counted that as attending the meeting."
)


def main() -> None:
    # Self-check against the gate: one sentence, <=20 words, <=150 chars.
    assert LINE.endswith(".") and LINE.count(".") == 1
    assert len(LINE.split()) <= 20 and len(LINE) <= 150
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
