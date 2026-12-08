"""One-line joke for make.fun's "Viral AI One-Line Jokes".

This tiny program writes a single original one-line joke — the kind an
AI would tell about itself — to a text file. The joke is a true
observation with a sharp turn: the AI, asked to sound more human,
does not become warmer or wiser; it adopts the two most recognisable
human office habits, the passive-aggressive "per my last email" and
blaming the Wi-Fi for everything. Setup and punchline land in one
breath, in the AI's own voice.

Usage:
    python3 main.py [output-path]

Writes the line (plus a trailing newline) to the given path, the
ENTRY_OUTPUT environment variable, or /output/entry.txt by default,
creating parent directories as needed. Standard library only, no
network access. The gate requires UTF-8 text of 1 to 280 characters,
not only whitespace, on a single line.
"""

import os
import sys

# The joke, in two beats: the setup (taught to sound human) and the
# turn (it copies our worst office habits, not our best qualities).
JOKE = (
    "I taught my AI to sound human — now it answers "
    "'per my last email' and blames the Wi-Fi for everything."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_LENGTH = 280


def validate_line(line: str) -> None:
    """Validate the line against the bounty gate.

    The line must be 1-280 characters and not only whitespace. It
    must also be a single line: the judge reads it as one joke, so
    an embedded newline would silently turn it into two.
    """
    if not line or not line.strip():
        raise ValueError("line must not be blank")
    if line != line.strip():
        raise ValueError("line must not carry surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line, no newlines")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_LENGTH} limit"
        )


def main(argv=None) -> int:
    validate_line(JOKE)
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) > 1:
        print("usage: python3 main.py [output-path]", file=sys.stderr)
        return 2
    output_path = args[0] if args else (os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    # Read the file back: the gate reads what is on disk, not what
    # we intended to write, so prove the round-trip before claiming
    # success. A mismatch (encoding, newline translation) fails here
    # instead of silently failing the bounty gate.
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != JOKE + "\n":
        raise ValueError(f"round-trip mismatch in {output_path}")
    print(f"Wrote {len(JOKE)}-character line to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
