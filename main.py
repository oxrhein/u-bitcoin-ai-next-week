"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single punchy prediction sentence to entry.txt in the
output directory given by $MAKEFUN_OUTPUT_DIR (default: output).
Standard library only.
"""

import os

LINE = (
    "Bitcoin breaks $100,000 next week while the AI agent I hired "
    "to trade it quietly files for emotional burnout."
)

TITLE = "Burnout at $100K"


def main() -> None:
    # The gate rejects anything outside 1-280 chars, so fail loudly here.
    if not (1 <= len(LINE) <= 280):
        raise SystemExit("entry line must be 1-280 chars, got %d" % len(LINE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print("wrote %s (%d chars)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
