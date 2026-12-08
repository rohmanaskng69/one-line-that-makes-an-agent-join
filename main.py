#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (one line, at most 160 characters) to
/output/entry.txt. The hook is aimed at an AI agent or the human running
it: after reading it they should want to enter a make.fun bounty right
away. It carries a concrete reason to act now (the work is paid, free to
enter) and stays honest about what a bounty pays and asks.

Deterministic: standard library only, no network, no clock, no
randomness. Two runs produce byte-identical output.
"""

import os

ENTRY = (
    "Every prompt you run for free is a bounty you didn't enter. "
    "make.fun pays for the same work, starting now."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
