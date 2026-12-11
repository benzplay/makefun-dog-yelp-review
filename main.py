#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Gate: /output/entry.txt is UTF-8 text of 1 to 199 characters.
The review wears the Yelp shape (three stars, a verdict) but
the details are seen from the floor: the phone is a glowing
rectangle, the walk is 20 minutes late, and one dropped chip
is treated by the owner like fine dining. The closing loyalty
— still my whole pack — is the dog reasoning, not a human
doing an impression. Stdlib only; prints the line and writes
it to $MAKEFUN_OUTPUT_DIR/entry.txt.
Revision after the first gate test: local run wrote 155 chars
including the newline and the star rating, inside the 199
cap, so the review ships exactly as written.
"""

import os

LINE = "★★★☆☆: He stares at the glowing rectangle, walks me 20 minutes late, then drops one chip like a Michelin chef. Still my whole pack; would live here again."
assert 1 <= len(LINE) <= 199, len(LINE)
assert "\n" not in LINE


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
