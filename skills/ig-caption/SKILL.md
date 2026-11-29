---
name: ig-caption
description: Write the Instagram caption - the line that survives the more-cut, the body, the single ask, the search terms and the hashtags - and lint it before it goes out. Use when the user says "write the caption", "caption this", "what do I put in the description", has a reel or a carousel ready and needs the text, or asks about hashtags.
---

# ig-caption

Two tools live in this repository and they run:

```bash
python3 tools/caption_linter.py caption.txt
python3 tools/caption_linter.py caption.txt --keywords "client proposals,agency pricing"
python3 tools/content_scorer.py caption.txt --type caption --keywords "client proposals"
```

The linter prints the caption the way the feed prints it: the first 125
characters in a box, everything else behind the tap. Read that box before you
read anything else you wrote.

## Before you write

1. Read `shared/brand-memory/voice.md` for the voice, and
   `shared/brand-memory/prohibited-claims.md` for what may not be claimed.
   Captions are where claims usually slip in, because a caption is where
   numbers go.
2. Read `shared/brand-memory/audience.md` for who line one is talking to.
3. If the caption is for a Reel or a carousel, read that post's script first.
   The caption cannot contradict the video.

## First, decide which job this caption has

This is the decision that ruins captions when it is skipped.

**Job A: the video already hooked them.** A Reel carries its own hook in the
first two seconds, spoken and on screen. The caption is not a second hook and
competing with the video is how you lose both. Its job is the ask, the context
that makes the ask make sense, and the words people search.

**Job B: the caption is the content.** A photo, a single image, a carousel
cover that opens a loop. Here line one is the hook and it works exactly like a
Reel hook: concrete, short, and cut off at a cliff rather than mid-clause.

Ask which one you are writing. If the user has a Reel with a strong hook,
write A and say why.

## The shape

```
Line 1      125 characters of visible space. Job A: the ask, plainly.
            Job B: the hook.
            Never a greeting, never a hashtag, never an emoji as the first
            character.
Body        short paragraphs, one line of white space between each. Two to six
            of them. This is where the search terms live.
The ask     one. Comment a keyword, save it, or DM. One.
Hashtags    up to five, on their own line at the bottom, or none.
```

Limit is 2,200 characters and almost nothing needs 2,200. A caption that earns
the tap and then delivers 600 characters beats one that delivers 1,800.

## Hashtags, honestly

Hashtags are not a reach lever any more, and the platform has now said so with
a product change. **Instagram capped hashtags at five per post on 18 December
2025**, down from thirty, telling creators that "using fewer (up to 5) more
targeted hashtags, rather than many generic ones" performs better. Adam
Mosseri had already said in February 2025 that hashtags do not work to increase
reach and are a label, not a distribution lever.

So: up to five, specific, as topic labels. If the user has a block of twenty
saved in their notes app, that block is now dead weight and the linter will
fail it.

`#viral`, `#fyp`, `#explorepage`, `#foryou` describe nothing. Cut them.

The caption mechanics — lengths, limits, the cut point — are in
`shared/guidelines/platform-facts.md`. That file is the canonical copy; this
one is how to use them.

## Search terms matter more than hashtags now

Instagram search reads the caption text. So the phrase the user wants to be
found for goes in the caption as a phrase a human would type, in a sentence
that reads normally. "Client proposals" as words in line three, not
"#clientproposals" in a block at the bottom.

Ask for two or three of those terms, then pass them to the linter:

```bash
python3 tools/caption_linter.py draft.txt --keywords "client proposals,agency pricing"
```

## Rules

- **No link in the caption.** Captions are not clickable. A URL in the body is
  dead text that says "I do not use this platform". Bio or DM.
- **One ask.** Two asks is the same as none. The linter counts them, and it
  counts "comment below" as one ask, not two.
- **The keyword ask needs a keyword people can type.** One word, no spaces, no
  emoji, and say it out loud in the video too. `Comment CONTRACT` works.
  `Comment "the contract guide"` does not. The linter checks this and names
  the keyword it found.
- **Write the first comment separately** if there is a link. Say so in the
  receipt.
- **Emoji as punctuation, not decoration.** The linter flags anything over
  4 per 100 characters.
- **Alt text is worth 20 seconds.** For carousels and photos, write it. It is
  read by screen readers and by Instagram.
- **Never fabricate a number.** If the caption needs one and the user has not
  given it, leave `{{your number}}` and flag it. The scorer will FAIL the
  draft for an unfilled placeholder, and it should.

## The loop

1. Decide Job A or Job B and say which.
2. Draft it.
3. Run `tools/humanizer.py` on it. Captions are short, so slop is louder here
   than anywhere else in the pack.
4. Run `tools/caption_linter.py` with the user's search terms. Fix every FAIL.
   Decide on every WARN out loud rather than silently.
5. Run `tools/content_scorer.py --type caption`. Fix the weakest component it
   names, then re-run.
6. Print the copy-ready block, then the receipt.

```
CAPTION READY
job:        A - the reel carries the hook
visible:    118 of 125 characters used before the cut
ask:        one, comment CONTRACT
hashtags:   3
search:     "client proposals" in line 3, "agency pricing" in line 5
linter:     READY
score:      78.4 overall
weakest:    SHAREABILITY - would somebody send this to one person?
fix:        say who it is for, in the second line
revised:    "If you are a freelancer who has been paid late, this is the
            clause I now put in every contract."
```

Nothing is posted. The user pastes it.

## Files

```
tools/caption_linter.py                  the caption checks
tools/content_scorer.py                  the seven-dimension score
tools/humanizer.py                       the AI-fingerprint pass
shared/guidelines/platform-facts.md      caption lengths, hashtag cap, safe zone
shared/brand-memory/audience.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/voice.md
```
