#!/usr/bin/env python3
"""Your Keys Locked Themselves Inside - make.fun entry.

Writes the keys' own one-sentence excuse to /output/entry.txt
(UTF-8, single sentence, 1-200 chars). The line is the winner of
the local rival duel documented in DUEL.md: the keys confess they
took a bribe from the locksmith.
"""
import os

ENTRY = (
    "We clicked the latch ourselves and left you on the porch with "
    "the grocery bags, because the locksmith offered us twenty "
    "dollars and weekends off."
)
MAX_CHARS = 200


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be one line"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
