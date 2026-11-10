# The fieldbook-archive gaps closed

## Status

- 2026-11-10 12:15
- merged
- Plans: [fieldbook-archive](../plans/fieldbook-archive.md)
- Decided by: not a decision

## What happened

A stream in the shared checkout closed the plan's gaps. §2 step 3 (one date, named, for a book with landed and set-aside plans), a new step 5 (the book's own outbound links rewritten for its new depth), and §3 Verify (those links resolve).

At merge: Its question, what "the last plan's date" means, was answered by the coordinator, who wrote the recommendation: the date the last plan landed or was set aside, which is what the stream wrote. The coordinator also rewrapped G8, left over 100 columns.

## Evidence

- **Commits:** none yet; the owner commits
- **Ran:** the stream's `python3 -I scripts/check.py`; the coordinator's check of every changed
  path against the six allow-lists; the gate after merging
- **Result:** no file outside any allow-list changed, and no gate-checked copy; 7 of 7 checks pass

## Changed

- **Contracts:** `fieldbook-archive`
