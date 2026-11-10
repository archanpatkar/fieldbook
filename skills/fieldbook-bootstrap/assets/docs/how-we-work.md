# How we work

<!-- Installed by Fieldbook {{version}}. The repository owns this file from here on.
     The bootstrap keeps the parts for the rungs set up and adds the rest when the repository
     climbs: the lexicon, ADRs and explorations come with rung 2; contracts with rung 3. Until
     then, a rule naming a part not yet set up applies once it is. -->

How an item goes from an idea to landed code, and what must stay true along the way. This is not a
script: work can loop, split, restart or stop, and the order of things inside an item is up to the
item.

## Our choices

Recorded at bootstrap as settings, one per line. The keys are the ones the skills read (their
core's Settings); a repository may add settings of its own. Change them here, with a history entry
in the [how we work book](books/how-we-work/).

- **`rung`:** {{1 | 2 | 3}}. {{Rung 1: books and their history, how we work, how we ask for
  judgment. | Rung 2: adds the lexicon, decisions (ADRs) and explorations. | Rung 3: adds
  contracts, the code profile and parallel streams.}} The skills don't go past it; rerun the
  bootstrap to climb.
- **`owners`:** {{owners}}. A book may name its own owners in its Status.
- **`committer`:** {{owner | anyone | <names>}}.
- **`coordinator`:** {{<name> | the starting session | not yet: rung 3}}.
- **`books-live`:** {{with the code | notes: <path> | local only}}. {{If local only: agents never
  write books; briefs go in their prompts and the coordinating session writes what they report.}}
- **`explorations`:** {{committed | local | not yet: rung 2}}.
- **`one-writer-per-book`:** {{yes | no | not yet: rung 3}}.
- **`verify`:** {{both | before | after | not yet: rung 3}}, around merging parallel work back.
- **`gate`:** {{`<command>` | none | not yet: rung 3}}.

## The shape

    exploration ─► book ──────────────────────────────────────────────► landed
     (anything     proposed ─► taken up ─► merged ─► owner's judgement   (contract
      goes)           ▲                       │             │              changed with it)
                      └──── rework, rethink, split ─────────┘
                      └─► set aside ─► archived (on request)

- **Explorations** are the freeform space, for play: notes, comparisons, rough plans, experiments,
  at the top level (`{{docs}}/explorations/`) or inside a book. Nothing there is binding and
  nothing depends on them; what proves useful moves into a book in its own words.
- An idea with an initial shape becomes a **book**, first **proposed**: self-contained, shaped
  further (scope, rules, open questions, spikes) without touching contracts, ADRs or landed code.
- The owner **takes up** plans, or a whole book that has none. A book is taken up once any of its
  plans is.
- A piece is **merged** when its code and its contract are in the working branch and the gate
  passes.
- The **owner's judgement** lands a merged piece. Passing the gate is necessary, not sufficient;
  the owner can send work back for quality, design or readability, and the book says why.
- Work **lands in pieces**, a working cut: split, join or redraw them as the work shows a better
  boundary.
- Work can be **set aside**: deferred, declined, or moved to another book, and recorded.
- A book with nothing open can be **archived** when the owner asks: moved to
  `{{docs}}/books/archive/`.

## What must stay true

1. **Explorations are never a dependency.** What a brief needs from one is written into the book in
   its own words first. Briefs, contracts and ADRs link only to documents that are not
   explorations.
2. **A book is the brief.** Anyone picking up its work (a person, an agent, another worktree) needs
   only the committed documents and that book.
3. **The contract describes what has merged**, and only that. It changes with each merged piece.
   When a book and a contract disagree, the contract wins.
4. **Hard-to-reverse decisions become ADRs**: hard to reverse, surprising without context, a real
   trade-off. An accepted ADR keeps its text; a changed decision is a new ADR that supersedes it.
5. **The owner takes up and lands work.** Anyone may write or shape a proposed book; only taken-up
   work may change contracts, ADRs or landed code.
6. **The book's history records what happened**: one dated entry per move (taken up, decision,
   redrawn boundary, merged, sent back, landed, set aside, archived), with evidence in summary, in
   the same change as the move.

The owner may hand a decision back. Whoever makes it records it where it belongs, says it was
decided under the owner's delegation, and reports it.

## Books

A folder per item: `{{docs}}/books/<item>/`. Its structure belongs to the item. The usual
anatomy:

    {{docs}}/books/<item>/
      README.md        required: the brief (why, scope, where it stands, rules, constraints,
                       open questions)
      history/         required: dated entries, what happened and why
      plans/           optional: one file per independently landable piece of work
      design/          optional: the reasoning (alternatives, prior art, diagrams, examples)
      explorations/    optional: drafts and spikes; never relied on

- **README.md** opens with Status, Scope, Depends on and Done means, and a **Where it stands**
  section: landed, merged, taken up, next, set aside.
- **history/** holds one file per event, `history/<yyyy-mm-dd>-<slug>.md`, never numbered.
- **plans/** are small and self-contained: goal, Touches, acceptance, steps, changed, a one-line
  status. **Touches** is the plan's allow-list: the paths it may change, with the listed packages'
  tests, fixtures and own configuration implied. Anything else it changes is listed under Beyond
  Touches, with a reason.
- **design/** explains; **explorations/** drafts.

The brief may point into its own plans and design for depth, but states every rule and constraint
itself. Start each file from the [templates](books/templates/).

## Decisions

ADRs live in `{{docs}}/adr/`, named `<yyyy-mm-dd>-<slug>.md`. See the [ADR README](adr/README.md).

## Options, not rules

- **Parallel work** in separate worktrees when plans are independent, merged back one at a time and
  verified as chosen above.
- **Experiments** while a book is proposed; they stay out of landed code until taken up, and what
  they showed goes into the book.
- **A decision spanning books** gets its entry where it was made, and a one-line entry linking it
  in each other book.
- **Splitting and joining books**, recorded in the books index.

## Where things go

- **Lexicon:** `{{docs}}/lexicon/`
- **How we write code and docs, how we ask for judgment:** `AGENTS.md`
- **Decisions:** `{{docs}}/adr/`
- **Contracts:** `{{docs}}/contracts/`
- **Books:** `{{docs}}/books/<item>/`; archived ones in `{{docs}}/books/archive/`
- **Explorations:** `{{docs}}/explorations/`, or a book's `explorations/`

One context for the repository: one lexicon, one ADR folder. Create a book, ADR or lexicon entry
when it is needed, not upfront.

Why the method is shaped this way: Fieldbook's "Why Fieldbook works this way", in the
`fieldbook-bootstrap` skill.

## What wins when documents disagree

1. The **contract** of merged code.
2. **ADRs** constrain what may change; a contract contradicting an ADR is a bug in one of them.
3. The **book** is the brief and history of work in flight.
4. **Explorations** never win.
