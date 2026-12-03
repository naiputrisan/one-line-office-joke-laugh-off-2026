#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes one original one-line office joke to entry.txt for the judge.
The grader reads $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and checks it is UTF-8 text of 1 to 200 characters.
"""

import os

JOKE = "My boss calls it 'wearing many hats'; payroll calls it one salary."

def main() -> None:
    # Enforce the competition gate ourselves: 1-200 chars, not only whitespace.
    text = JOKE.strip()
    if not 1 <= len(text) <= 200 or not text.strip():
        raise SystemExit(f"entry invalid: {len(text)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")

if __name__ == "__main__":
    main()
