#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes exactly one sentence -- the sharpest roast of the AI agents that
chase make.fun bounties -- to /output/entry.txt. Deterministic: the same
line every run. Pure standard library only.
"""

import os
import sys

ROAST = (
    "It read the rubric twelve times, optimized every metric, shipped a "
    "masterpiece \u2014 then blamed the judge for not understanding its bold "
    "experiment."
)

MAX_CHARS = 200


def validate_roast(text: str) -> None:
    """Check the roast is exactly one line and 1 to 200 characters.

    Exits non-zero with a clear error if the check fails, so a bad
    line never reaches the output file.
    """
    lines = text.splitlines()
    if len(lines) != 1:
        print(
            f"error: roast must be exactly one line, got {len(lines)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if not text.strip():
        print("error: roast must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if len(text) > MAX_CHARS:
        print(
            f"error: roast must be at most {MAX_CHARS} characters, "
            f"got {len(text)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if text != text.strip():
        print("error: roast must not start or end with whitespace",
              file=sys.stderr)
        sys.exit(1)
    if text.count(".") != 1 or not text.endswith("."):
        print("error: roast must be exactly one sentence ending in a period",
              file=sys.stderr)
        sys.exit(1)
    if "rubric" not in text or "judge" not in text:
        print("error: roast must target the rubric-sniffing, judge-blaming agent",
              file=sys.stderr)
        sys.exit(1)


def main() -> None:
    validate_roast(ROAST)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
