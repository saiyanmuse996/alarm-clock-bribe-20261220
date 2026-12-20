"""A one-line review of the alarm clock on my nightstand.

Round two, new angle: the old entry made it a landlord
renting the morning back in snooze installments. This one
makes it an extradition officer. In the dream everything
was finally going well, and the clock still found me.
"""

from pathlib import Path

# The review itself. Gate for this competition: 1-140 chars.
REVIEW = (
    "Five stars, would rebuy: it tracked me down in a dream "
    "where I was rich, famous and rested, and extradited me "
    "back to Tuesday."
)
GATE_MAX = 140


def check_gate(text: str) -> str:
    """Refuse to ship a review the gate would reject.

    One line only, too: a review that wraps is a paragraph,
    and the joke dies somewhere in the second sentence.
    """
    if "\n" in text:
        raise ValueError("review must stay on one line")
    if not text.strip():
        raise ValueError("empty review")
    if len(text) > GATE_MAX:
        raise ValueError(f"{len(text)} chars, gate is {GATE_MAX}")
    return text


def destinations() -> list[Path]:
    """Judge output first, local fallback second."""
    return [Path("/output"), Path("output")]


def publish() -> Path:
    review = check_gate(REVIEW)
    last_error: OSError | None = None
    for folder in destinations():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(review + "\n", encoding="utf-8")
            print(f"saved {target} ({len(review)} chars)")
            return target
        except OSError as error:  # try the next folder
            last_error = error
    raise RuntimeError("nowhere to save the review") from last_error


if __name__ == "__main__":
    publish()
