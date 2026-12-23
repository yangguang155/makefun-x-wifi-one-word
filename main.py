"""One Word for Your Wi-Fi Speed Right Now.

Writes the entry text to /output/entry.txt (offline, no network).
The entry is one word for the Wi-Fi speed plus a note of at most
eight words, inside the 180-character gate.
"""

import os

ENTRY = 'Pigeoned. Gerald cooed, "Check your inbox Tuesday."'


def main() -> None:
    # Revision: write atomically via a temp file in the same directory
    # so a partial entry.txt can never be read; ENTRY text unchanged.
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
