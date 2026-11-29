# Prohibited claims

Claims your content may not make. A draft containing one of these fails the
Brand Score and the whole draft is held until the claim is removed or you
add evidence for it.

Two jobs here:

1. Stop the AI from writing a number, a promise, or a credential you did not
   supply.
2. Stop the account from making a claim it cannot back.

## Format

One claim per line, in this shape:

    claim as it would appear in a draft | why it is prohibited

The pipe separates the claim from the reason. Only the text before the pipe
is checked against a draft, so keep it short and write it the way you would
actually write it. A draft is only caught if it contains the claim verbatim.

Everything still in `{{placeholder}}` form is treated as unset and is not
checked.

## Always prohibited

These are on by default because they are dangerous in any brand's context.
Delete any line you have a genuine, checkable basis for.

- Guaranteed results | we cannot promise an outcome we do not control
- Guaranteed income | same reason, and it reads as a scam to anyone who has bought before
- Risk free | nothing is risk free, and saying it invites the argument you cannot win
- 100% success | a number nobody can evidence
- The best in the world | unfalsifiable and immediately discountable
- Everyone uses | false unless you can name them
- Never fails | absolute claim, always one counterexample away
- Miracle | we do not have those
- Passive income | says the return has no cause, which is a claim about the world
- Limited time | only true if the deadline is real
- Our secret method | invents a moat that is not there

## Brand-specific prohibited claims

Fill these in. These are the ones unique to your situation: a competitor's
name, a number you cannot support, a certification you do not hold, a
result that was one client's and not typical.

- {{claim}} | {{why}}
- {{claim}} | {{why}}
- {{claim}} | {{why}}

## Numbers I may not state

Specific figures that need a source. Add them here so the check catches
them even when they appear without context.

- {{number}} | {{why, or where the real number lives}}

## Credentials I do not hold

Degrees, certifications, awards, titles. Writing one you do not have is
fraud, not marketing.

- {{credential}} | {{...}}

## Health, finance and legal claims

Default on, because these carry legal exposure and they are the ones people
copy from AI drafts without thinking.

- Cure, heal, or treat | we are not a medical provider
- Guaranteed medical result | same reason
- Investment advice | we are not a licensed adviser
- Tax advice | we are not a tax professional
- Legal advice | we are not a lawyer

## How this is enforced

`tools/content_scorer.py` reads this file and marks any draft containing a
listed claim as a FAIL override on the Brand Score. A FAIL means the draft
does not ship until the claim is gone or evidenced.

Claims that are not in this file can still be wrong. The file catches what
you thought of; it does not catch what you did not.
