# `fieldbook-bootstrap`

What [`skills/fieldbook-bootstrap/`](../../skills/fieldbook-bootstrap/SKILL.md) guarantees as
merged: it sets up the method in a repository, `AGENTS.md` and the docs, rung
by rung, teaching each choice as it asks, and climbs or upgrades an earlier setup. Book:
[skill-contracts](../books/skill-contracts/). ADRs: none.

Shared rules: the skill's [core](../../skills/fieldbook-bootstrap/references/core.md), identical in
every skill. Its terms, moves, roles and settings are the ones this contract uses.

## The model

- **Invocation:** user only. Its description says "Use only when the user asks to bootstrap, set up
  or climb Fieldbook".
- **The steps:** 1 Survey, 2 Teach and ask, 3 Show the plan, 4 Write, 5 Verify; a **Rerun** path
  replaces the first setup when markers are found.
- **Rungs:** three, each useful alone; the person chooses where to start and whether to climb.
  - **Rung 1:** books and their history; how we work; how we ask for judgment.
  - **Rung 2:** the lexicon, decisions (ADRs), explorations.
  - **Rung 3:** contracts, the code profile, parallel streams.
  - The rung reached is recorded in `<docs>/how-we-work.md`, under "Our choices".
- **Markers:** each `AGENTS.md` section it writes sits between
  `<!-- fieldbook:begin <section> v<version> -->` and `<!-- fieldbook:end <section> -->`. The
  sections are `how-we-work`, `how-we-write-code`, `how-we-write-docs` and `asking-judgment`
  ([`AGENTS-sections.md`](../../skills/fieldbook-bootstrap/assets/AGENTS-sections.md)). The version
  in the marker is what a rerun compares against.
- **The adoption book:** `<docs>/books/how-we-work/`, the repository's first book. It records the
  answers by rung in a `proposed` history entry, holds migrations chosen as "later" as plans, and
  takes one history entry per climb or upgrade.
- **Example:** a shop repository with only `CLAUDE.md` and an `adr/` folder. The survey recommends
  rung 2; the person picks rung 1 and stops. The skill shows its list, the person confirms, and it
  writes the three rung 1 sections between markers, `docs/how-we-work.md` with "Explorations are:
  not yet: rung 2", and the adoption book. A later "climb Fieldbook" teaches and asks only rung 2.

## Guarantees

The shared G1–G4 hold, as the core states them; the skill's own guarantees are G5 onward.

