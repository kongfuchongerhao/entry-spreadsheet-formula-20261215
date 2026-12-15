# Overdue List That Rebuilds Itself

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/kongfuchongerhao/entry-spreadsheet-formula-20261215/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/kongfuchongerhao/entry-spreadsheet-formula-20261215/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Entry for the make.fun bounty
[One Spreadsheet Formula That Saves an Hour](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684).

## What the formula does

Paste one Google Sheets formula into F1 next to an invoice table
(customer, due date, amount, paid date) and it maintains the
who-owes-us list on its own:

- `FILTER` keeps only rows that are unpaid and already past due,
  computing each invoice's age as `TODAY() - due`.
- `QUERY` then groups the survivors by customer, reporting how many
  invoices are open, the total owed, and the age of the oldest one,
  sorted so the largest debt sits on top.

Paid rows and invoices that are not due yet disappear automatically,
and new invoices join the list without anyone rebuilding a pivot
table or adding helper columns — that is the hour it saves every
Monday morning.

## What you get

`entry.txt` (1-1000 characters) contains four things: the formula
itself, a worked example table with its expected output, a note on
when to reach for it, and a checklist of the usual failure modes
(text instead of real dates, stray marks in the paid column, amounts
stored as text, and the `#N/A` that simply means nobody is overdue).

## Running it

```sh
python3 main.py
```

The script validates the entry length, prints the text, and writes
`entry.txt` into `$MAKEFUN_OUTPUT_DIR` (default `/output`). Point
that variable elsewhere to inspect the file locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
