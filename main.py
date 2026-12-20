"""Reviewing the little tyrant on the nightstand.

It wins every morning, then sells the victory back in
nine-minute slices to a customer who never learns.
"""

from pathlib import Path

REVIEW = "Five stars: it screams at dawn like a tiny landlord, then rents me back my dignity in nine-minute snooze installments."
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
