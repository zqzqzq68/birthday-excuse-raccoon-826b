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


def validated_excuse() -> str:
    """Return the excuse after checking the competition gate locally.

    Keeping the gate in its own function makes the one-line and
    200-character limits explicit and easy to test without touching
    the filesystem, so a future edit to the joke cannot silently
    produce an invalid entry.
    """
    excuse = EXCUSE.strip()
    if not 1 <= len(excuse) <= 200:
        raise ValueError("excuse must be between 1 and 200 characters")
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("excuse must be exactly one line")
    return excuse


def main() -> None:
    """Write the single-line entry to the harness output path."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validated_excuse() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
