---
status: accepted
---

# Ask through the harness's question tool when the person is there

- **Decided:** 2026-11-07, by Archan Patkar, recorded in the
  [method-core](../books/method-core/history/2026-11-07-taken-up.md) book
- **Supersedes:** none

## Context

"How we ask for judgment" renders questions as a numbered list. Many harnesses offer a structured
question tool (AskUserQuestion, request-human-input), which shows options and a recommendation
directly. Background agents and CI have no person to ask.

## Decision

A question keeps one shape: context, options side by side, a recommendation, one answer each,
and who gave it. Its channel: the harness's structured question tool, when the harness has one and
the person is present; otherwise the numbered list; never both. The question lives in the book; the
answer goes into the move's history entry. An agent with no person present records the question
and stops that piece. Skills name the capability, never a tool.

## Why

The shape is what makes judgment cheap to give; the channel is a rendering. Recording the answer
in the book keeps it whichever channel carried it.

## Considered options

- **Always the list:** identical everywhere; less interactive.
- **Tool required:** forces harnesses and background agents without one to stop.

## Consequences

- Tool limits shape batches: about four questions a call, two to four options each, free text
  through "Other"; a question with no default carries no recommendation.
- `AGENTS.md`'s "How we ask for judgment" changes: an upgrade shows the new text for the owner.
