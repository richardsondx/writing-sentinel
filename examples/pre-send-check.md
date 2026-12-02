# Worked pre-send check (fictional)

Same setup as the daily run: Alex's rules, plus the tweet rule the daily run added.

## A tweet draft that breaks the new rule

Draft: "The full walk report is up. Link in bio."

```bash
python3 kit/check.py --draft draft-tweet.txt --medium tweet --rules alex-expectations.md
```

Output:

```text
line 1: S303 (Never put link in bio in a tweet, tweet) matched 'Link in bio' in: The full walk report is up. Link in bio.
---
medium: tweet
rules loaded: 11 (active for this medium: 6)
pattern violations: 1
manual rules needing a read: S002
result: FAIL, 1 pattern violation(s)
```

The agent fixes the line before Alex sees the draft: "The full walk report is up, and the three best photos are in this thread."

## The same phrase inside an article draft

Draft: "Read the full walk report on our site, link in bio at the end of the page."

Checked as an article, the tweet rule does not apply:

```text
---
medium: article
rules loaded: 11 (active for this medium: 5)
pattern violations: 0
manual rules needing a read: S002, S201
result: PASS, 0 pattern violations
```

That is per-medium learning in one picture: the lesson was about tweets, so articles are untouched by it.
