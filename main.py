"""Fridge Roast: one line roasting a smart fridge.

Writes the locked roast line to /output/entry.txt.

The line is a single fixed string: the fridge's firmware update leaves the
ice maker dispensing judgment instead of ice. Validation runs BEFORE any
write: every gate violation is collected into one list and reported together,
and a failed validation exits non-zero without touching the output file.
"""

import re
import sys
from pathlib import Path

FINAL_LINE = (
    "My smart fridge updated its firmware "
    "and now the ice maker only dispenses judgment."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")

MAX_CHARS = 200
MIN_CHARS = 1

_CONTROL_CHAR_PATTERN = re.compile(r"[\x00-\x1f\x7f]")
_NEWLINE_PATTERN = re.compile(r"[\r\n]")


def validate(line):
    """Check one roast line against the competition gate.

    Returns a list of every violation found (empty list means valid).
    The checks never stop early: a line can be too long, multi-line and
    carry a control character at once, and all three are reported.
    """
    errors = []
    if len(line) < MIN_CHARS:
        errors.append("line is empty (gate needs 1-200 characters)")
    if len(line) > MAX_CHARS:
        errors.append(
            "line is %d characters, over the 200-character gate" % len(line)
        )
    if not line.strip():
        errors.append("line is only whitespace")
    if _NEWLINE_PATTERN.search(line):
        errors.append("line must be a single line (no newline characters)")
    if _CONTROL_CHAR_PATTERN.search(line):
        errors.append("line contains a control character")
    return errors


def main(output_path=DEFAULT_OUTPUT, line=FINAL_LINE):
    """Validate the line, then write it exactly (no trailing newline).

    Returns 0 on success, 1 when validation fails (nothing is written).
    """
    problems = validate(line)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(line.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
