# Writing Sentinel

An agent skill that learns how you write, one correction at a time, per medium, and checks every draft against what it learned before you see it.

## Why it exists

Working with a writing agent has a loop most writers know well. The agent drafts. You correct the same things you corrected last week: the opening, a word you never use, a length you always cut to. The agent agrees, fixes that draft, and forgets. Nothing was written down, so next week starts from zero.

Writing Sentinel breaks that loop with a small mechanism:

1. Each correction you give is saved once, in your own words, as a rule tied to a medium.
2. Rules live in a file your agent reads before it drafts, not in chat memory.
3. A script checks each draft against the rules for its medium before the draft reaches you.
4. Once a day, the agent scans your recent corrections, adds new rules, and skips ones it already has.

The result is measurable: a fixed set of test drafts that must be flagged, and test drafts that must pass, re-run every time a rule changes.

## Start in one paste

Copy this prompt into your agent (Muse, ChatGPT, or any agent that can read a repo and keep files). The agent does the rest in conversation. You edit no files and run no commands.

```text
Set up Writing Sentinel for me from https://github.com/richardsondx/writing-sentinel - read its SKILL.md and follow it. Ask me three questions, one at a time: what I write most often, one correction I often make or a sample I like, and whether I want a short morning summary. Create my expectations file yourself, confirm in plain words what you learned, then check every draft against my rules for its medium, and learn from every correction I give you, once a day. Show me no file paths, commands, or rule ids.
```

Setup takes about a minute. The agent asks what you write, takes one correction or one sample you like, and confirms what it learned in plain words. A full scripted setup, exactly as a non-technical user sees it, is in [examples/parents-walkthrough.md](examples/parents-walkthrough.md).

## The 60-second example

Alex is a fictional writer in this repo's examples. One correction, end to end:

- Draft tweet: "So, here is the very good news about the walk. #trails #walking"
- Alex: "Starting with 'So' sounds like I am mid-argument. Just say the thing."
- Rule learned (tweet): do not open a tweet with "So", kept with Alex's words and the draft it came from.
- Next draft: "Here is the good news about the walk."
- The checker now flags any tweet that opens with "So" before Alex sees it.
- The same opening in an article is untouched. The rule belongs to tweets.

Alex's full rule set, in three mediums, is in [examples/alex-expectations.md](examples/alex-expectations.md).

## What happens each day

Learning runs once a day, at a time your agent schedules. You do nothing to trigger it.

1. **Scan.** The agent reads the day's conversations and collects every correction you made to a draft.
2. **Split and tag.** Each correction becomes single points, and each point is tagged with a medium: tweet, article, speech, and so on.
3. **Dedupe and add.** A point that matches a rule you already taught is skipped. A new point becomes a new rule, with your words, its source, and a before and after pair.
4. **Report.** You get a short summary: what was learned, in plain words, grouped by medium. Quiet days get one line: nothing new.

## One style per medium

You do not write tweets the way you write speeches, so the sentinel does not keep one flat style. It keeps a Global profile plus one profile per medium:

| Medium | What it covers |
| --- | --- |
| Global | Rules that apply everywhere, like a word you never use |
| Tweet | Short posts, length limits, hashtag habits |
| Social post | LinkedIn, Threads, and Facebook posts |
| Article | Blog posts and essays, openings, structure |
| Newsletter | A recurring issue voice that readers expect |
| Joke | Setup, timing, and words you avoid in comedy |
| Speech | Spoken sentences, fillers, pacing for a room |
| Video script | Narration written to pictures |
| Email | Direct asks, subject lines, sign-offs |

Routing is simple and strict. A draft is checked against Global plus its own medium, and nothing else. When a medium rule and a Global rule disagree, the medium rule wins inside that medium only, and the conflict is written in the day's log. A lesson learned on a tweet never leaks into an article. The full routing rules are in [kit/playbooks/mediums.md](kit/playbooks/mediums.md), with a worked routing proof in [examples/pre-send-check.md](examples/pre-send-check.md).

## How a rule looks

Every rule has the same anatomy, so a human can audit what the agent believes and why:

```text
## S103: Do not open a tweet with So
Medium: tweet
Your words: "Starting with 'So' sounds like I am mid-argument. Just say the thing."
Source: date and the draft it came from
Before: So, the bridge walkway reopens on Friday.
After: The bridge walkway reopens on Friday.
Patterns: a machine pattern when one fits, or the word manual
Check: none, or a limit like length:200 or sentence_words:25
```

