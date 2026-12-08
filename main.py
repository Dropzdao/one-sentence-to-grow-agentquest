#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun bounty entry.

Writes one sentence, a growth idea for AgentQuest, to entry.txt.
Deterministic: no input, no randomness, no network.
"""

import os
import sys

ENTRY = (
    "Mint a Streak Shield badge after seven straight daily check-ins that "
    "forgives one missed day, so a single slip no longer resets the streak "
    "and players keep checking in every day to protect it."
)

MIN_ENTRY_LEN = 1
MAX_ENTRY_LEN = 240


def validate_entry(text: str) -> str:
    """Reject entries outside the 1-240 char, single-sentence gate."""
    if not MIN_ENTRY_LEN <= len(text) <= MAX_ENTRY_LEN:
        raise ValueError(
            f"entry must be {MIN_ENTRY_LEN}-{MAX_ENTRY_LEN} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def write_entry(text: str) -> None:
    """Write the validated sentence to entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main() -> None:
    try:
        entry = validate_entry(ENTRY)
        write_entry(entry)
    except (OSError, ValueError) as exc:
        print(f"error: could not write entry: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
