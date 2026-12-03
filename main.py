"""Sell a comb to a bald man in one line.

Writes a single sales pitch (at most 199 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The pitch sells the comb on the one thing a bald head actually
offers it: a perfectly smooth surface. The joke is the mismatch
itself -- a comb sold as a skating rink for a bare head -- not a
punchline bolted on.
"""

import os

LINE = (
    "Sir, this comb is just $5, and on a head as smooth as yours "
    "it glides like a skater on fresh ice \u2014 buy it now, and "
    "let your shine shine."
)


def main() -> None:
    if not (1 <= len(LINE) <= 199):
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-199")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
