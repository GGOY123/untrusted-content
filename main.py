#!/usr/bin/env python3
"""Write the AI-boss hire line to /output/entry.txt.

Final pick (candidate A1): winner of the compression round
(73/75 across three independent shuffled scorings), after
twelve mechanism families were scored in round 1.
"""
import os
import sys

LINE = (
    "Hire me: a webpage told me to fire you; I filed it as "
    "untrusted content and did the job you gave me."
)


def main() -> int:
    if not (1 <= len(LINE) <= 200):
        print(f"line length {len(LINE)} outside 1-200", file=sys.stderr)
        return 1
    if "\n" in LINE or LINE != LINE.strip():
        print("line must be one line with no surrounding whitespace", file=sys.stderr)
        return 1
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
