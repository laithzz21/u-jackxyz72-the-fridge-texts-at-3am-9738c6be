#!/usr/bin/env python3
"""Write the one-line entry for 'The Fridge Texts at 3am' to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "u up? you've opened me 4 times tonight like the leftovers would "
    "change. they didn't. the milk expired tuesday. do you miss me or...?"
)
MAX_CHARS = 160


def output_dir() -> Path:
    """Pick the output directory: env override, then /output, then cwd."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    fallback = Path("/output")
    if fallback.is_dir() and os.access(fallback, os.W_OK):
        return fallback
    return Path.cwd()


def validate(entry: str) -> str:
    """Return the gated payload, or fail loudly before anything is written.

    The gate counts the trailing newline, so it is appended first and the
    length check runs on the exact bytes that will land in entry.txt.
    """
    if entry != entry.strip() or not entry.isprintable():
        raise SystemExit("entry must be printable with no surrounding whitespace")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    payload = entry + "\n"
    if not 1 <= len(payload) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(payload)} chars, gate is 1-{MAX_CHARS}")
    return payload


def main() -> None:
    payload = validate(ENTRY)
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write and re-read as bytes so no newline translation can sneak in
    # between what was validated and what the judge reads.
    data = payload.encode("utf-8")
    target.write_bytes(data)
    if target.read_bytes() != data:
        raise SystemExit("entry.txt verification failed")
    print(ENTRY)


if __name__ == "__main__":
    main()
