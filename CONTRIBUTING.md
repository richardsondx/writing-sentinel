# Contributing

Thanks for looking. This project values proof over claims.

## Ground rules

- Every example must be fictional. Never contribute a real person's feedback, rules, or writing.
- Every behaviour change needs an eval case: one draft that must be flagged, or one that must pass.
- Run the full check set before you open a pull request:

```bash
python3 kit/eval.py --rules examples/alex-expectations.md --eval-dir kit/eval
python3 kit/ledger-check.py --rules examples/alex-expectations.md --ledger examples/alex-ledger.csv
python3 kit/check.py --draft examples/sample-tweet.txt --medium tweet --rules examples/alex-expectations.md
```

- Keep user-facing text in plain language. Setup and daily use must never show a user a file path, a command, or a rule id.
- One pull request, one change. Describe the mechanism you changed and the eval result that proves it.
