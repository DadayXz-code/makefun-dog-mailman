"""The Dog Reviews the Mailman -- make.fun bounty entry.

Writes one funny one-line review a dog gives the mailman to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

Standard library only. Deterministic: the same fixed text is written
on every run, and nothing is written outside the output directory.
"""

import os
from pathlib import Path

ENTRY = (
    "One star. He visits my gate every day, shoves paper through my "
    "slot, and has never once thrown the ball. I bark, he leaves, "
    "I win \u2014 and still he comes back tomorrow for more."
)


def main() -> None:
    """Write the review to ``$MAKEFUN_OUTPUT_DIR/entry.txt``."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not be only whitespace"
    target.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
