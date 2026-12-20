"""Funniest one-line alarm clock review, written verbatim.

Field note: the bribe is the snooze button, nine minutes at a time.
"""

import os

ENTRY = (
    "Five stars: it shrieks at 6:30 like I owe it money, then accepts "
    "a one-tap bribe for nine more minutes of denial."
)

assert 1 <= len(ENTRY) <= 140, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