- **G1 The repository holds the rules:** the skill reads the repository's own documents first,
  and uses its bundled assets only where the repository has none.
  (SKILL.md, opening: "a file it already has is kept; this skill's `assets/` fill only what is
  missing"; §1 Survey; §4 Write: "files only where absent")
- **G2 The rung:** the skill reads the `rung` setting and applies only what the core's rung table
  allows for it.
  - It writes only the parts the rung table gives each rung climbed; climbing changes the `rung`
    setting only when the person chooses it (SKILL.md, §2 item 3; §4 Write).
- **G3 Self-contained:** every file the skill needs is in its own folder; where it hands off to
  another skill, it still works alone and says what to do without it.
  (SKILL.md, opening list: `assets/`, `references/`; it names no other skill and hands off to
  none)
- **G4 Stop and report:** when a move's requirement fails, or a step cannot finish, the skill
  stops, leaves what it wrote consistent, and reports what failed and what is left to whoever
  asked.
  - A failed verify check is reported with what was written, and fixed only through step 3
    (SKILL.md, §5 Verify).
- **G5 The survey writes nothing.** Step 1 only reads: agents files and markers, the rung, the
  documents, the code and its build and test command; every item gets a finding, "none" included.
  (SKILL.md, §1 Survey)
- **G6 Teaches before it asks.** Each rung's lessons come before its questions; what the survey
  settled is not asked, but is still taught if the person has not seen it.
  (SKILL.md, §2; [`teaching.md`](../../skills/fieldbook-bootstrap/references/teaching.md))
- **G7 A recommendation is never an answer.** Questions follow "How we ask for judgment", each
  with a recommended answer drawn from the survey (explorations: none, both explained), through
  the harness's question tool when there is one, otherwise numbered. Step 2 is done only when
  every question asked, of every rung climbed, has the person's answer; a survey finding stands
  for an answer only once step 3 confirms it (G24). (SKILL.md, §2)
- **G8 The person chooses the rung.** The skill recommends a starting rung and, after each rung,
  asks to stop or climb, recommending stopping after the starting rung. It writes only the parts
  of the rungs climbed. (SKILL.md, §2 items 1 and 3; §4 Write)
- **G9 Nothing is written before confirmation.** Step 3 lists every change, grouped as create,
  insert between markers, append to `.gitignore`, and leave (reported), with the diff for anything
  that exists and differs, and before it the findings settled by the survey (G24). Any change to
  the list comes back through step 3.
  (SKILL.md, §3 Show the plan)
- **G10 Writes exactly the confirmed list.** No file is created where one exists, and committing is
  left to the person. (SKILL.md, §4 Write; §5 Verify: "nothing else changed")
- **G11 Text outside markers stays as it is.** Sections go between versioned markers, after the
  repository's own text in `AGENTS.md`, in their fixed order (G25). The skill lists rules in the
  existing text that overlap or contradict its sections, for the owner, and rewrites none.
  (SKILL.md, §4 Write; [`adapting.md`](../../skills/fieldbook-bootstrap/references/adapting.md),
  "Agents files")
- **G12 A declined universal section is kept elsewhere.** A declined How we work or How we ask
  for judgment section goes into `how-we-work.md`, so the rule exists once. A declined How we
  write docs or code profile is left out. (SKILL.md, §4 Write; AGENTS-sections.md, its table)
- **G13 Every answer is a named setting.** `how-we-work.md` records every answer as a setting
  with its key, the `rung` among them; a setting of a rung not climbed reads "not yet". Rung 1
  asks the owners and who commits; rung 3 the coordinator (SKILL.md, §2 and §4 Write).
- **G14 The adoption book is written.** Its README, a `history/<date>-proposed.md` entry with the
  answers by rung, and its line under Proposed in the books index. Migrations chosen as "later"
  become its plans, each with Touches. (SKILL.md, §4 Write)
- **G15 Existing documents move only by choice.** For each kind a rung covers, the person
  chooses migrate now, later as a plan (the default), or leave.
  (SKILL.md, §2 "Every rung"; adapting.md)
- **G16 Verified and reported.** After writing, the skill checks that every confirmed change is
  on disk and nothing else changed, that every relative link in the written files resolves, and
  that a second survey finds the markers at this version, the rung recorded and nothing to
  change. It reports what was written, what was left and why, the rung reached, what the next
  adds, and the adoption book's open questions. (SKILL.md, §5 Verify)
- **G17 A rerun at the same version writes nothing.** With markers at the skill's version and no
  climb asked, it reports "nothing to change" and offers the next rung once.
  (SKILL.md, Rerun)
- **G18 A climb covers only the new rung.** It teaches and asks only that rung's lessons and
  questions, then plans, writes and verifies its parts as in steps 3 to 5, and updates the rung.
  (SKILL.md, Rerun, "Climbing")
- **G19 An upgrade keeps the repository's edits.** With markers of an older version, each
  installed file is judged by its stamp and each `AGENTS.md` section by its marker's hash: unedited
  text takes the new text as a diff, stamped again; edited text, and text with no stamp or hash
  (installed before 0.5.0), is kept, with the new text shown beside it for the person to merge. A
  setup with no rung recorded is taken as rung 3, and that is recorded. (SKILL.md, Rerun, "Older
  version")
  - Choices written as prose bullets, before settings existed, are rewritten as settings with the
    old text beside them; a setting never asked is asked (SKILL.md, Rerun, "Older version").
- **G20 A changed rule is proposed, not imposed.** A changed rule of how we work (not wording)
  becomes a drafted ADR, `proposed`, for the owner: "we follow Fieldbook" with the version and
  the change. At rung 1 with no ADRs, it is a history entry of the adoption book instead.
  (SKILL.md, Rerun)
- **G21 Each rerun that writes is recorded.** One history entry in the adoption book names the
  versions, the rung and what was applied. (SKILL.md, Rerun, last bullet)
- **G22 Installs are stamped:** on a first setup it writes files only where absent; each installed
  file starts with a stamp, and each `AGENTS.md` section's begin marker carries its hash (SKILL.md,
  §4 Write; core: Stamps).
- **G23 The survey sees what is installed:** each installed file present or missing, its stamp
  state, and whether the skills' `references/core.md` copies are identical; a missing file is
  reinstalled through step 3, even at the same version (SKILL.md, §1 Survey; Rerun).

- **G24 What the survey settled is confirmed, not assumed.** A question the survey settled is
  not asked in step 2; it is listed in the step 3 plan as a finding, with what it sets, and the
  person confirms it with the list. A finding the person corrects becomes an answer.
  (SKILL.md, §2; §3 Show the plan)
- **G25 Sections keep their fixed order.** Fieldbook's `AGENTS.md` sections come after the
  repository's own text, and among themselves in the order of `AGENTS-sections.md`; a section
  added on a climb goes into its place in that order, not last. (SKILL.md, §4 Write, "`AGENTS.md`";
  adapting.md, "Agents files")
- **G26 Several contexts stop one migration, not the bootstrap.** Two lexicons or two ADR folders
  found by the survey are reported; the migration of the rung that covers them stops for the
  owner's decision, and the rest of the bootstrap goes on. (SKILL.md, §1 Survey; adapting.md,
  "Lexicon")

