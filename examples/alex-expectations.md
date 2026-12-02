# Alex: writing expectations (fictional example)

Alex is an invented writer. Every rule below came from invented feedback, written for this example. Use the shape, not the content: your file will hold your rules, learned from your corrections.

## S001: Cut the word very
**Medium:** global
**Your words:** "I always delete 'very'. It adds nothing. Find a stronger word."
**Source:** 2026-01-10, invented feedback for this example
**Before:** The trail was very steep near the top.
**After:** The trail was steep near the top.
**Patterns:** `\bvery\b`
**Check:** none

## S002: Name a person once, then use a pronoun
**Medium:** global
**Your words:** "You named Maya in every paragraph. Name her once, then say she or her."
**Source:** 2026-01-10, invented feedback for this example
**Before:** Maya packed the bag. Maya checked the map. Maya led the way down.
**After:** Maya packed the bag, checked the map, and led the way down.
**Patterns:** manual
**Check:** none

## S101: Keep tweets under 200 characters
**Medium:** tweet
**Your words:** "My tweets land better short. Keep them under 200 characters, always."
**Source:** 2026-01-11, invented feedback for this example
**Before:** A 240 character tweet that tried to say three things at once.
**After:** One point, said once, in 140 characters.
**Patterns:** manual
**Check:** length:200

## S102: Use at most one hashtag in a tweet
**Medium:** tweet
**Your words:** "One hashtag helps people find it. Three looks like an ad."
**Source:** 2026-01-11, invented feedback for this example
**Before:** Sunrise over the lake today. #hiking #nature #trails #morning
**After:** Sunrise over the lake today. #hiking
**Patterns:** `(#[A-Za-z0-9_]+\b[^#\n]*#[A-Za-z0-9_]+)`
**Check:** none

## S103: Do not open a tweet with So
**Medium:** tweet
**Your words:** "Starting with 'So' sounds like I am mid-argument. Just say the thing."
**Source:** 2026-01-12, invented feedback for this example
**Before:** So, the bridge walkway reopens on Friday.
**After:** The bridge walkway reopens on Friday.
**Patterns:** `^So\b`
**Check:** none

## S201: Open an article with a question
**Medium:** article
**Your words:** "For articles, open with a question a reader would actually ask. It pulls them in."
**Source:** 2026-01-12, invented feedback for this example
**Before:** This article is about packing light for winter hikes.
**After:** What do you actually need in your pack when the trail turns to ice?
**Patterns:** manual
**Check:** none

## S202: Never use the word delve
**Medium:** article
**Your words:** "I would never write 'delve'. Say 'look at' like a person."
**Source:** 2026-01-13, invented feedback for this example
**Before:** Let us delve into the history of the trail.
**After:** Let us look at the history of the trail.
**Patterns:** `\bdelve\b`
**Check:** none

## S203: Do not open an article with In today's world
**Medium:** article
**Your words:** "That opening says nothing. Start with the question, per my other rule."
**Source:** 2026-01-13, invented feedback for this example
**Before:** In today's world, hiking is more popular than ever.
**After:** Why are the trailheads full by 8 a.m. on a Saturday?
**Patterns:** `^In today's world`
**Check:** none

## S301: Cut filler words from speeches
**Medium:** speech
**Your words:** "When I read my talk aloud, every 'um' makes me sound unsure. Take them all out."
**Source:** 2026-01-14, invented feedback for this example
**Before:** Um, welcome, and, uh, thanks for coming tonight.
**After:** Welcome, and thanks for coming tonight.
**Patterns:** `\bum\b` | `\buh\b`
**Check:** none

## S302: Keep spoken sentences under 25 words
**Medium:** speech
**Your words:** "Long sentences die on stage. If I cannot say it in one breath, split it."
**Source:** 2026-01-14, invented feedback for this example
**Before:** One 40 word sentence that the audience had to hold in memory to the end.
**After:** Two short sentences, each said in one breath.
**Patterns:** manual
**Check:** sentence_words:25
