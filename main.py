"""Not His Landlord — a one-line excuse from an alarm clock.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = "Please excuse him: I rang nine times, he begged nine extensions — I am a clock, not his landlord."


def _output_dir():
    """Pick the first writable output directory, in priority order."""
    candidates = [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output", "./"]
    for candidate in candidates:
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
        except OSError:
            continue
        if os.access(candidate, os.W_OK):
            return candidate
    return "./"


def main():
    path = os.path.join(_output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
