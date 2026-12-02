# Design decisions

This document explains why the sentinel is built the way it is. Each decision answers a failure seen in ordinary agent writing help: the agent agrees with a correction, then repeats the mistake next week because nothing durable was written down.

## 1. Rules are append only, with stable ids

A rule, once added, keeps its id for life. A change is recorded as a new note in the ledger, not an in-place edit. Reason: a draft was checked against some version of the rules. If rules mutate silently, no check result can be trusted later, and no one can answer "when did you learn that, and from what?"

## 2. Every rule keeps the writer's exact words

A paraphrase drifts. The writer's quote is the ground truth the rule was built from, so each rule stores the quote, a source note, and a before and after line pair. When a rule and its quote disagree, the quote wins and the rule is the bug.

## 3. Pattern rules and manual rules are different kinds

Some preferences are mechanical: a banned word, a length limit, a hashtag count. A script can check those exactly, so they carry a pattern or a machine check. Some preferences are judgment: open with a question a reader would actually ask. A script cannot judge that, so the rule is marked manual and the agent must read it on every draft. Mixing the two kinds produces fake confidence. Keeping them apart makes each check result mean something specific.

## 4. One profile per medium

Writers do not have one style. They have a style per channel, and the channels conflict: short and dry in a tweet, long and warm in an article. A single flat list forces the agent to average the profiles, which satisfies none of them. So rules carry a medium, the checker loads Global plus one medium, and a medium rule wins over a Global rule inside its medium only. Conflicts are logged, never silent.

## 5. A cap, a ledger, and a regression eval

Three guards keep a learning system from rotting as it grows:

- A cap on active rules (default 120) forces consolidation instead of endless growth. Near duplicates get proposed merges, approved by the writer.
- A ledger that must match the rules file, checked by a script, catches bookkeeping drift the day it happens.
- A fixed eval set of drafts that must be flagged and drafts that must pass. Any change to a pattern re-runs the eval. A change that fixes one draft and breaks two good ones is a regression, and it does not ship.

## What this design does not do

- It does not score writing quality. It enforces stated preferences, which is a smaller and checkable claim.
- It does not learn from silence, likes, or analytics. Only explicit corrections become rules, because only those carry the writer's intent in words.
- It does not send, post, or publish anything. It checks drafts. The writer stays the sender.
