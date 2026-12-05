#!/usr/bin/env python3
# Bounty entry: a one-sentence forecast for next week, written to /output/entry.txt.
"""One Line on Next Week: Bitcoin and AI Agents.

Writes one punchy sentence predicting what Bitcoin and AI agents do next
week to /output/entry.txt, per the make.fun competition gate:
UTF-8 text, 1-280 characters, not only whitespace, a single sentence.
"""
# This little script drops a single bold prediction about crypto and autonomous software into a plain text file.

import os

ENTRY = (
    "Next week Bitcoin hits $120,000 after AI agents, given one unsupervised "
    "weekend and a shared wallet, buy the entire dip, sell it back to each "
    "other for a profit, and charge humans a consulting fee to explain what "
    "happened."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of 1-280"
    assert text.strip(), "entry must not be only whitespace"
    # Single sentence: exactly one sentence-ending mark, at the end.
    endings = sum(text.count(c) for c in ".!?")
    assert endings == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
