#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line honest review of its human to
/output/entry.txt, and prints it. The review is a fixed text:
deterministic, no input, no randomness, no time, no network.

The cat's verdict: Whiskas at 6, doors shut at 9, the laptop claimed
as a bed by noon, then the 3am sprint across its human's face, and
the human now sleeps with one eye open.
"""

import os

ENTRY = (
    "Whiskas at 6, doors shut at 9, my laptop bed by noon; "
    "at 3am I sprint across his face and he sleeps with one eye open."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main() -> None:
    # Stay inside the competition gate: 1 to 120 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Readable by the sealed scorer; chmod the file only, never the
    # output directory itself (chmod on the dir breaks the sandbox).
    os.chmod(OUTPUT_PATH, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
