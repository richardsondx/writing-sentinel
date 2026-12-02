# The parents path: setup as a non-technical user sees it

This walkthrough is scripted and fictional. It shows the exact chat a non-technical user sees when they paste the one-paste prompt from the README into their agent. The user is "Sam", who writes a short weekly email to family and the odd speech for community events. Sam never sees a file path, a command, or a rule id. The agent does the file work silently between replies.

---

**Sam:** (pastes the one-paste prompt from the README)

**Agent:** I can do that. I will learn how you like to write from the corrections you give me, and I will check drafts before I show them to you. Three quick questions. First: what do you write most often? For example, short posts, articles, speeches, or emails. Pick as many as you like.

**Sam:** Mostly emails to my family. And a little speech twice a year at our community hall.

**Agent:** Good, I will keep a separate ear for each of those, because a family email and a hall speech do not sound the same. Second question: paste one piece of your writing you liked, or tell me one correction you often make when you edit a draft.

**Sam:** I always take out the long first sentence. I ramble at the start. My daughter says my emails get good after the third line.

**Agent:** Did I get this right? You want me to cut the long warm-up at the start of your emails and begin with the point. Speeches can keep a slower opening, because that rule was about email.

**Sam:** Yes, that is right. Just the emails.

**Agent:** Last question. Each morning I can learn from what you corrected the day before. Do you want a short summary in chat, or should I keep it quiet and just write better?

**Sam:** A short summary is fine. Keep it short though.

**Agent:** Done. I learned one thing today: your emails start with the point, with no long warm-up. I saved that for emails only, not for your speeches. From now on, when you correct a draft, I will remember the correction and check the next draft against it. I will send you a short summary each morning when I learn something new, and say nothing on days when I do not.

---

## What happened behind the chat (for reviewers)

1. The agent loaded SKILL.md from this repo and followed kit/playbooks/onboarding.md.
2. It created the user's expectations file from EXPECTATIONS.template.md and seeded one rule, medium email, from Sam's answer to question 2, after Sam confirmed the wording.
3. It recorded the rule in the ledger and ran the ledger check. Both steps are silent to Sam.
4. The confirmation names what was learned, which medium it belongs to, and what happens next. That is the whole user experience of setup.
