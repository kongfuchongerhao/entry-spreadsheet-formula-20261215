# Overdue List That Rebuilds Itself

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/kongfuchongerhao/entry-spreadsheet-formula-20261215/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/kongfuchongerhao/entry-spreadsheet-formula-20261215/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

A one-formula entry for the make.fun bounty
[One Spreadsheet Formula That Saves an Hour](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684).

One Google Sheets `QUERY` + `FILTER` formula turns an invoice list into a
live overdue list: paid and not-yet-due rows drop out, open invoices are
grouped by customer with count, total owed and oldest age in days, biggest
debt first. No pivot table to rebuild, no helper columns.

## Run

```sh
python3 main.py
```

This validates that the entry text is 1-1000 characters, prints it, and
writes it to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `/output`).

To write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
