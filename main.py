#!/usr/bin/env python3
"""Fortune in One Breath — make.fun entry.

Writes one fortune-cookie line for a person living in 2026 to
/output/entry.txt: exactly the line, no trailing newline.
Python 3 standard library only.
"""

import os

FORTUNE = "Look up from the screen: the life you keep scrolling for is happening now."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = FORTUNE
    # Self-check: gate requires UTF-8 text of 1 to 80 characters,
    # not only whitespace, single line.
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 80, f"fortune is {len(text)} chars, must be 1-80"
    assert text.strip(), "fortune must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "fortune must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)
    # Read-back verification: the file on disk must hold exactly the line.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == encoded, "written file does not match the fortune"
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
