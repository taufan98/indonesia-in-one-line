#!/usr/bin/env python3
"""Indonesia in One Line — make.fun bounty u-rainaaprilia-indonesia-in-one-line-13ce195d.

Writes one vivid line (<=280 chars) promoting Indonesia to /output/entry.txt.
Deterministic: no network, no randomness, no input files.
"""

ENTRY = (
    "In Indonesia, dawn breaks over Borobudur's stone Buddhas, lunch is rendang "
    "eaten with your hands, and the night ends barefoot on a black-sand beach "
    "\u2014 book the ticket, the rest writes itself."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip() == ENTRY and ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be a single line"
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
