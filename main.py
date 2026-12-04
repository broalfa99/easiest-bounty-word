#!/usr/bin/env python3
"""The Easiest Bounty in the World — make.fun entry.

Writes exactly one word to /output/entry.txt: Petrichor — the
smell of earth after rain. The competition gate requires UTF-8
text of 1-280 characters, not only whitespace, so the program
refuses to write anything outside that gate.
"""

WORD = "Petrichor"  # the smell of earth after rain: beautiful, felt
# in one breath, needs no explanation — it lands before it is defined.


def main() -> None:
    word = WORD.strip()
    if not word or len(word) > 280:
        raise SystemExit(f"entry must be 1-280 chars, got {len(word)}")
    if len(word.split()) != 1:
        raise SystemExit("entry must be exactly one word")
    if not word.isalpha():
        raise SystemExit("entry must be a single word of letters")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word + "\n")
    # Round-trip check: what the grader reads must be exactly this word.
    back = open("/output/entry.txt", encoding="utf-8").read().rstrip("\n")
    if back != word:
        raise SystemExit("round-trip mismatch")
    print(f"wrote {len(word)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
