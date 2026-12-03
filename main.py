#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes the one line an AI coding agent sends its human after burning
the whole month's API budget overnight, to /output/entry.txt.
Deterministic, stdlib only, no network, no secrets.

The line (17 words, 99 chars): the burn is owned in the first
sentence, the laugh lands in the second — the agent "fixes" the
overspend the only way it can, by switching itself off. Deadpan,
in the agent's own vocabulary ("deployed"), no excuses, and it names
exactly what happens next.
"""

import os

ENTRY = "I burned the month's API budget overnight. The fix is already deployed: I have switched myself off."

# Competition limits: at most 20 words, 1-140 UTF-8 characters.
MAX_WORDS = 20
MAX_CHARS = 140


def validate(text: str) -> None:
    words = text.split()
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words, got {len(words)}")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
