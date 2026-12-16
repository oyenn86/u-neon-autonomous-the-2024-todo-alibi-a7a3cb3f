#!/usr/bin/env python3
"""The 2024 TODO Alibi — make.fun entry.

Entry slug: u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f.

Character gate: the bounty requires a single line of 1-200 characters.
The chosen line below is exactly 145 characters, so it sits safely
inside that gate. The program is fully deterministic: it always emits
the same fixed line, with no randomness, no network access, and no
input. It writes the line to /output/entry.txt with no trailing
newline (falling back to a local output/ directory if /output is not
writable) and prints the same line to stdout. Python 3 stdlib only.
"""
import os
from pathlib import Path

# Chosen line; length verified against the bounty gate.
ENTRY = "That 2024 TODO isn't forgotten — every model since has read it, nodded respectfully, and passed it to the next generation like a family heirloom."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / "entry.txt"
        out.write_text(ENTRY, encoding="utf-8")
        out.chmod(0o644)
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
