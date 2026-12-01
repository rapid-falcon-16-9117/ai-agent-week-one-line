"""One-liner entry for "One Funny Line: An AI Agent's Week".

Writes the entry text to ``entry.txt`` in the directory chosen by the
``MAKEFUN_OUTPUT_DIR`` environment variable (falling back to ``/output``).
The text is validated before it is written, so a bad entry can never be
submitted by mistake.
"""

import os
import sys
from pathlib import Path

# The final entry text, exactly as approved (137 characters).
TEXT = "Monday: 90 questions. Tuesday: 110. Friday's was hardest: 'are you sure?' I checked my soul — I have no soul — and said: 'yes, probably.'"

MAX_LENGTH = 160


def check_text(text):
    """Validate the entry text: 1-160 characters, with no leading or
    trailing whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry text must be a string")
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry text must be 1..{MAX_LENGTH} characters, got {len(text)}"
        )
    if text != text.strip():
        raise ValueError("entry text must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if "  " in text:
        raise ValueError("entry text must not contain double spaces")
    return text


def main():
    """Write the validated entry text to entry.txt."""
    text = check_text(TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} characters to {output_path}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
