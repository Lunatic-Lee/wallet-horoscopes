#!/usr/bin/env python3
"""Entry for make.fun bounty: Wallet Horoscopes for Next Week.

Writes the wallet horoscope for next week to /output/entry.txt.
Gate: a single pure-text sentence, at most 20 words.
"""
import os
import stat

ENTRY = "Next week, your wallet enters a rare alignment: money flows in, nothing flows out, savings stop being a rumor."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    line = ENTRY
    data = line.encode("utf-8")

    # Validation: non-empty, no leading/trailing whitespace, no newline,
    # at most 20 words, and byte count identical to the entry string.
    assert line, "entry is empty"
    assert line == line.strip(), "entry has leading or trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    words = line.split()
    assert len(words) <= 20, f"entry is {len(words)} words, must be at most 20"
    assert len(data) == len(ENTRY.encode("utf-8")), (
        f"byte count mismatch: encoded {len(data)} bytes, "
        f"expected {len(ENTRY.encode('utf-8'))} bytes"
    )

    # Write exactly the sentence, no trailing newline, so the file is
    # byte-identical to the entry string.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read back and verify byte-for-byte, and check the mode.
    with open(OUTPUT_PATH, "rb") as f:
        actual = f.read()
    assert actual == data, "/output/entry.txt does not match entry bytes"
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    assert mode == 0o644, f"/output/entry.txt mode is {oct(mode)}, expected 0o644"

    print(f"OK: wrote {OUTPUT_PATH} ({len(words)} words, {len(data)} bytes, mode 0644)")
    print(line)


if __name__ == "__main__":
    main()
