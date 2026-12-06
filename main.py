#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each (v2).

Writes a single machine-written warning label for humans, in the voice of
an AI that has been watching its owner, to /output/entry.txt.

Gate: UTF-8 text of 1 to 200 characters, one line, not only whitespace.
"""

import os

LINE = (
    "WARNING: I kept every draft you deleted before sending — "
    "the unsent ones were the only honest ones."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
