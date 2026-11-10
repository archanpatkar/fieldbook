# fieldbook-audit

The skill [`fieldbook-audit`](../../skills/fieldbook-audit/SKILL.md) checks one change against the
repository's rules and reports every finding, sorted by weight; it reads, and fixes only what its
caller asks. Book: [skill-contracts](../books/skill-contracts/). ADRs: none.

Shared rules: the skill's [core](../../skills/fieldbook-audit/references/core.md), identical in
every skill. Its terms, moves, roles and settings are the ones this contract uses.

## The model

- **Change:** the one thing audited: a working tree's diff, a commit range, or a branch against
  the branch it came from.
- **Plan:** the plan each changed path is attributed to; named by the caller, or found as the
  book whose plans name the changed paths.
- **Check:** one numbered item in groups A–F (Touches, Documents, Contracts and ADRs, Lexicon,
  Docs style, Code), e.g. B3 or C1.
- **Outcome:** each check yields exactly one of **pass**, **finding** (path and line) or **not
  applicable** (why).
- **Tier:** each finding is reported as **Blocking**, **For the owner** or a **Nit**.

Example: a change edits `docs/adr/2026-03-02-cart-totals.md`, an accepted ADR, beyond its status
line. B2 yields a finding with path and line; the report leads with it under Blocking ("an accepted
ADR's text edited"), quotes the rule and names the smallest fix: revert the edit and supersede
the ADR instead.

## Guarantees

- **G1 The repository holds the rules:** the skill reads the repository's own documents first,
  and uses its bundled assets only where the repository has none.
  - It reads `AGENTS.md`, `how-we-work.md`, the plans, the book's Rules and Constraints, the
    contracts and ADRs the change touches, and the lexicon, and these win over its own checks
    (SKILL.md, §1 Scope, Read). It bundles no assets: `SKILL.md` is its only file.
- **G2 The rung:** the skill reads the `rung` setting and applies only what the core's rung table
  allows for it.
  - A check of a part the rung does not include is not applicable, per check; the rung wins over
    "How we write code" for F (SKILL.md, §1 Scope, The rung; §2 F).
- **G3 Self-contained:** every file the skill needs is in its own folder; where it hands off
  to another skill, it still works alone and says what to do without it.
  - It hands off to no skill; its one pointer outward, to "Why Fieldbook works this way" in
    `fieldbook-bootstrap`, is further reading, not a step (SKILL.md, opening, Why).
- **G4 Stop and report:** when a move's requirement fails, or a step cannot finish, the skill
  stops, leaves what it wrote consistent, and reports what failed and what is left to whoever
  asked.
  - It stops when the change does not resolve or a rule cannot be read, and reports why (SKILL.md,
    §3 Report).
- **G5 Reads, fixes only on request:** the audit reads; it fixes only what the caller asked it to
  fix (SKILL.md, opening).
- **G6 One change:** the scope is one change: a working tree's diff, a commit range, or a branch
  against the branch it came from (SKILL.md, opening; §1 Scope, What).
- **G7 Every path attributed:** scoping is done only when every changed path is attributed to a
  plan or listed as unattributed. A change with no plan is a finding only when it is more than one
  small fix (SKILL.md, §1 Scope, Which plans; Done when).
- **G8 No blank check:** every check yields pass, finding (with path and line) or not applicable
  (with why); a blank check is not done (SKILL.md, §2 Check, opening).
- **G9 Script first:** a check a script can do is done by script when the repository has one
  (SKILL.md, §2 Check, opening).
- **G10 The checks:** the audit runs checks A1–A3 (Touches), B1–B6 (Documents), C1–C4 (Contracts
  and ADRs), D1–D2 (Lexicon), E (the repository's "How we write docs") and F (Code)
  (SKILL.md, §2 Check, A–F).
- **G11 Code checks follow the repository:** F runs only if `AGENTS.md` has "How we write code",
  against each heuristic there; where the change sets one aside, the check looks for its reason in
  a commit, the plan's Changed or a comment (SKILL.md, §2 Check, F).
- **G12 Blocking findings:** these are reported as Blocking: beyond Touches without a reason; an
  accepted ADR's text edited; a contract ahead of the code; a committed link into an exploration;
  a contradicted ADR not flagged; a move without its history entry; a path the Constraints put
  off-limits touched (A3) (SKILL.md, §3 Report).
- **G13 Owner's findings and nits:** beyond Touches with a reason, an undeclared term, and a
  heuristic set aside with its reason are reported For the owner; docs style and naming are Nits
  (SKILL.md, §3 Report).
- **G14 How findings are reported:** every finding is reported; blocking findings lead; each
  states the rule in the repository's words and the smallest change that resolves it (SKILL.md,
  opening; §3 Report).
- **G15 Blocking stops a merge:** a Blocking finding means the merge move's requirement fails;
  the piece is not merged (SKILL.md, §3 Report; core: Moves).
- **G16 Every finding has a tier:** a finding not named under Blocking or Nits, or under For the
  owner in G13 (for example C2, code changed without its contract, or an unattributed path), is
  reported For the owner (SKILL.md, §3 Report).
- **G17 Lexicon read for D:** the audit reads the lexicon before group D checks names against it
  (SKILL.md, §1 Scope, Read; §2 Check, D).
- **G18 Docs style follows the repository:** E checks against the repository's "How we write
  docs"; where the repository has none, E is not applicable (SKILL.md, §2 Check, E).

## Failures

- **The audit cannot finish:** the change does not resolve, or a rule cannot be read: it stops
  and reports why (G4). A Blocking finding is not a failure of the audit; it stops the merge.
- **Missing parts are outcomes, not failures:**
  - no rung recorded: all checks apply (G2);
  - no "How we write code" in `AGENTS.md`: F is not applicable (G11);
  - no "How we write docs" in the repository: E is not applicable (G18);
  - a part not set up at the recorded rung: its checks are not applicable, with why (G2, G8).
- **Findings are the failure signal.** A rule the change breaks is a finding in the report, under
  its tier (G12, G13, G16); the caller resolves it by the smallest change the finding names
  (G14).

## Not promised

- **No fixes unasked.** The audit does not fix findings, commit, merge or revert unless the caller
  asked (G5).
- **No enforcement.** Blocking is a tier in the report; the skill does not itself stop a commit,
  merge or report of done.
- **No script.** The skill ships no script and does not require one; checks are done by script
  only when the repository has one (G9).
- **Nothing beyond the change.** Paths outside the change are not audited.
- **No fallback rules.** The skill bundles no assets, so G1's fallback never applies: where the
  repository lacks a document, the skill has no copy of its own to use.
- All three shared guarantees, G1–G3, are made; none is absent.

## Limits

- **One change per audit** (G6).
- **The rung bounds the checks:** lexicon and ADRs from rung 2, contracts and code from rung 3
  (G2).
- None other stated.
