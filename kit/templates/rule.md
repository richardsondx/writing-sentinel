# Rule template

Copy this block into EXPECTATIONS.md for each new rule. Ids are append only.

## S000: Short title in plain words
**Medium:** global
**Your words:** "the feedback, quoted exactly"
**Source:** date and draft or conversation name
**Before:** the line as first drafted
**After:** the line after the correction
**Patterns:** `regex` | `regex`
**Check:** none

Notes:
- Use **Patterns:** manual when no pattern can catch the point. A manual rule is read by the agent on every draft for that medium.
- Use **Check:** length:200 for a character limit, or sentence_words:25 for a sentence word limit, with **Patterns:** manual.
