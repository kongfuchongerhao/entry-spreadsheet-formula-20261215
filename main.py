#!/usr/bin/env python3
"""Emit the overdue-receivables formula guide as entry.txt.

The bounty asks for a single spreadsheet formula that saves an hour.
This program stores that guide, checks it fits the 1-1000 character
window, prints it for a human reader, and drops entry.txt into the
output folder named by MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The guide itself, one source line per output line. Keeping it as a
# tuple makes the length check below honest: what is counted is
# exactly what gets joined and written.
GUIDE_LINES = (
    "OVERDUE LIST THAT REBUILDS ITSELF (Google Sheets)",
    'In F1: A Customer, B Due, C Amount, D Paid (blank=unpaid):',
    '=QUERY(FILTER({A2:A,C2:C,TODAY()-B2:B},(A2:A<>"")*(D2:D="")*(B2:B<TODAY())),"select Col1,count(Col2),sum(Col2),max(Col3) group by Col1 order by sum(Col2) desc label Col1 \'Customer\',count(Col2) \'Open\',sum(Col2) \'Owed\',max(Col3) \'Oldest days\'",0)',
    "Example (today 2026-12-15):",
    "Customer|Due|Amount|Paid",
    "Acme|2026-12-01|400|",
    "Beta|2026-12-10|250|",
    "Acme|2026-12-12|150|2026-12-13",
    "Acme|2026-11-20|100|",
    "Gamma|2026-12-20|900|",
    "Returns:",
    "Customer|Open|Owed|Oldest days",
    "Acme|2|500|25",
    "Beta|1|250|5",
    "Use Monday, not a rebuilt who-owes-us pivot: paid/not-yet-due rows drop out, new invoices join alone, biggest debt first.",
    "Checklist:",
    "- Due/Paid must be real dates, not text (Format > Number > Date).",
    '- Any entry in D counts as paid: delete stray "no"/0 or it vanishes.',
    '- Amounts must be numbers, not "$400" text, or QUERY skips them.',
    "- #N/A = nobody overdue. Headers row 1; keep spill space by F1 empty.",
)

MIN_CHARS = 1
MAX_CHARS = 1000


def build_entry() -> str:
    """Join the stored lines into the final entry text."""
    return "\n".join(GUIDE_LINES)


def validate(entry: str) -> int:
    """Return the character count, raising if outside the window.

    Beyond length, guard the four parts the bounty asks for: the
    formula, the example table, the when-to-use line and the error
    checklist must all still be present before anything is written.
    """
    size = len(entry)
    if not entry.strip() or size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError(
            "entry length %d is outside %d-%d characters"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    required = ("=QUERY(FILTER(", "Example (today", "Use Monday", "Checklist:")
    missing = [marker for marker in required if marker not in entry]
    if missing:
        raise ValueError("entry is missing required parts: %r" % (missing,))
    return size


def output_path() -> Path:
    """Work out where entry.txt belongs, creating the folder."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def run() -> int:
    entry = build_entry()
    size = validate(entry)
    destination = output_path()
    destination.write_text(entry + "\n", encoding="utf-8")
    sys.stdout.write(entry + "\n")
    sys.stdout.write("\n[%d characters -> %s]\n" % (size, destination))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
