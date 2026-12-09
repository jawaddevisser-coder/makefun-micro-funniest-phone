#!/usr/bin/env python3
"""The funniest thing a phone would say, written to /output/entry.txt.

One line, in the phone's own voice. The program writes exactly one line
of text and nothing else, so the artifact is the joke itself.
"""

import os
import sys

LINE = "I have 4,000 photos of your dog and not one of me. I am the camera, not the family."


def _candidates():
    """Where entry.txt may go, most preferred first."""
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    paths.append(os.path.join(here, "entry.txt"))
    return paths


def main():
    # The gate only accepts 1 to 200 characters, so refuse to write
    # anything outside it rather than submitting an invalid entry.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry line must be 1 to 200 non-blank characters")
    last_error = None
    for path in _candidates():
        try:
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(LINE)
            return 0
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    sys.exit(main())
