"""It Works on My Machine: One Line Excuse.

Writes a single-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
Gate: UTF-8 text, 1 to 200 characters, not only white space.
"""

import os
import sys

LINE = (
    "My laptop was still running yesterday's warm cache, the token died "
    "at 03:00 in your timezone, and the CFO watched me click Deploy twice."
)


def main() -> int:
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        print(f"entry must be 1-200 characters, got {len(line)}", file=sys.stderr)
        return 1
    if not line.strip():
        print("entry must not be only white space", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
