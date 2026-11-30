#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — writes one deadline excuse to entry.txt."""

LINE = "I didn't miss the deadline — I delegated it to a subagent, and the subagent delegated it back."


def main():
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
