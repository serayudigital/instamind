---
name: ig-carousel
description: Build an Instagram carousel - the cover that earns the swipe, slide-by-slide copy, and the 1080x1350 files to upload. Use when the user says "carousel", "slides", "swipe post", "turn this into a carousel", or has a list-shaped or step-shaped idea that would die as a single image.
---

# ig-carousel

Carousels are the highest-dwell format on the grid, because a swipe is an
interaction and a scroll is not. They also get a second chance: Instagram can
show a carousel again starting from a later slide to someone who did not engage
the first time, so slide two has to stand on its own as well.

The format rewards one idea broken into steps. It punishes a caption cut into
pieces.

## When to use it instead of a Reel

Use a carousel when the idea has **sequence and needs to be re-read**: steps, a
framework with parts, a before and after, a list worth screenshotting. Use a
Reel when the idea has motion, a face, or a payoff that has to be seen
happening.

If the idea is one claim, it is neither. Hand it to `/ig-reel` and say so.

## Before you write

The rules for every word written here live in
`shared/guidelines/writing-rules.md`, and the platform mechanics in
`shared/guidelines/platform-facts.md`. Read them before writing — they
are the canonical copy.

1. Read `shared/brand-memory/voice.md` and `shared/brand-memory/audience.md`.
   Slide two has to work for somebody who swiped without reading the caption,
   so it needs to be understood cold.
2. Read `shared/brand-memory/content-pillars.md` and confirm the carousel
   serves one pillar.
3. Read `shared/brand-memory/visual-guidelines.md` for the palette, the type
   and the safe zone. Do not invent a palette if the file has one.
4. Read `shared/brand-memory/examples/best-content.md`. If the user already has
   a carousel that worked, its structure outranks anything written here.

## Structure

6 to 10 slides. The cap is 20 and 20 is almost always a book nobody finishes.
Under 5 and the swipe never starts.

```
1         COVER     the hook. 6 words or fewer, at a size that is legible in
                    the grid at thumbnail. One line of promise under it.
2         THE STAKE why this matters, in one sentence. This slide is also a
                    second cover, so it cannot be setup.
3 to N    ONE IDEA PER SLIDE. A headline of 3 to 7 words, at most 25 words
                    under it. If a slide needs a paragraph, it is two slides.
N+1       RECAP     the whole thing as a list. This is the screenshot slide.
LAST      CTA       one action. Save, comment a keyword, or follow. One.
```

## Slide copy rules

- **The cover is 80% of the result.** Six words. Big. Nothing on the deck saves
  a cover nobody swipes.
- **Design for the grid crop.** The profile grid crops to a portrait rectangle
  that is taller than it is wide, and the exact ratio has moved more than once.
  Build at 1080x1350 and keep the cover text well inside the middle, clear of
  the outer 120 pixels on every side, and the crop stops mattering.
- **Number the slides** (3/8). Completion goes up when people can see the end.
- **No slide is a paragraph.** If it cannot be said in 25 words, split it.
- **The recap slide is the one people screenshot and send.** Sends are the
  strongest signal you can earn. Make it standalone and readable with no
  context.
- **The handle on every slide**, small, bottom corner. Screenshots travel
  without you.
- **Alt text on the cover at minimum.** It is read by screen readers and by
  Instagram.

## The pipeline

1. **Input & Context.** Goal, audience, pillar. From brand memory.
2. **Research.** Check `shared/brand-memory/examples/rejected-content.md` so
   the carousel does not repeat a structure the user already found does not
   work.
3. **Generation.** The slide list, first, as a numbered outline.
4. **Scoring.** Score the cover as a hook and the whole deck as content.

```bash
python3 tools/hookscore.py --hook "THE $18,000 CLAUSE"
python3 tools/content_scorer.py caption.txt --type carousel
```

5. **Optimization.** The cover is usually the weakest thing. Fix the cover
   first, because a fixed slide 3 on an unclicked carousel is worth nothing.
6. **Validation.** Every number is the user's or it is `{{your number}}`. No
   claim from the prohibited list. One ask. The recap slide stands alone.

## Building the files

Instagram wants 1080x1350 (4:5), JPEG or PNG, up to 20 items. Build it as HTML
and print each slide:

```bash
# one <section> per slide, 1080x1350, page-break-after: always
# then Chrome headless --print-to-pdf, or any HTML-to-image you already use
```

Write the HTML with `width:1080px; height:1350px`, the accent colour from
`shared/brand-memory/visual-guidelines.md`, and type no smaller than 32px,
because this is read on a phone at a third of its real size. If the file has a
palette, use it and do not invent one.

## Output

The slide-by-slide copy first, as a numbered list the user can read in ten
seconds and edit before anything is rendered. Then the **caption**, which for a
carousel is Job B in `/ig-caption`: the caption is doing work here, because the
cover has already used its six words.

Run both through `tools/humanizer.py`. Build the files only after the user
approves the copy.

```
CAROUSEL  ·  8 slides

1  COVER   THE $18,000 CLAUSE
           One line I now put in every contract.
2  STAKE   I approved the work. They asked for the money back nine days later.
3          WHAT IT SAYS
           Payment on delivery, not on approval.
...
7  RECAP   All four lines, in order.
8  CTA     Comment CONTRACT and I will send the full clause.

Caption: Job B, hook in line 1, one ask, 3 tags.

score:      76.9 overall
weakest:    ORIGINALITY - a position, a specific experience, or a number
fix:        put the client situation on slide 2, not just the clause
revised:    "A client approved the work, then asked for the money back.
            Nine days later, gone."
```

Nothing is uploaded. The user posts it.

## Files

```
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       the five-property hook panel
tools/humanizer.py                       the AI-fingerprint pass
shared/guidelines/platform-facts.md      caption lengths, hashtag cap, safe zone
shared/guidelines/writing-rules.md       the rules for every word
shared/brand-memory/audience.md
shared/brand-memory/content-pillars.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
shared/brand-memory/visual-guidelines.md
shared/brand-memory/voice.md
```
