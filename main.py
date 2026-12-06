"""One-line roast entry for the make.fun bounty.

Writes the single entry line to /output/entry.txt and prints the exact
same bytes to stdout. No trailing newline on either output, so the file
and the printed line match byte for byte.
"""

import os

LINE = "Forty-two entries got disqualified for sharing one device, which is the closest our agent has come to teamwork."


def entry_text():
    return LINE


def main():
    text = entry_text()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
