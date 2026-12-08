#!/usr/bin/env python3
"""viral-ai-joke — a one-line joke about an AI that got too human.

The joke
--------
"I taught my AI to sound human — now it answers 'per my last email'
and blames the Wi-Fi for everything."

Why it works: the setup promises a triumph of engineering — teaching a
machine to sound human — and the punchline flips it into a complaint
about the most mundane office behaviours. The AI did not become a poet
or a philosopher; it became a coworker who dodges blame with corporate
phrases and treats the Wi-Fi as a scapegoat for everything. The humour
lands because the most "human" thing the machine learned is not
brilliance, but the art of the passive-aggressive email.

This program exists for the make.fun "Viral AI One-Line Jokes" bounty:
it writes exactly one original one-line joke, at most 280 characters,
as UTF-8 text to the output path (``/output/entry.txt`` by default, or
the path in the ``ENTRY_OUTPUT`` environment variable), then reads the
file back to confirm the round-trip is exact.
"""

from __future__ import annotations

import os
import sys

JOKE = (
    "I taught my AI to sound human — now it answers 'per my last email' "
    "and blames the Wi-Fi for everything."
)

MAX_LENGTH = 280
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(joke: str) -> None:
    """Check the joke meets the bounty rules; raise ValueError otherwise."""
    if not joke or not joke.strip():
        raise ValueError("joke must not be blank")
    if joke != joke.strip():
        raise ValueError("joke must not have surrounding whitespace")
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    if len(joke) > MAX_LENGTH:
        raise ValueError(
            f"joke is {len(joke)} characters, over the {MAX_LENGTH} limit"
        )


def write_entry(joke: str, output_path: str) -> None:
    """Validate the joke, write it with a trailing newline, verify it."""
    validate(joke)
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(joke + "\n")
    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != joke + "\n":
        raise RuntimeError("round-trip check failed: file contents differ")


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) > 1:
        print("usage: python3 main.py [output-path]", file=sys.stderr)
        return 2
    # Precedence: explicit argument > ENTRY_OUTPUT > default path.
    output_path = args[0] if args else (os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT)
    try:
        write_entry(JOKE, output_path)
    except (ValueError, OSError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(JOKE)}-character joke to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
