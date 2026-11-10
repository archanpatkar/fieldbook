# Gaps found while writing the contracts

Each stream read its skill whole and reported where the text is unclear, silent or at odds with
itself. None was fixed: a contract describes what has merged. Each gap carries the stream's
recommendation. Fixing any of them is new work, in a book of its own.

## Across the suite

Themes that came up in several skills:

- **What happens when a step fails** is often unstated: archive (verify), bootstrap (verify),
  manage (audit fails), audit (no stop rule at all).
- **Fallbacks run out.** A skill falls back to "the repository's template", but bundles none:
  decide and parallel have no history-entry template; lexicon creates a README without the entry
  format.
- **Folders are assumed, not named:** `<adr>`, `<docs>`, `<lexicon>` have no default in decide and
  lexicon.
- **Who commits** is unstated when the owner reserves commits: manage, parallel.
- **The "Why" pointer** to `fieldbook-bootstrap` names a heading, not a file (archive, audit,
  decide); harmless to G3, since it is reasoning only.
- **The shared G2, the rung,** is not made by archive (it never reads the rung) and does not fit
  bootstrap (climbing is its job).

## fieldbook-archive

1. **The rung:** not read. Recommend saying archiving works at every rung.
2. **The book's own outbound links** break when it moves one level down; no step repoints them.
   Recommend a step, and a check in §3.
3. **An incomplete request** (no book, or no one named) has no stop rule. Recommend that it stops.
4. **A failed §3 check** has no rule. Recommend "fix or undo, and report".
5. **Live documents** are listed loosely. Recommend "every document except history entries and
   ADRs".
6. **"One change"** is not defined next to "without a commit". Recommend defining it.
7. **The archive README's date** has no single value for a book with landed and set-aside plans.
   Recommend the last plan's date.
8. **The asset claims** archiving is described in `how-we-work.md`, unchecked. Recommend checking or
   softening it.
9. **Who asked** is recorded but cannot be verified. Recommend leaving it as is.
10. **The "Why" pointer:** see "Across the suite".

## fieldbook-audit

1. **Findings without a tier:** A3, B4, B5, C2, C4, D2 and unattributed paths. Recommend
   "unlisted findings are For the owner", and A3 Blocking.
2. **Check F against the rung:** F runs when "How we write code" exists, even below rung 3.
   Recommend the rung wins.
3. **Group C spans rungs 2 and 3.** Recommend stating the rung per check.
4. **The lexicon is not in §1's read list,** though group D checks it. Recommend adding it.
5. **Check E with no "How we write docs":** unstated. Recommend "not applicable".
6. **Undefined terms:** "more than one small fix", "the README's Status", where explorations live.
   Recommend a short definition each.
7. **The "Why" pointer:** see "Across the suite".

## fieldbook-bootstrap

1. **Numbering:** settled at merge; shared numbers are fixed in every contract.
2. **The shared G2 does not fit.** Recommend a bootstrap-specific guarantee in the book's Rule 3:
   "writes only the parts of the rungs the person chose; climbs only on request".
3. **"Files only where absent"** (§4) against upgrades and climbs, which change existing files.
   Recommend scoping §4 to a first setup.
4. **How an upgrade tells edited from unedited text** in files without markers. Recommend comparing
   against the old version's text, or treating every unmarked file as edited.
5. **"Every question with a recommendation"** against explorations' "no default". Recommend naming
   the exception in §2.
6. **Questions the survey settled:** answered or not? Recommend confirming them in the step 3 plan.
7. **A failed step 5 check:** unstated. Recommend "report, and fix only through step 3".
8. **Where the code section goes on a rung 3 climb:** "after existing content" against the fixed
   order. Recommend saying which wins.
9. **"Several contexts: stop"** lives only in `adapting.md`. Recommend stating it in §1 or §2.
10. **Same version, files missing:** "nothing to change" may be wrong. Recommend the rerun survey
    check that installed files exist.

## fieldbook-decide

1. **"Tell the owner before writing"** a supersession: wait or not? Recommend "write only once the
   owner agrees".
2. **Where ADRs live:** no default. Recommend `docs/adr/`.
3. **The ADR index line's status** after a supersession: unstated. Recommend it changes in the
   same change.
4. **A retired decision's status wording:** none given. Recommend `superseded by <stem>`.
5. **Who accepts, and in which change:** unstated, and at odds with "one change". Recommend "the
   owner, in its own change, with a history entry".
6. **No history-entry template bundled.** Recommend bundling one, kept identical by the gate.
7. **A decision with no book:** unstated. Recommend opening one with `fieldbook-manage`.
8. **The "Why" pointer:** see "Across the suite".
9. **Small mismatches with its assets:** "Supersedes: none" and "a proposed ADR constrains
   nothing". Recommend stating both in `SKILL.md`.

## fieldbook-lexicon

1. **A created lexicon README has no entry format.** Recommend copying the format into it.
2. **`<docs>` and `<lexicon>` are not defined.** Recommend `docs/lexicon/` unless `AGENTS.md`
   points elsewhere.
3. **A changed meaning settled by an ADR** has no book to record it. Recommend the current work's
   book, or a superseding ADR.
4. **An open question with no book** to hold it. Recommend the current work's book, else ask.
5. **The description against the README:** "naming types, tests …" against "only project terms".
   Recommend "when such a name uses a domain word".
6. **Rung 2 or higher** is implied, not stated. Recommend "rung 2 or higher: proceed".

## fieldbook-manage

1. **"The Status line"** is one of four bullets. Recommend "the last line of Status".
2. **No `how-we-work.md`:** only the rung has a default. Recommend defaults for where books live.
3. **Entry kinds against moves:** "redrawn boundary" has no move; split and join have no kind.
   Recommend aligning them.
4. **"Offer parallel work"** sits under Moves, so every offer would need an entry. Recommend an
   entry only when the owner acts on it.
5. **Local-only books** against "a move without its entry is not done". Recommend that the
   coordinating session writes the entry.
6. **History is never rewritten,** says the README; `SKILL.md` does not. Recommend adding it.
7. **Unstated outcomes:** who commits, a failed audit, how the owner is known, where take-up is
   recorded. Recommend the Status line plus the entry, and that a failed audit stops the merge.

## fieldbook-parallel

1. **This run had no worktrees,** a mode the skill does not have. Recommend a shared-checkout
   variant: disjoint allow-lists, no stream commits, the coordinator reviews, the owner commits.
2. **"The owner commits"** conflicts with the coordinator committing briefs and merges. Recommend
   a line for repositories where the owner reserves commits.
3. **No rung recorded** leaves the verify choice and the gate unset. Recommend asking, or "both"
   when a gate exists.
4. **No history-entry template bundled** for its fallback. Recommend bundling one.
5. **Smaller:** deleting the stream branch after merge; whether one writer per book is a rule;
   nothing enforces an allow-list but the brief and the audit.
6. **This book's duplicate Status line:** fixed at merge.
