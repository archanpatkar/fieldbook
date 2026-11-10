---
name: fieldbook-bootstrap
description: Set up the Fieldbook method in this repository (AGENTS.md and the docs) rung by rung, teaching each choice as it asks; climb to a higher rung, or bring an earlier setup up to date. Use only when the user asks to bootstrap, set up or climb Fieldbook.
metadata:
  suite: fieldbook
  version: "0.5.1"
---

# Bootstrap

Set up the method in the current repository: `AGENTS.md` and the docs; the skills are already
here. It is also a lesson: the person should finish understanding what each part is for and what
each choice changes. **The repository holds the rules:** a file it already has is kept; this
skill's `assets/` fill only what is missing, `{{placeholders}}` filled from the answers.

**Why:** a repository that teaches every reader is worth more than an agent trained in one
session; and asking for everything at once overloads people, who then externalize poorly. So the
bootstrap teaches before it asks, recommends every answer, and climbs in rungs.
More: [`references/why.md`](references/why.md).

**Shared rules:** [`references/core.md`](references/core.md): the moves, roles, settings, the docs
root, the rung table, how to ask, and the shared guarantees G1–G4. Where this skill names one of
them, it means what the core says.

- `assets/AGENTS-sections.md` and `assets/code-profile.md`: the `AGENTS.md` sections, with which
  rung each part belongs to.
- `assets/docs/`: the docs tree as installed under the docs root, with the adoption book.
- `references/teaching.md`: the lessons and questions, rung by rung.
- `references/method.md`: the method on one page, for when the person asks what Fieldbook is.
- `references/core.md`: the shared rules every skill carries a copy of; this one is canonical.

## 1. Survey

Read; write nothing.

- **Agents files:** `AGENTS.md`, `CLAUDE.md` (a symlink?), any `<!-- fieldbook:begin … -->`
  markers and their versions; the rung in `how-we-work.md`'s "Our choices".
- **Installed files:** each file the bootstrap installs, present or missing, and its stamp state
  (core: Stamps); the skills' `references/core.md` copies, identical or which one differs.
- **Documents:** the docs root; ADR folders and how they are named; a terms file; design docs,
  RFCs, specs; contracts or reference docs; notes or research folders; what `.gitignore` hides.
- **Code:** languages, layout, and the command the repository already uses to build and test.

**Done when** each item has a finding, "none" included. Markers found: go to **Rerun** below.

**Several contexts** (two lexicons, or two ADR folders): the method holds one per repository.
Report it; the migration of the rung that covers them stops for the owner's decision, and the rest
of the bootstrap goes on ([`references/adapting.md`](references/adapting.md)).

## 2. Teach and ask, rung by rung

Follow [`references/teaching.md`](references/teaching.md):

1. **The ladder:** teach it, recommend a starting rung from the survey, and let the person choose.
2. **Each rung, from the lowest not yet set up:** give its lessons with their examples, then ask
   its questions, each with a recommended answer drawn from the survey.
   - **Rung 1:** docs root; the owners; who commits (`committer`); where books live (with the
     code, default; a notes repository; local only); `AGENTS.md`'s How we work, How we ask for
     judgment and How we write docs, each on unless declined.
   - **Rung 2:** explorations committed or local: no default, explain both and ask.
   - **Rung 3:** the code profile (on unless declined) and its language questions; one writer per
     book (a recommendation); the coordinator of parallel streams; verifying before, after or both
     around merges (default both); the gate command.
   - **Every rung:** existing documents of the kinds it covers: migrate now, later as a plan
     (default), or leave ([`references/adapting.md`](references/adapting.md)).
3. **After each rung:** stop, or climb to the next now. Recommend stopping after the starting rung.

Ask only what the survey could not settle; still teach what the person has not seen. What the
survey settled is not asked here: it goes into the step 3 plan as a finding, and is confirmed
there. Ask as "How we ask for judgment" says (core: Asking): each question with its
recommendation (a question with no default, such as explorations, has none); through the
harness's question tool when there is one, in the batches it allows, a rung's questions split as
needed; otherwise numbered, so the person can answer in one line. **Done when** every question
asked, of every rung climbed, has the person's answer. A recommendation is never an answer, nor is
a finding until step 3 confirms it.

## 3. Show the plan

List every change, grouped: **create**, **insert between markers**, **append to `.gitignore`**,
**leave, reported**. Show the diff for anything that exists and differs. Before the list, the
**settled by the survey** findings that stand for answers (step 2), each with what it sets.

**Done when** the person confirms the list and the settled findings; a finding the person
corrects becomes an answer. Changes to the list come back through this step.

## 4. Write

Exactly the confirmed list, for the rungs climbed: the core's rung table decides which parts each
rung writes. On a first setup, files only where absent; every installed file is stamped (core:
Stamps), and each `AGENTS.md` section's begin marker carries the hash of its text the same way:
`<!-- fieldbook:begin <section> v<version> sha:<hash> -->`. Committing is left to the person.

- **`AGENTS.md`:** each chosen section between `<!-- fieldbook:begin <section> v<version> -->` and
  `<!-- fieldbook:end <section> -->`, with only the parts of the rungs climbed. Fieldbook's
  sections come after the repository's own text, among themselves in the fixed order of
  `assets/AGENTS-sections.md`; a section added on a climb goes into its place in that order, not
  last. Text outside markers stays as it is. A declined universal section (How we work, How we
  ask for judgment) goes into `how-we-work.md` instead, so the rule exists once.
- **`how-we-work.md`** records every answer as a named setting (core: Settings), the `rung`
  reached among them; a setting of a rung not climbed reads "not yet".
- **The docs:** rung 1 the books index, templates and archive README; rung 2 the lexicon with its
  method terms, the ADR and explorations READMEs; rung 3 the contracts README and template. The
  docs README lists what is there.
- **The adoption book** `<docs>/books/how-we-work/`: its README and `history/<date>-proposed.md`
  with the answers by rung, and its line under **Proposed** in the books index. Migrations chosen
  as "later" become its plans, each with Touches.

## 5. Verify

- Every confirmed change is on disk, nothing else changed.
- Every relative link in the written files resolves.
- A second survey finds the markers at this version, the rung recorded, and nothing to change.

Report what was written, what was left and why, the rung reached and what the next one adds, and
the adoption book's open questions. If a check fails, report it and what was written; fix it only
through step 3 (G4).

## Rerun

With markers present:

- **Climbing:** the person asks for a higher rung. Teach and ask only that rung's lessons and
  questions (step 2), then plan, write and verify its parts as above, and update the rung.
- **Same version, no climb:** "nothing to change"; write nothing. Offer the next rung once. An
  installed file the survey finds missing is not "nothing": reinstall it, through step 3.
- **Older version:** per installed file by its stamp, per `AGENTS.md` section by its marker's hash
  (core: Stamps): unedited text takes the new text as a diff, stamped again; edited text, and any
  with no stamp or hash (installed before 0.5.0), is kept, with the new text shown beside it for
  the person to merge. A setup
  with no rung recorded is at rung 3: record it. Choices written as prose bullets, before settings
  existed, are rewritten as settings, the old text shown beside them; a setting never asked
  (`committer`, `coordinator`) is asked now.
- **A changed rule of how we work** (not wording): draft an ADR `proposed` for the owner,
  "we follow Fieldbook <version>: <the change>". At rung 1, with no ADRs yet, a history entry of
  the adoption book instead.
- After writing, one history entry in the adoption book naming the versions, the rung, and what was
  applied.
