#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology — make.fun entry (program/v1).

Writes one sentence, the shameless apology a housecat gives after knocking
a full cup of coffee onto a keyboard, to /output/entry.txt, then validates
the competition gate (UTF-8 text, 1-200 characters, not only whitespace)
and reads the file back to confirm.

The apology is voided by its own "but": the spill is the human's fault
for putting a warm flat rectangle — the keyboard — in the cat's sunbeam
and expecting a cat to simply walk around it. No regret anywhere, just
feline entitlement and one concrete detail, the sunbeam, doing the work.

Stdlib only. No network, no secrets, no input files.
"""

import os

ENTRY = (
    "I apologise for the coffee on your keyboard, but you put a warm flat "
    "rectangle in my sunbeam and expected me to simply walk around it."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The entry text below is fixed: one sentence, 134 chars, plain ASCII.
# The gate re-checks length on every run, so any future wording change
# must stay inside 1-200 chars or the program refuses to write.


def main() -> None:
    # Gate check on the sentence itself before anything touches the disk.
    if not isinstance(ENTRY, str):
        raise SystemExit("entry is not text")
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate needs 1-200")
    if not ENTRY.strip():
        raise SystemExit("entry is only whitespace")
    if any(ord(ch) > 127 for ch in ENTRY):
        raise SystemExit("entry must be plain ASCII")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read it back and confirm byte-for-byte what the gate will see.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    if text != ENTRY:
        raise SystemExit("written file does not match the entry")
    if len(raw) != len(ENTRY.encode("utf-8")):
        raise SystemExit("written bytes do not match the entry")
    if not 1 <= len(text) <= 200 or not text.strip():
        raise SystemExit("written file fails the gate")
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")


if __name__ == "__main__":
    main()
