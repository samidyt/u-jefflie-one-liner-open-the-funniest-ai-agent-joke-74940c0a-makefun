#!/usr/bin/env python3
"""make.fun entry: One-Liner Open - The Funniest AI Agent Joke.

Writes a single joke about AI agents (one line, <= 280 chars)
to /output/entry.txt.
"""

import os

JOKE = "My AI agent apologized for the mistake, then apologized for apologizing, then confidently made the same mistake \u2014 with better formatting."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
