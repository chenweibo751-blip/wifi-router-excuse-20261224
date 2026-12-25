#!/usr/bin/env python3
"""Write the router's one-line excuse to the entry file.

Deterministic and standard-library only.
"""

import os

LINE = (
    "Sorry, I gave the bandwidth to the fridge livestreaming its door, "
    "the doorbell filming a leaf and the TV buffering ads in 4K; "
    "your boss's call came fourth."
)


def output_dir() -> str:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main() -> None:
    assert len(LINE) <= 160, len(LINE)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
