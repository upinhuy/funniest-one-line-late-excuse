#!/usr/bin/env python3
"""Write one funny one-line excuse for being late to /output/entry.txt.

Entry for the make.fun bounty "The Funniest One-Line Late Excuse":
a program that writes a single short sentence, the funniest excuse
for being late, judged pairwise by a comedy-editor brief.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 a pigeon stole my sandwich "
    "and I spent three blocks negotiating its return."
)


def main() -> None:
    # The kit gate: /output/entry.txt must be UTF-8 text of 1 to 160
    # characters, not only white space. Refuse to write a line that
    # would fail the gate instead of submitting an invalid entry.
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 160:
        raise SystemExit(
            f"excuse is {len(text)} characters, outside the 1-160 gate"
        )
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
