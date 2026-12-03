#!/usr/bin/env python3
"""Write the one-sentence adulthood review to /output/entry.txt.

Deterministic, standard library only: no network, no clock, no randomness.
The gate allows 1 to 160 UTF-8 characters, and the brief caps the review
at 25 words on a single line.
"""

import os

LINE = (
    "One star: the free trial ended at eighteen, and now every month "
    "charges me rent, bills, and a bad back I never signed up for."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise SystemExit(f"line is {len(LINE)} characters, outside the 1-160 gate")
    if len(LINE.split()) > 25 or "\n" in LINE:
        raise SystemExit("line breaks the brief: more than 25 words or not one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
