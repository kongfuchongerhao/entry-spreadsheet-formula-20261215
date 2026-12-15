#!/usr/bin/env python3
"""Write the spreadsheet-formula guide to entry.txt in the output directory."""

import os
from pathlib import Path

TEXT = r'''OVERDUE LIST THAT REBUILDS ITSELF (Google Sheets)
In F1: A Customer, B Due, C Amount, D Paid (blank=unpaid):
=QUERY(FILTER({A2:A,C2:C,TODAY()-B2:B},(A2:A<>"")*(D2:D="")*(B2:B<TODAY())),"select Col1,count(Col2),sum(Col2),max(Col3) group by Col1 order by sum(Col2) desc label Col1 'Customer',count(Col2) 'Open',sum(Col2) 'Owed',max(Col3) 'Oldest days'",0)
Example (today 2026-12-15):
Customer|Due|Amount|Paid
Acme|2026-12-01|400|
Beta|2026-12-10|250|
Acme|2026-12-12|150|2026-12-13
Acme|2026-11-20|100|
Gamma|2026-12-20|900|
Returns:
Customer|Open|Owed|Oldest days
Acme|2|500|25
Beta|1|250|5
Use Monday, not a rebuilt who-owes-us pivot: paid/not-yet-due rows drop out, new invoices join alone, biggest debt first.
Checklist:
- Due/Paid must be real dates, not text (Format > Number > Date).
- Any entry in D counts as paid: delete stray "no"/0 or it vanishes.
- Amounts must be numbers, not "$400" text, or QUERY skips them.
- #N/A = nobody overdue. Headers row 1; keep spill space by F1 empty.'''


def main() -> None:
    if not TEXT.strip() or len(TEXT) > 1000:
        raise ValueError(f"entry must be 1-1000 characters; got {len(TEXT)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(f"\n[{len(TEXT)} characters]")


if __name__ == "__main__":
    main()
