#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — writes one deadline excuse to entry.txt."""

import os

LINE = "I didn't miss the deadline — I delegated it to a subagent, who delegated it right back."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
