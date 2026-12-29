"""Monday Ate My Alarm — Your Funniest One-Line Excuse.

Monday did not stop at the alarm; it took the motivation
and the calendar sense too.
"""

from pathlib import Path

ENTRY = (
    "Sorry, Monday ate my alarm, my motivation, and the part of "
    "my brain that knows what day it is."
)
MAX_CHARS = 160


def check(entry: str) -> None:
    """One line, eaten schedule and all — Monday sends no apology.

    Three escalating losses carry the joke: alarm, motivation,
    then the sense of what day it is. Guard the escalation.
    """
    for loss in ("alarm", "motivation", "what day"):
        if loss not in entry:
            raise ValueError(f"missing Monday loss: {loss}")
    if "\n" in entry or entry != entry.strip():
        raise ValueError("one clean line only")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry out of range")


def main() -> None:
    check(ENTRY)
    for target in (Path("output/entry.txt"), Path("/output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()
