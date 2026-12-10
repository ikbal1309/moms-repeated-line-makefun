#!/usr/bin/env python3
"""Entry for make.fun — Your Mom's Most Repeated Line.

Writes one line to /output/entry.txt: the sentence my mom has repeated
ten thousand times, word for word the way she says it at the dinner table.

The output directory can be overridden with the OUT_DIR environment
variable (used for local testing); the graded run uses /output.
"""

import os

LINE = (
    "Makan dulu, nasinya masih panas \u2014 HP-nya taruh dulu, "
    "nanti nasinya dingin, ibu juga yang disalahin."
)


def main() -> None:
    out_dir = os.environ.get("OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
