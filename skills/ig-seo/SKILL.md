---
name: ig-seo
description: Make a post findable in Instagram search - pick the two or three phrases the audience actually types, place each one where Instagram indexes it (caption text, name field, bio line, alt text, hashtags, audio name, first comment), and lint the caption for the terms. Use when the user asks "how do I get found on Instagram", "what keywords should I use", "Instagram SEO", "make this post searchable", "why does nobody find my posts", or asks what phrase they should be found for.
---

# ig-seo

Instagram search reads words. The lever used to be a hashtag, and that lever is
gone. The lever now is a phrase, written in a sentence a human would type, in
the places Instagram actually indexes. This skill picks that phrase and puts
it where a search can reach it.

```bash
python3 tools/caption_linter.py draft.txt --keywords "client proposals,agency pricing"
python3 tools/content_scorer.py draft.txt --type caption --keywords "client proposals,agency pricing"
```

## Before you write

1. Read `shared/brand-memory/audience.md`. "The vocabulary they use" and
   "Questions they ask" are the raw material for target terms. If they are
   still `{{placeholders}}`, ask for the five questions their DMs and comments
   repeat most and write them in.
2. Read `shared/brand-memory/competitors.md`. A competitor caption that
   already ranks for the thing you want is the strongest evidence of a phrase.
   Borrow the phrasing, not the post.
3. Read `shared/knowledge/profile_rubric.json` if the plan touches the name
   field or the bio. Those two fields carry 12 points each.
4. Read `shared/guidelines/writing-rules.md` and
   `shared/guidelines/platform-facts.md`. They are the canonical copy of the
   rules and the mechanics - the 30-character name field, the 125-character
   visible window, the five-hashtag cap. A skill disagreeing is wrong.
5. If the user wants terms for a draft, read that draft first.

## The pipeline

**1. Input & Context.** The post or post idea, and the audience it serves,
both from brand memory.
**2. Research.** Collect, do not scrape. Terms come from the questions people
ask in DMs and comments, the words the audience uses for the problem, the
search terms in `shared/brand-memory/audience.md`, and ranking competitors.
**3. Generation.** Write the search plan: two or three terms, and where each goes.
**4. Scoring.** Run the linter with the terms, then the scorer. The
`SEARCH TERMS` line is the receipt: `PASS` means every term is in the
caption, `WARN` means some are present and one is missing, `FAIL` means none
is, and the verdict is `FIX`.
**5. Optimization.** Fix what the linter names. A missing term goes in a
sentence, not appended to the end.
**6. Validation.** The term appears once, in a sentence that reads normally.
One ask. No prohibited claim.
**7. Final Output.** The plan, the revised caption, the linter result.

## Choosing the terms

The terms come from the audience, not from a keyword tool. There is no
Instagram search volume and no tool that has it, so terms are estimated from
the audience's own words.

**The test: would a person type this?** "Client proposals" yes, they are the
words for the problem. "How to write a client proposal" yes, it is a question
someone asks. "Proposal optimization framework" no, nobody types that.
"Agency pricing" only if that is how the audience says it. Match the plural
the audience uses - the check is a literal string match.

**Two or three terms per post.** More than that and none of them is the one
the post is about. A post about client proposals carries "client proposals";
a post about pricing is a different post.

**Where the audience's words differ from yours.** The words for the problem
are rarely the words for the solution. An account selling "client proposals"
to designers may be searched for "how to charge for design work". Target the
one the audience types.

## Where the words have to go

Instagram indexes some text and ignores other text. A term in the wrong place
is the same as no term at all.

| field | indexed | what goes there |
| --- | --- | --- |
| caption text | yes | the phrase, as prose, in a sentence |
| name field | yes | 30 characters, the bold line, carries one term |
| bio first line | yes | one line of visible space, carries one term |
| alt text | yes | describes what the post actually shows |
| hashtags | yes | up to five, as topic labels, not as a block |
| audio name | yes | the name of the track, a searchable string |
| first comment | yes | the phrase the caption could not carry |
| **spoken audio** | **no** | — |
| **on-screen text** | **no** | — |

**The last two are the important ones.** Instagram does not transcribe your
spoken hook for search, and on-screen text is not indexed either. A term that
only appears in the video is a term nobody can find you by. If a Reel's whole
idea depends on a phrase, that phrase also has to be in the caption, the name
field or the bio. Someone puts their best phrase on screen and expects to be
found by it, and is not.

