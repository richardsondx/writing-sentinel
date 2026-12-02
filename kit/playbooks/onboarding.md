# Onboarding playbook: setup in one conversation

Goal: a new user, including a non-technical user, finishes setup by talking. The user never opens a file, never runs a command, and never sees a rule id.

## The one-paste prompt

The README carries a prompt the user pastes into their agent. When you receive it:

1. Fetch or open this repo's SKILL.md and follow it.
2. Run the three questions below, one at a time, in plain words.
3. Do the file work yourself, silently.

## The three questions

1. "What do you write most often? For example, short posts, articles, speeches, or emails. Pick as many as you like."
2. "Paste one piece of your writing you liked, or tell me one correction you often make when you edit a draft."
3. "Each morning I can learn from what you corrected the day before. Do you want a short summary in chat, or should I keep it quiet and just write better?"

## Seeding

- From question 2, extract at most two rules. State each rule back in plain words and ask "Did I get that right?" before you save it.
- Create EXPECTATIONS.md from EXPECTATIONS.template.md. Create rule-ledger.csv with one row per seeded rule.
- If the user pastes nothing, start with an empty file. Learning starts with the first correction. Say that plainly.

## Confirmation (the user sees only this kind of text)

"I learned two things today. Your short posts stay under 200 characters. Your articles open with a question. I will check every draft against what I learn, and I will tell you each morning when I learn something new."

No file paths. No commands. No ids. No jargon.
