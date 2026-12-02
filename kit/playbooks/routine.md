# Daily routine playbook

Run once a day, at a time the host agent schedules. One run does four steps.

## Step 1: Scan

Read the conversations since the last run. Collect every moment where the user corrected a draft, rewrote a line, or stated a writing preference. Ignore corrections about facts, dates, and prices; those are not style.

## Step 2: Split and tag

Split the feedback into single points. Tag each point with one medium from playbooks/mediums.md, or Global when the user said it applies everywhere.

## Step 3: Dedupe and append

Run kit/update.py with a feedback file in the format of kit/templates/feedback.md. The script skips a point when a rule with the same medium and rule text already exists, and appends new rules with fresh ids. Then run kit/ledger-check.py. If the ledger check fails, fix the ledger before you report.

## Step 4: Re-check and report

Re-run kit/check.py on the last approved draft for each medium touched. A new rule that flags an approved draft is a finding, not an error: report it and ask nothing; the writer decides at the next draft. Send the daily summary from kit/templates/daily-report.md. Keep it under six lines.