## Failures

- **No confirmation:** step 3 is not done, so nothing is written. Changes to the list loop back
  through step 3. (SKILL.md, §3)
- **A question unanswered:** step 2 is not done; a recommendation does not stand in for the
  answer. (SKILL.md, §2)
- **Several contexts** (several lexicons or ADR folders): the skill reports it, and that rung's
  migration stops for the owner's decision, since the method holds one context per repository;
  the rest of the bootstrap goes on (G26). (SKILL.md, §1 Survey; adapting.md, "Lexicon")
- **Same version, no climb:** not an error; "nothing to change" is the report and nothing is
  written. (SKILL.md, Rerun)
- **A verify check fails:** reported with what was written; fixed only through step 3 (G4).

Retrying helps once the cause is fixed: a confirmation given, an answer given, the owner's
decision on contexts made.

## Not promised

- **Commits.** It never commits; the person does. (SKILL.md, §4)
- **Running the repository's gate.** It asks for the gate command at rung 3 and records it; its
  verify step checks files, links and a second survey, not the build.
- **Installing the skills.** It assumes they are already in the repository. (SKILL.md, opening)
- **Migration done for you.** Existing documents move only when the person chooses "now";
  otherwise they wait as plans of the adoption book, or are left.
- **Merging edited text on an upgrade.** It shows the new text beside the repository's edits; the
  person merges.
- **Accepting ADRs.** A drafted ADR stays `proposed` until the owner accepts it.
- **That a recommendation fits.** Recommendations are drawn from the survey; the person decides.

## Limits

- **Three rungs.** Nothing above rung 3.
- **One context per repository:** one lexicon, one ADR folder.
- **One suite version.** Markers carry the version from `metadata.version` in SKILL.md; a rerun
  distinguishes only same version and older.
- **Markdown only.** It writes `AGENTS.md` (or `CLAUDE.md` when the rename is declined), the docs
  under the chosen docs root, and `.gitignore` lines; no code and no tool configuration.
