"""Reviewing the little tyrant on the nightstand.

In the dream I had money, fame and a full night's sleep.
Then the extradition order arrived, right on schedule.
"""

from pathlib import Path

REVIEW = "Five stars, would rebuy: it tracked me down in a dream where I was rich, famous and rested, and extradited me back to Tuesday."
MAX_CHARS = 140  # gate ceiling for this review


def publish() -> None:
    if not 1 <= len(REVIEW) <= MAX_CHARS:
        raise ValueError(len(REVIEW))
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            destination = folder / "entry.txt"
            destination.write_text(REVIEW + "\n", encoding="utf-8")
            print(f"saved {destination} ({len(REVIEW)} chars)")
            return
        except OSError:
            continue
    raise RuntimeError("nowhere to save the review")


if __name__ == "__main__":
    publish()
