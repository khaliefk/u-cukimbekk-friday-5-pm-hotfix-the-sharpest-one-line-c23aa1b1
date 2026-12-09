#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes the entry (one git commit line for a Friday 5 PM production
hotfix) to ``$OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).
Stdlib-only and deterministic: the same entry is written on every run.
"""

import os
from pathlib import Path

# Gate from the kit rules: UTF-8 text of 1-100 characters, not only
# whitespace. The entry is checked against this limit before writing.
MAX_ENTRY_CHARS = 100

# The entry. "Friday 4:58" pins the deploy to two minutes before the
# weekend, which is where the wit comes from; "checkout 500s" names the
# production symptom a tired engineer needs to see first; "revert"
# names the rollback that cleared it. Nothing in the line can be cut
# without losing one of those three facts, and no fact a hotfix reader
# needs is missing, so the line stops there.
ENTRY = "fix: revert Friday 4:58 deploy, checkout 500s gone"


def validate_entry(entry: str) -> str:
    """Return ``entry`` unchanged after asserting it passes the gate.

    The gate requires 1-100 characters of UTF-8 text that is not only
    whitespace. This entry is also held to a single line, since the
    deliverable is one commit subject.
    """
    assert 1 <= len(entry) <= MAX_ENTRY_CHARS, (
        f"entry must be 1-{MAX_ENTRY_CHARS} characters, got {len(entry)}"
    )
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry, "entry must be a single line"
    return entry


def write_entry(entry: str, out_dir: str) -> Path:
    """Write ``entry`` plus a trailing newline to ``<out_dir>/entry.txt``.

    Falls back to ``./entry.txt`` when the output directory cannot be
    created or written (for example an unwritable ``OUTPUT_DIR``), so
    the graded run still produces the file. Returns the path written.
    """
    validate_entry(entry)
    payload = entry + "\n"
    target = Path(out_dir) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(payload, encoding="utf-8")
    except OSError:
        target = Path("./entry.txt")
        target.write_text(payload, encoding="utf-8")
    return target


def main() -> None:
    """Validate the entry, then write it to the output directory."""
    entry = validate_entry(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_entry(entry, out_dir)


if __name__ == "__main__":
    main()
