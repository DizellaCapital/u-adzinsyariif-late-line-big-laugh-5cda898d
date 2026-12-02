"""Late Line, Big Laugh — entry program.

Writes the funniest one-line excuse for being late to work to
MAKEFUN_OUTPUT_DIR/entry.txt.

The line is a single sentence of plain text: 1-140 characters, one
line, no trailing newline. Stdlib only; deterministic — every run
writes the exact same bytes.

The excuse: the worker drove to the old office on autopilot, badged
in, and sat at the old desk for twenty minutes before anyone told
him he quit in March. Bold claim (back at the old office, badged in)
undercut by the collapse (told he quit in March) — three escalating
actions, one named place, one specific month.
"""

import os
import sys

# The excuse: autopilot to the old office; badged in; sat twenty
# minutes at the old desk before being told he quit in March.
LINE = (
    "I drove to my old office, badged in, and sat at my old desk "
    "for twenty minutes before anyone told me I quit in March"
)


def check_line(line):
    """Return an error string, or None when the line passes every gate."""
    if not line or not line.strip():
        return "entry must not be empty or only whitespace"
    if line != line.strip():
        return "entry must not have leading or trailing whitespace"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if "\t" in line:
        return "entry must be plain text with no tab characters"
    if not 1 <= len(line) <= 140:
        return "entry must be 1-140 characters, got %d" % len(line)
    if line.count(".") > 0:
        # A period would split the line into two sentences; the gate
        # wants one sentence, so any period is a failure.
        return "entry must be a single sentence with no period in it"
    return None


def main():
    problem = check_line(LINE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print("read-back mismatch: entry.txt does not match the line",
              file=sys.stderr)
        return 1
    print("wrote %d characters (%d bytes), %d words to %s"
          % (len(LINE), len(LINE.encode("utf-8")), len(LINE.split()), path))
    print("gate: 1-140 characters, single line, single sentence — OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
