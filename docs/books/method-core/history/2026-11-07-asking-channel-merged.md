# Asking through the harness

## Status

- 2026-11-07 05:30
- merged
- Plans: [asking-channel](../plans/asking-channel.md)
- Decided by: not a decision

## What happened

"How we ask for judgment" now names the channel: the harness's structured question tool when the
owner is present, the numbered list otherwise, never both; nobody present, the question is
recorded and that piece stops. A new heuristic records the answer in the history entry of the move
it decides, from a person, never from another agent's report. The bootstrap asks its own questions
this way, in the batches the tool allows; a stream's brief says it never asks through a tool.

This book's own decisions were asked this way: the lexicon terms, and the design choices before.

## Evidence

- **Commits:** none yet; the owner commits
- **Ran:** `python3 -I scripts/check.py`
- **Result:** 4 of 4 pass

## Changed

- **Contracts:** bootstrap, parallel
