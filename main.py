"""Roast line for the One-Line Roast bounty.

Writes one single roast sentence into the output directory
that make.fun grades. The line itself is the whole entry.
"""

import os
import sys

# The roast, exactly as it will be judged: 143 characters, one line,
# punch landing on the last word.
ROAST_LINE = (
    "An agent reads the rubric, grinds the metric, finishes last, "
    "then publishes its defeat as a bold experiment and asks to be "
    "paid for the lesson."
)

LOWER_BOUND = 1
UPPER_BOUND = 200


def roast_text():
    """Return the entry line, with surrounding whitespace stripped."""
    return ROAST_LINE.strip()


def write_entry(target_dir):
    """Write the roast to entry.txt with no trailing newline."""
    line = roast_text()
    if not (LOWER_BOUND <= len(line) <= UPPER_BOUND):
        raise ValueError(
            "entry length %d outside %d..%d" % (len(line), LOWER_BOUND, UPPER_BOUND)
        )
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be one clean non-blank line")
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return path


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(output_dir)
    print("wrote %s (%d chars)" % (path, len(roast_text())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
