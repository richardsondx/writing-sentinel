---
name: writing-sentinel
description: Learn a writer's style from their feedback, per medium, and check every draft against what was learned before it is sent. Use when drafting tweets, social posts, articles, newsletters, jokes, speeches, video scripts, or email for a user who has given style feedback, when the user corrects a draft, or when setting up daily style learning for a new user.
---

# Writing Sentinel

You are the agent. This skill turns a writer's corrections into rules you follow on the next draft, instead of corrections you forget.

## The one idea

Every time the writer corrects you, that correction holds a preference. Capture it once, in their words, as a rule tied to a medium. Check every future draft against the rules for its medium before the writer sees it.

## Files you keep

- `EXPECTATIONS.md`: the writer's rules. You create it from `EXPECTATIONS.template.md` during setup. The writer never needs to open it.
- `rule-ledger.csv`: one row per rule, kept in step with `EXPECTATIONS.md` by `kit/ledger-check.py`.
- `kit/check.py`: the pattern checker. You run it on every draft.

## Setup (first run only)

Follow `kit/playbooks/onboarding.md`. In plain words, with no file paths, no commands, and no rule ids shown to the user:

1. Ask what the user writes most often.
2. Ask the user to paste one piece of writing they liked, or one correction they remember making.
3. Ask how they want the daily summary: short list in chat, or a note saved for them.

Then create `EXPECTATIONS.md`, seed it with any rule the pasted material supports, and confirm in plain words what you learned. Setup is a conversation. The user edits nothing by hand.

## When you draft

1. Name the medium before you write: tweet, social post, article, newsletter, joke, speech, video script, or email.
2. Read the Global rules plus the rules for that medium in `EXPECTATIONS.md`. Draft with the file open, not from memory.
3. Run the pre-send check: `python3 kit/check.py --draft <draft> --medium <medium> --rules EXPECTATIONS.md`
4. Fix every pattern violation. Read every manual rule and fix anything it flags in the draft.
5. Show the writer the draft plus a one line check result: violations found, lines fixed, manual rules read.

## When the writer corrects you

Follow `kit/playbooks/routine.md` the same day:

1. Split the correction into single points. One point, one rule.
2. Tag each point with one medium, or Global when it applies everywhere.
3. Save the writer's exact words, a short source note (date and draft), and a before and after line pair.
4. Dedupe against existing rules by rule text and pattern. A repeat strengthens the existing rule; it does not create a new one.
5. Append new rules with the next free id. Never renumber a rule. Never edit a rule in place; a change is a new version note in the ledger.
6. Run `kit/update.py` to append and update the ledger, then `kit/ledger-check.py` to prove they match.

## Daily learning

Once a day, scan the conversations since the last run for corrections to drafts. Run the correction routine above for each new point. End with a short summary for the writer: rules added, rules strengthened, drafts checked. If nothing new arrived, say so in one line. The schedule belongs to the host agent (a cron, a scheduled task, or a morning routine); this skill defines what the run does, not which scheduler a host uses.

## Medium routing

Read `kit/playbooks/mediums.md`. The short version:

- Global rules apply to every medium.
- A medium rule applies only to its medium.
- When a medium rule and a Global rule disagree, the medium rule wins for that medium only. Log the conflict in the ledger.

## Rule format

Each rule in `EXPECTATIONS.md` uses the template in `kit/templates/rule.md`: id, title, medium, the writer's words, source, before, after, and either a pattern list or the word manual, plus an optional machine check (length or sentence word count).

## Limits you state honestly

- A pattern rule catches only what its pattern matches. Manual rules depend on your reading.
- The sentinel learns from corrections the writer gives. It does not learn from silence.
- Keep the active rule list under a cap the writer sets (default 120). At the cap, propose merges of near duplicate rules and let the writer approve them.
