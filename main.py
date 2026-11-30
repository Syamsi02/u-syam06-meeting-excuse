"""The Funniest Excuse for Skipping a Meeting.

Writes one line -- the funniest excuse for skipping a meeting --
to <output>/entry.txt, where the make.fun gate reads it.
Pure standard library, deterministic: the same line every run.
"""

import os

EXCUSE = (
    "Sorry, I can't attend — I'm in a meeting about why I keep "
    "skipping meetings, and I don't want to ruin my attendance "
    "record there."
)


def main() -> None:
    # The gate allows 1 to 140 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(EXCUSE) <= 140, f"entry is {len(EXCUSE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
