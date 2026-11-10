# Installed files stamped

## Status

- 2026-11-10 11:53
- merged
- Plans: [stamp-installed-files](../plans/stamp-installed-files.md)
- Decided by: not a decision

## What happened

The core gained a Stamps section: an installed file's first line names its template, the version
and a hash of the file as installed; an `AGENTS.md` section's begin marker carries the same kind
of hash. An upgrade judges each file and section by it, so the bootstrap no longer needs an old
version's text to tell what the repository edited. A file without a stamp counts as edited.

`scripts/stamps.py` stamps, checks and hashes sections, with a shell fallback for each. Its first
version of the section hashing rewrote markers front to back, so every later offset was stale and
the scratch copy came out garbled; it now rewrites from last to first.

## Evidence

- **Commits:** none yet; the owner commits
- **Ran:** `stamps.py` on scratch copies of a template and of `AGENTS.md`: check, stamp, restamp,
  edit; the shell fallbacks beside it; `python3 -I scripts/check.py`
- **Result:**
  - the script's hashes equal the shell's, for a file and for all three sections
  - restamping replaces the stamp; one edited word marks only its section edited; the file is
    otherwise byte-identical
  - 6 of 6 gate checks pass

## Changed

- **Contracts:** bootstrap, archive, decide, manage
