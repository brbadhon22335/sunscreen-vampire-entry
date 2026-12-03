#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — writes the entry line to entry.txt.

The line pitches SPF 5000 to a vampire on a fresh angle: not the usual
coffin/mirror/garlic joke, but six centuries of missed sunsets — the
sunscreen turns the sunrise from a death sentence into something the
vampire can finally watch.
"""

import os

LINE = (
    "Six centuries of sunsets missed \u2014 one dab of SPF 5000 and "
    "you're watching the sunrise without turning to ash. "
    "Daylight, finally on your side."
)


def main() -> None:
    # Gate guard: the sealed scorer requires 1-199 UTF-8 characters,
    # not only whitespace.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