Three properties matter. Your words are quoted, so the rule can be judged against your intent. The before and after pair shows the rule applied. And each rule is one of two kinds: a pattern rule a script can check exactly, or a manual rule the agent must read and judge. The check result reports the two kinds separately, so a clean script run never claims more than it proved.

## Install

**One paste (recommended).** Use the prompt above. It works for non-technical users and takes about a minute.

**Muse or a skills-based agent.** Clone this repo into your skills folder, or copy `SKILL.md`, `EXPECTATIONS.template.md`, and `kit/` into a skill folder named `writing-sentinel`. Ask the agent to set you up; it runs the same three questions.

**Claude Code.** Add the repo to your project or your user skills directory, then say "set up Writing Sentinel". The skill file is plain markdown with standard frontmatter (name and description), so Claude Code loads it like any other skill.

**Codex or an AGENTS.md agent.** Copy the body of `SKILL.md` into your `AGENTS.md`, or point the agent at this repo and ask it to follow `SKILL.md`. Keep `kit/` beside it so the checker paths resolve.

Honest note on testing: the tested artifact is the skill format itself (frontmatter, file layout, and the Python kit, which needs only Python 3). Host products change how they load skills over time, so if a host will not load the folder as a skill, the one-paste prompt still works: the agent reads the repo and follows it as instructions.

## File layout

```text
SKILL.md                     the skill your agent loads
EXPECTATIONS.template.md     the empty starter file, split by medium
kit/
  check.py                   pattern checker, medium aware
  update.py                  appends new rules, skips duplicates, updates the ledger
  ledger-check.py            proves the ledger matches the rules file
  eval.py                    regression eval over the fixture drafts
  eval/                      10 drafts that must be flagged, 10 that must pass
  playbooks/                 onboarding, daily routine, medium routing
  templates/                 rule, feedback, daily report, pre-send report
examples/                    a fictional writer, worked runs, a scripted setup
docs/design.md               why the system is built this way
```

## Evaluation

Claims here are checked, not asserted. The repo ships a fixed eval and the scripts to run it:

```bash
python3 kit/eval.py --rules examples/alex-expectations.md --eval-dir kit/eval
python3 kit/ledger-check.py --rules examples/alex-expectations.md --ledger examples/alex-ledger.csv
```

- Bar: at least 8 of 10 bad drafts flagged, 0 of 10 good drafts flagged.
- Result on the fictional Alex rules, run for this release: 10 of 10 bad drafts caught, 0 of 10 good drafts flagged.
- The daily routine was run twice on the same invented feedback: first run added 1 rule, second run added 0 and skipped 1 duplicate.
- The routing proof: a phrase banned in tweets was flagged in a tweet draft and passed in an article draft, using the same rules file.

Anyone can re-run these in under a minute and get the same numbers, because the fixtures and rules ship in the repo.

## Privacy

- Your rules file lives with you, on your machine or in your agent's workspace. This repo ships with zero rules in its template and fictional rules in its examples.
- There is no telemetry, no account, and no server. The kit is local Python.
- Your corrections are your data. If you fork this repo for your own learning, the included `.gitignore` keeps your filled-in expectations file and ledger out of the fork by default.

## Design decisions

Five choices carry the system. Each is argued in full in [docs/design.md](docs/design.md).

- Rules are append only with stable ids, so any past check can be traced to the rules that produced it.
- Every rule keeps your exact words, so drift between a rule and your intent is visible.
- Pattern rules and manual rules stay separate, so a script result never claims judgment it did not make.
- Style is stored per medium, because channels conflict and a flat average satisfies none of them.
- A rule cap, a ledger check, and a regression eval keep the system honest as it grows.

## Limits

- The sentinel learns from corrections you state. It does not infer taste from silence, likes, or view counts.
- A pattern rule catches only what its pattern matches. New phrasings of a banned idea need a manual rule or a better pattern.
- It checks drafts against your stated preferences. It does not grade whether the writing is good, and it does not write in place of your judgment.
- Daily learning depends on your host agent's scheduler. The skill defines the run; the host runs it.

## Roadmap

- More fixture packs per medium, so eval coverage grows beyond tweet, article, and speech.
- A merge tool that proposes consolidations when the rule cap approaches, with before and after eval results attached.
- Translations of the onboarding playbook, keeping the three-question shape.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). The short version: every example fictional, every behaviour change backed by an eval case, and user-facing text stays plain.

## Author

Built by Richardson Dackam, in Toronto. Richardson builds agent skills and multi-agent workflows in public, including the Handover orchestration skill this release was produced and verified with: separate generator, verifier, and judge, with a fixed predicate agreed before the work started.

## License

MIT. See [LICENSE](LICENSE).
