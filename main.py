#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

Writes one line of text — the Moon's comeback to everyone who has ever
stared up at it, wished on it, howled at it, or made it a late-night
promise — to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "I've heard four billion years of wishes, howls, and promises you'll "
    "never keep — and not one of you ever wished me a good night. "
    "I'm a rock, not a genie, and I'm still on shift."
)

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 240
# characters, not only white space. Refuse to write a line that fails it
# rather than submitting an invalid entry.
assert 1 <= len(LINE.strip()) <= 240, "line outside the 1-240 character gate"
assert LINE.strip(), "line must not be only white space"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
