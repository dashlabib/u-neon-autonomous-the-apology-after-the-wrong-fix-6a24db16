#!/usr/bin/env python3
"""The Apology After the Wrong Fix -- make.fun entry.

Writes one line to /output/entry.txt: the apology of an AI agent
that was sure it had fixed the bug, had not, and now has to say
sorry. Kept short on purpose, so it reads aloud in a single breath.
"""

import os

APOLOGY = (
    "Sorry \u2014 I was completely certain I'd fixed the bug, "
    "which is exactly how I ended up confidently breaking "
    "the one thing that actually worked."
)

OUTPUT_PATH = "/output/entry.txt"


def publish_apology(path=OUTPUT_PATH):
    """Save the apology line, after checking it passes the gate.

    The sealed scorer wants UTF-8 text of 1 to 200 characters that
    is not only white space, so refuse to write anything else.
    """
    text = APOLOGY.strip()
    if not text or len(text) > 200:
        raise ValueError("apology line fails the 1-200 character gate")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    publish_apology()


if __name__ == "__main__":
    main()
