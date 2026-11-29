# Output receipt

The block every skill prints at the end. Fill every field. A missing field
means the work is not finished.

---

## The format

```
<FORMAT> READY
goal:       one line, the goal from stage one
audience:   who it is for
length:     <for a reel: seconds across N beats at N wpm>
visible:    <for a caption: characters used before the cut>
ask:        one, and the keyword if there is one
hashtags:   <for a caption>
search:     <for a caption: which term is in which line>
score:      N.N overall
weakest:    COMPONENT - what is wrong with it, in one clause
fix:        what to change, concretely
revised:    the revised version of that component only
next:       the single next action
```

## The rules for filling it

- **weakest** names one component and says what is wrong with it. "Hook is
  too long" is a component. "Could be punchier" is not.
- **fix** is an instruction the user can act on without asking a question.
- **revised** is that one component rewritten, not the whole draft. If the
  fix changed the draft's structure, say that instead of pretending it was
  one component.
- **next** is one action, not a list. "Shoot it" or "run /ig-caption" or
  "confirm the number with your client" — one.

## When a FAIL override fires

Report it above the block, in its own section. Do not bury it in the score.

```
BLOCKED
  override:   prohibited-claim
  detail:     "guaranteed results" is on the prohibited list
  what it hit: "I guarantee results in 30 days"
  fix:        replace with a claim you can put your name on, or cut it
```

A FAIL means the draft does not ship. `tools/content_scorer.py` exits
non-zero for exactly this reason, and the exit code is the gate, not the
score.

## When a score was REVIEWED, not COMPUTED

Some dimensions cannot be measured from text alone. Say so rather than
presenting a guess as a measurement.

```
score:      68.4 overall (5 computed, 2 need your judgement)
reviewed:   retention - storytelling, loop
            tell me whether the ending resolves
```
