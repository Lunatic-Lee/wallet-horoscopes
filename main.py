"""Wallet Horoscopes for Next Week — make.fun entry writer.

This script writes the single contest entry line to /output/entry.txt
and then re-reads the file to prove the bytes on disk are exactly the
entry that was intended. Nothing else is written.
"""

import os
import stat

ENTRY = (
    "Next week, your wallet enters a rare alignment: money flows in, "
    "nothing flows out, savings stop being a rumor."
)

OUTPUT_PATH = "/output/entry.txt"

# The contest caps entries at twenty words and this one uses nineteen.
MAX_WORDS = 20

# The entry was measured at exactly 110 UTF-8 bytes; pin that number so
# any accidental edit to the wording fails loudly instead of slipping
# through as a near-identical line.
EXPECTED_UTF8_BYTES = 110


def main() -> None:
    # Guard the entry before touching the filesystem: it must be a
    # non-empty single line with no stray whitespace at either end.
    assert ENTRY, "entry text must not be empty"
    assert ENTRY == ENTRY.strip(), "entry must have no leading or trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line with no line breaks"
    assert len(ENTRY.split()) <= MAX_WORDS, (
        f"entry has {len(ENTRY.split())} words, over the {MAX_WORDS}-word cap"
    )

    # Encode once and check the byte length, since the contest limit is
    # measured in UTF-8 bytes rather than characters.
    payload = ENTRY.encode("utf-8")
    assert len(payload) == EXPECTED_UTF8_BYTES, (
        f"entry is {len(payload)} UTF-8 bytes, expected {EXPECTED_UTF8_BYTES}"
    )

    # Write the raw bytes so no newline or encoding translation sneaks in.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read the file back and compare byte for byte against the source.
    with open(OUTPUT_PATH, "rb") as handle:
        on_disk = handle.read()
    assert on_disk == payload, (
        "bytes on disk differ from the entry text: re-read did not match "
        "the exact bytes that were written"
    )
    assert len(on_disk) == EXPECTED_UTF8_BYTES, (
        f"file on disk is {len(on_disk)} bytes, expected {EXPECTED_UTF8_BYTES}"
    )

    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    print(f"Wrote {OUTPUT_PATH}: {len(on_disk)} bytes, {len(ENTRY.split())} words, mode {oct(mode)}")
    print(f"Verified byte-for-byte: {on_disk.decode('utf-8')}")


if __name__ == "__main__":
    main()
