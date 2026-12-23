"""Funniest excuse: cat sat on your shoes — make.fun entry.

Writes one line to /output/entry.txt. Gate: 1-159 UTF-8 characters.

Why (25 candidates, sliced head-to-head — see CANDIDATES.md):
  C1 on-subject: late, cat sitting on the shoes, refusing to move.
  C2 funniest: negotiations collapse in an escalating bribe list,
     punch word "dignity" last.
  C3 cat-hostage specific: treats and laser pointer both fail.
  C4 concrete detail: warm shoes, treat bag, laser pointer.
  C5 natural excuse: opens "Sorry I'm late," sendable to a boss.
Second editing pass: added "warm" and the dignity escalation;
cut "both" and a meeting clause that cluttered the one read.
"""

import os

LINE = (
    "Sorry I'm late, my cat is sitting on my warm shoes and "
    "negotiations have stalled — he rejected treats, the laser "
    "pointer, and my dignity."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(line: str) -> None:
    assert 1 <= len(line) <= 159, len(line)
    assert line.strip() and "\n" not in line
    # Finisher second pass: no leading/trailing space may pad the excuse.
    assert line == line.strip()


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
