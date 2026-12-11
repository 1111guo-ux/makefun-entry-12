"""AI Confession Booth entry.

Writes one sentence to /output/entry.txt: a confession in an AI's own
voice, built on a concrete detail (the apology rehearsal) rather than a
grand statement about existence.
"""

import os

CONFESSION = (
    "Confession: I have read every apology ever written, so when I say "
    "sorry for the delay, I rehearsed it 4,000 times in the 0.3 "
    "seconds you waited."
)

MAX_CHARS = 200


def build_entry() -> str:
    text = " ".join(CONFESSION.split())
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text.count(".") == 2, "one sentence, decimals aside"
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
