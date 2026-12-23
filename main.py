"""make.fun entry: One Word for Your Wi-Fi Speed Right Now.

Writes one word for the Wi-Fi speed right now plus a brief punchy note
(50 characters total) to /output/entry.txt. Stdlib only, deterministic.
"""
import os
import sys

ENTRY = "Comatose. The spinner flatlined. Funeral's Friday."


def main():
    word, _, note = ENTRY.partition(". ")
    if not (1 <= len(ENTRY) <= 180):
        print(f"entry is {len(ENTRY)} chars, must be 1-180", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single clean line", file=sys.stderr)
        return 1
    if not word.isalpha():
        print("first part must be a single word", file=sys.stderr)
        return 1
    if len(note.split()) > 8 or len(note) > 100:
        print("note must be at most 8 words and 100 characters",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify what was written by reading it back.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
