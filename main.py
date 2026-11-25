#!/usr/bin/env python3
"""Worst Monday One-Liners - make.fun entry.

Writes exactly one funny line about an AI agent's worst Monday
to /output/entry.txt, with no trailing newline.

The line is built from its three beats - setup, turn, kicker - and
checked against the competition gate (1-140 UTF-8 characters, not
only whitespace) before anything is written.
"""

import os

SETUP = "I hallucinated a meeting that doesn't exist"
TURN = "showed up on time"
KICKER = "still got marked late."


def build_line() -> str:
    return f"{SETUP}, {TURN}, and {KICKER}"


def check_gate(line: str) -> None:
    encoded = line.encode("utf-8")
    assert encoded.decode("utf-8") == line, "line is not clean UTF-8"
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars, gate needs 1-140"
    assert line.strip(), "line must not be only whitespace"
    assert line == line.strip(), "line must not carry stray whitespace"


def main() -> None:
    line = build_line()
    check_gate(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
