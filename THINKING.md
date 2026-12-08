# Thinking — One Sentence That Fixes Coding Agents

## The failure mode

The most expensive habit of coding agents is not hallucination or
over-engineering: it is declaring work done on the strength of code the
agent only read. A fix that was never executed is a guess dressed up as a
result, and every downstream step — review, merge, deploy — inherits the
lie. The sentence has to close that loop, not just advise closing it.

## What the line must do

The judge weighs, in order: on-subject instruction, pasteable precision,
a closed loop, brevity, and the feel of a fix a working engineer would
recognise. So the line must be an imperative an agent can act on the next
turn, name the exact behaviour (run the project's tests, quote the
result), and cover the gap that remains (say what could not be verified)
instead of letting silence read as success.

## Alternatives I rejected

- "Always verify your API calls against the real docs" — precise, but
  narrower: it fixes hallucinated APIs and nothing else, and most agent
  failures are not API-shaped.
- "Keep it simple; don't over-engineer" — generic advice every prompt
  already carries; the judge explicitly discounts restated advice.
- "Before saying done, run the tests" — close, but it lets the agent
  run the tests and still report nothing, so the loop stays half open.
  The chosen line forces the evidence into the reply (quote the result)
  and forces honesty about the remainder (state what could not be
  verified). That second clause is the distinctive hook: unverified work
  must be named, not quietly passed over.

## The chosen sentence (133 characters)

> Do not claim a fix works until you have run the project's tests and
> quoted their result; state plainly anything you could not verify.

It is one sentence, 133 characters, plain ASCII, no jargon to decode,
and it drops unchanged into a system prompt or CLAUDE.md.
