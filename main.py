#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — entry program.

Writes a single-line pitch (1-200 characters) for a completely useless
everyday invention to /output/entry.txt. The output is fully deterministic:
the same pitch, byte for byte, on every run.
"""

import os

PITCH = (
    "Meet the Doorbell Whisperer: a doorbell that texts you "
    "'someone's at the door' while you're standing right next to it. "
    "We're seeking $1.5 million. It cannot ring."
)


def main() -> None:
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = PITCH.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"pitch must be 1-200 characters, got {len(text)}")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
