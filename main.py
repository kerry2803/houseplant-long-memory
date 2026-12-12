#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun bounty entry.

Writes one line — the note a neglected houseplant leaves for the person
who forgot to water it — to /output/entry.txt.
"""
import os

ENTRY = "No apology needed. I've pencilled you in for next month, same as last month, and the month my last leaf fell."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY:
        raise SystemExit(f"entry gate failed: {len(ENTRY)} chars")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Read-back guard: the file on disk must be byte-identical to what we wrote.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    expected = (ENTRY + "\n").encode("utf-8")
    if written != expected:
        raise SystemExit(f"entry.txt mismatch: wrote {len(written)} bytes, expected {len(expected)}")


if __name__ == "__main__":
    main()
