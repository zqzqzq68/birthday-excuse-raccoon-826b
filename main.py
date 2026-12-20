"""Write one original excuse for forgetting a birthday.

The entry is deliberately specific: a small cake, a moment of panic,
an impulsive taste-test, and then an absurdly over-serious cover-up.
That escalation is meant to sound like a real person confessing to a
minor disaster rather than reciting a generic calendar excuse.
"""

from pathlib import Path


EXCUSE = (
    "I bought you a cake, panicked that it looked too small, ate it "
    "while deciding, then spent your birthday hiding the evidence "
    "like a raccoon with a law degree."
)


def main() -> None:
    """Write the single-line entry to the harness output path."""
    if not 1 <= len(EXCUSE) <= 200:
        raise ValueError("excuse must be between 1 and 200 characters")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise ValueError("excuse must be exactly one line")

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
