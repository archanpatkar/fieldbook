# `fieldbook-decide`

`fieldbook-decide` owns ADRs: it tests whether a decision earns one, writes it, and supersedes an
accepted ADR in whole or in part. Book: [skill-contracts](../books/skill-contracts/). ADRs: none.
Skill: [`SKILL.md`](../../skills/fieldbook-decide/SKILL.md).

Shared rules: the skill's [core](../../skills/fieldbook-decide/references/core.md), identical in
every skill. Its terms, moves, roles and settings are the ones this contract uses.

## The model

- **ADR:** one hard-to-reverse decision and why, in `<adr>/<yyyy-mm-dd>-<slug>.md`. Smaller
  decisions are `decision` history entries of the book instead.
- **The three tests:** hard to reverse, surprising without context, a real trade-off. All three
  hold, or it is not an ADR.
- **Stem:** the file name without `.md`, for example `2026-03-04-money-is-integer-cents`. The slug
  is the identity, the date orders; references name the whole stem.
- **Status**, in the front matter:
  - `proposed`: the owner has not accepted it; it may still be revised;
  - `accepted`: its text is fixed from then on;
  - `superseded by <stem>`: a newer ADR replaces it whole;
  - `accepted, partly superseded by <stem>`: a newer ADR replaces part of it, and says which part.
- **Bundled assets:** [`assets/adr/README.md`](../../skills/fieldbook-decide/assets/adr/README.md)
  and [`assets/adr/template.md`](../../skills/fieldbook-decide/assets/adr/template.md), used only
  where the repository has none.

## Guarantees

- **G1 The repository holds the rules:** the skill reads the repository's own documents first,
  and uses its bundled assets only where the repository has none. (SKILL.md, opening: "read its
  ADR README and template first; only where it has none, install" the bundled ones.)
- **G2 The rung:** the skill reads the `rung` setting and applies only what the core's rung table
  allows for it.
  - At rung 1, a `decision` history entry instead of an ADR (SKILL.md, The rung).
- **G3 Self-contained:** every file the skill needs is in its own folder; where it hands off
  to another skill, it still works alone and says what to do without it. (SKILL.md, opening and
  §5 Follow through: its assets are under `assets/adr/`; `fieldbook-manage` and
  `fieldbook-lexicon` are named "if installed", with the step stated either way.)
- **G4 Stop and report:** when a move's requirement fails, or a step cannot finish, the skill
  stops, leaves what it wrote consistent, and reports what failed and what is left to whoever
  asked.
  - Any step that cannot be done is stopped and reported (SKILL.md, §5, "Done when").
- **G5 Three tests or no ADR:** an ADR is written only when all three tests hold; with any one
  missing, the decision becomes a `decision` history entry of the book and the skill stops.
  (SKILL.md, §1 Test it.)
- **G6 Related ADRs are named:** before writing, every accepted ADR in the same area is checked,
  with the contracts the decision constrains and the books whose Rules it changes; each related
  ADR ends up named as unaffected, superseded or partly superseded. (SKILL.md, §2 Check what it
  touches.)
- **G7 The owner agrees to a supersession first:** when the decision contradicts an accepted ADR,
  the skill asks the owner, and writes only once they agree (SKILL.md, §2).
- **G8 Dated, slug-identified names:** a new ADR is `<yyyy-mm-dd>-<slug>.md`, dated the day it is
  decided, with a slug stating the decision; a slug already used that day is refused; existing
  numbered ADRs keep their names. (SKILL.md, §3 Write.)
- **G9 Proposed until accepted:** a new ADR's status is `proposed` until the owner accepts it,
  then `accepted`; only a proposed ADR is revised. (SKILL.md, §3 Write.)
  - Accepting is the owner's, in its own change, with a `decision` entry in the book (SKILL.md,
    §3 Status).
- **G10 What an ADR carries:** a title stating the decision; the template's sections, optional
  ones only where they add; who decided (the owner, or "under the owner's delegation" with the
  entry recording it); what it supersedes, and for a partial supersession exactly which part; and
  its index line in the ADR README. (SKILL.md, §3 Write.)