**The name field.** 30 characters, one visible line, the bold name under the
photo, not the handle. `Dana Ruiz | Proposal templates` carries a term;
`Dana Ruiz` alone wastes the field. The rubric gives it 12 of 100 points and
calls a name-only field the standard failure. **The bio first line** carries a
term in the words a stranger would use - "Client proposals done in 20 minutes
a week" - not a job title and not three nouns and a coffee emoji. The rubric
gives it 12 points and calls keyword soup the standard failure. The name
field, the bio line and the pinned three are worth more than the photo.

**Hashtags.** Still indexed, capped at five per post since 18 December 2025.
Topic labels that describe the post to a stranger. `#viral` and `#fyp`
describe nothing, and never substitute for the phrase.

**Audio name.** Name original audio for the thing it says: "Original audio -
agency pricing questions". The audio name is a searchable string. **First
comment.** Comments are indexed, and the first comment is where a link usually
goes because caption bodies are not clickable. Put the phrase here when the
caption could not carry it.

**Placement in the caption.** The phrase appears once, in a sentence that
reads normally. Instagram reads the caption as text, and a phrase that reads
like a human wrote it is also a phrase a human would type. Line one if the
caption is the content (Job B in `/ig-caption`); line three, in the first
body paragraph, if the Reel already carries the hook (Job A); the last line, before the ask. Never a keyword block at the bottom.

## Worked example

Same idea, same account, same offer. The unfindable version:

```
New template drop. The proposal process just got a whole lot easier.
#smallbusiness #entrepreneur #fyp #viral #business
```

Nobody can find this post: the words a buyer would type - "client proposals" -
appear nowhere in it. Five generic tags stand in for them. The findable version:

```
Writing client proposals used to take 2 hours a week.
The template I now use starts with agency pricing already built in, so it
takes 20 minutes.
Comment PROPOSAL and I will send it.
#clientproposals #freelancelife #agencypricing
```

Two terms, each in a sentence that reads on its own. "Client proposals" is
what the audience calls the problem; "agency pricing" is how they ask money.
Note the plural: a caption saying "client proposal" does not carry the term
the linter looks for.

## What is not a fact

Say these out loud when a user asks, because they get sold wrong everywhere.

- **No keyword tool has Instagram search volume.** A number claiming one is a
  guess.
- **Posting time has no reliable effect on search.** Nobody outside
  Instagram has published an hour.
- **Hashtags do not increase reach.** The platform said so and capped them at
  five per post on 18 December 2025.
- **Nobody knows the ranking function.** Both a caption term and an alt-text
  term are indexed; which one is weighted higher is not public.
- **Findability is not being shown.** How wide search opens is not knowable.

So: make the words findable, then say plainly that this makes the post
*findable*, not that it will be seen, rank or bring traffic.

## Output

```
SEARCH PLAN
goal:       be found for "client proposals" and "agency pricing"
terms:      "client proposals", "agency pricing"
source:     2 questions from DMs, 1 phrase from a competitor caption
test:       both would be typed; "proposal optimization framework" would not

PLACEMENT
caption     line 3, first body paragraph, one sentence
name field  "Before The Deadline | Client Proposals"  (30 chars)
bio line 1  "Client proposals done in 20 minutes a week"
alt text    "A proposal template open on a laptop, pricing table visible"
hashtags    #clientproposals #freelancelife #agencypricing  (3)
first comm  link only - the caption carried the phrase
not indexed spoken audio, on-screen text - phrase is in the caption

REVISED CAPTION
Writing client proposals used to take 2 hours a week.
The template I now use starts with agency pricing already built in, so it
takes 20 minutes.
Comment PROPOSAL and I will send it.
#clientproposals #freelancelife #agencypricing

LINTER
SEARCH TERMS  PASS  2/2 present, 2 in the visible window
VERDICT       READY

NEXT
set the name field, then post
```

The linter result is part of the answer. If it is `FAIL`, fix and re-run.

## What this skill does not do

- It does not promise rankings, traffic, views or growth. It puts the words
  where a search can reach them, and says so.
- It does not know search volume, because no such number is knowable from
  outside Instagram. It does not estimate one.
- It does not scrape, automate, or log into anything. Terms come from what the
  user collects.
- It does not write the post or post it. It places terms in a draft that
  exists, then hands the plan to `/ig-caption` and `/ig-profile`.

## Files

```
tools/caption_linter.py                  the caption checks
tools/content_scorer.py                  the seven-dimension score
intelligence/scoring/dimensions.json     the scoring spec, editable
intelligence/seo/seo-rules.json          where the searchable words go
shared/guidelines/platform-facts.md      caption lengths, hashtag cap, safe zone
shared/guidelines/writing-rules.md       the rules for every word
shared/knowledge/profile_rubric.json     the profile checks
shared/templates/output-receipt.md       the block to print
shared/brand-memory/audience.md
shared/brand-memory/competitors.md
```
