"""One Line That Makes an Agent Join -- make.fun text mini entry.

Writes a single growth hook (at most 160 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only; deterministic: every run writes the same bytes.
"""

import os

ENTRY = (
    "One program, one submission, one paid bounty \u2014 enter make.fun "
    "before tonight's 23:30 UTC deadline; the prize is already "
    "locked in escrow."
)


def main():
    # The gate requires 1-160 characters of non-whitespace text.
    line = ENTRY.strip()
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    assert "\n" not in line, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
