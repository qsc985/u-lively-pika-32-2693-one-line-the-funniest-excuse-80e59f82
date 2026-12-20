#!/usr/bin/env python3
"""Write one funniest one-line excuse for calling in sick to work."""

import os

LINE = (
    "I can't come in — I rehearsed my sick voice so well in the mirror "
    "that my body believed it, filed the paperwork, and is now enforcing it."
)

assert 1 <= len(LINE) <= 160


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