- **G11 Accepted text is never edited:** the only edit to an accepted ADR is its status line:
  `superseded by <stem>` for a whole supersession, `accepted, partly superseded by <stem>` for a
  part. A decision that stops applying is retired by a new ADR saying so, with the old status
  pointing to it. (SKILL.md, §4 Supersede.)
- **G12 Follow-through:** the book gets a `decision` history entry linking the ADR and lists the
  ADR under Depends on; terms the ADR settles go into the lexicon, with _Settled by_ naming the
  ADR. (SKILL.md, §5 Follow through.)
  - With no book for the decision, it opens one, or asks the owner where it belongs (SKILL.md,
    §5).
- **G13 Contracts wait for code:** the skill does not change a contract for a decision; contracts
  change only when code merges, and until then the book's Rules carry the decision. (SKILL.md,
  §5 Follow through.)
- **G14 One change:** the ADR, any status lines, the history entry and any lexicon entries land in
  one change. (SKILL.md, §5 Follow through, "Done when".)
- **G15 Installs are stamped:** the file it installs starts with a stamp naming its template, the
  version and a hash of it as installed (core: Stamps) (SKILL.md, opening).
- **G16 A history entry has a template:** without `fieldbook-manage`, the entry starts from the
  repository's history-entry template, else from the bundled one (SKILL.md, §5).
- **G17 The index follows the status:** each ADR's index line in the ADR README shows its status;
  when an ADR is superseded, in whole or in part, its index line takes the new status in the same
  change as its status line. (SKILL.md, §3 Write, "The index line"; §4 Supersede.)
- **G18 A retired decision's wording:** a decision that simply stops applying is retired by a new
  ADR saying so, and the old ADR's status reads `superseded by <stem>`, as for a whole
  supersession. (SKILL.md, §4 Supersede.)
- **G19 No supersession, and proposed means not yet binding:** an ADR that replaces none says
  `Supersedes: none`; a proposed ADR constrains nothing yet. (SKILL.md, §3 Write, "Supersedes"
  and "Status".)

## Failures

- **A test fails** (§1): no ADR is written; the skill writes a `decision` history entry and stops.
  Retrying does not help unless the decision itself changes.
- **Rung 1** (The rung): no ADR is written; the skill writes a `decision` history entry and says
  ADRs come with rung 2. Climbing the rung (`fieldbook-bootstrap`) is the remedy, not a retry.
- **Slug already used that day** (§3): the name is refused; the skill picks a sharper slug.
- **Contradicts an accepted ADR** (§2): the skill tells the owner before writing, and the new ADR
  supersedes the old one in whole or in part.
- **An edit to an accepted ADR's text** (§4): not made; only the status line changes, and the
  changed decision becomes a new ADR.

## Not promised

- **None of G1–G3 is absent:** the skill makes all three shared guarantees.
- **Acceptance:** the skill never moves an ADR to `accepted` on its own; the owner accepts. It
  does not say who edits the status when that happens, or in which change.
- **Waiting on the owner:** §2 says to tell the owner before writing a superseding ADR; it does
  not say the skill waits for an answer, or what it does if the owner disagrees.
- **Where ADRs live:** `<adr>` is the repository's ADR folder; the skill does not name a path,
  nor where it installs the bundled assets when the repository has none.
- **Contract changes:** the skill names the contracts a decision constrains (§2) but never edits
  them (G13).
- **Commits:** the skill makes one change (G14); it does not commit it.

## Limits

- **One decision per ADR** (SKILL.md, opening).
- **Rung 2 and above** for ADRs; contracts, checked in §2, exist only from rung 3.
- **Nothing is machine-enforced:** the three tests, the slug refusal and the fixed text of an
  accepted ADR are procedure the agent follows; the gate checks links and placeholders, not these.
- **The reasoning lives elsewhere:** the "Why" pointer names "Why Fieldbook works this way", in
  `fieldbook-bootstrap`; the procedure does not need it.
