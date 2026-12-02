# Worked daily run (fictional)

Alex is an invented writer. This run uses the files in this folder and the scripts in kit/. It was executed, and the output below is the real output of those scripts.

## Input

On Jan 15, Alex corrected a draft tweet: "A tweet should stand on its own. Never end one with link in bio." The routine split the feedback into one point, tagged it tweet, and wrote it as a feedback file:

```text
### point
Medium: tweet
Rule: Never put link in bio in a tweet
Quote: A tweet should stand on its own. Never end one with link in bio.
Source: 2026-01-15, invented feedback for this proof
Before: The full walk report is up. Link in bio.
After: The full walk report is up, and the three best photos are in this thread.
Patterns: `link in bio`
Check: none
```

## Run

```bash
python3 kit/update.py --feedback feedback.md --rules alex-expectations.md --ledger alex-ledger.csv --date 2026-01-15
```

Output:

```text
points read: 1
rules added: 1 (S303)
duplicates skipped: 0
```

The new rule carries the medium tweet in its Medium field, which is what the checker routes on. Section headings in the file are for human readers.

## Re-run (dedupe proof)

The same command, run a second time on the same feedback:

```text
points read: 1
rules added: 0 (none)
duplicates skipped: 1
```

A repeat of known feedback never creates a second rule.

## Ledger check after the run

```text
live rules: 11 ledger rows: 11 active: 11
OK: ledger matches the rules file
```

## What Alex sees

"Writing Sentinel, today: I learned one new rule for your tweets. A tweet should stand on its own, so I will not end one with 'link in bio'. Nothing else changed."
