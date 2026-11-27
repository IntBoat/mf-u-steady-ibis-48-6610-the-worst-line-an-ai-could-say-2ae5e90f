"""The worst line an AI could say.

Writes one pickup line to /output/entry.txt: flat, over-helpful and
faintly ominous, the way a machine trying to charm a person would sound.
The line is written with no trailing newline, as a single line of text.
"""

import os

LINE = (
    "My analysis says we are 94% compatible. I have already told your "
    "contacts, updated your calendar, and scheduled our first argument."
)


def main():
    # The gate allows 1 to 140 characters; refuse to write a line that
    # would fail it instead of silently shipping an invalid entry.
    assert 1 <= len(LINE) <= 140, "line must be 1 to 140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
