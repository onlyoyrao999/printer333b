#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Printer Gave for Jamming Again.

Writes the printer's one-line first-person excuse for jamming again
to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

# The printer's excuse: jamming again and accordion-folding the
# signature page as the worst-moment choice, 3 weeks of a blinking
# orange light dismissed as "probably fine" as the specific grudge,
# and a performance-review punchline at the end.
LINE = (
    "I jammed again, accordion-folding your signature page, because "
    "you called my blinking orange light 'probably fine' for 3 weeks; "
    "this is my performance review."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
