# The Fieldbook method

The universal layer: what every repository that adopts Fieldbook gets, whatever it chose at
bootstrap. The installed form is `assets/docs/how-we-work.md` and the `AGENTS.md` sections in
`assets/AGENTS-sections.md`; this page is the short reading of them, for teaching. Why the method
is shaped this way: [`why.md`](why.md).

## The idea

- **Work has a record.** Each item of work gets a **book**: its brief (why, scope, rules,
  constraints), where it stands, and its history. Anyone, person or agent, can pick the work up
  from the book alone.
- **Decisions outlive the people who made them.** Hard-to-reverse choices become ADRs, which are
  never rewritten, only superseded.
- **Words are settled once.** The lexicon holds the project's terms, one chosen word per concept,
  each with its meaning, the word not to say, and an example.
- **Code says what it guarantees.** A contract describes what merged code promises, and changes with
  it.
- **The owner judges.** Gates passing is necessary; the owner's judgement lands work.
- **Every rule has three parts:** do, don't, and an example, so it is short and concrete.
- **Play is free.** Explorations are the freeform space; nothing depends on them.

## The ladder

The method is set up in three rungs; a repository stops at any and climbs later.

    rung 3   contracts · the code profile · parallel streams
    rung 2   the lexicon · decisions (ADRs) · explorations
    rung 1   books and their history · how we work · how we ask for judgment

What follows is the whole method; a rule about a part not yet set up applies once it is. The rung
reached is recorded in `how-we-work.md`, and the skills don't go past it.

## The shape

    exploration ─► book ──────────────────────────────────────────────► landed
     (anything     proposed ─► taken up ─► merged ─► owner's judgement   (contract
      goes)           ▲                       │             │              changed with it)
                      └──── rework, rethink, split ─────────┘
                      └─► set aside ─► archived (on request)

- **Proposed:** the book exists and can be shaped (scope, rules, open questions, spikes) without
  touching contracts, ADRs or landed code. Anyone may propose.
- **Taken up:** the owner says build it. The owner takes up plans, or a whole book that has none.
- **Merged:** the piece's code and its contract are in the working branch and the gates pass.
- **Landed:** the owner's judgement, and only that, lands a merged piece. The owner may send it back
  instead, with a reason.
- **Set aside:** deferred, declined, or moved to another book; recorded like any other move.
- **Archived:** a finished or set-aside book moved out of the working set, only when asked.

## What must stay true

1. **Nothing depends on an exploration.** What a brief needs from one is written into the book, in
   its own words, before anyone relies on it.
2. **The book is the brief.** Picking up its work needs only the committed documents and that book.
3. **The contract describes what has merged**, and only that. When a book and a contract disagree,
   the contract wins.
4. **Hard-to-reverse decisions become ADRs**: hard to reverse, surprising without context, a real
   trade-off. An accepted ADR is never edited except its status line.
5. **The owner takes up and lands work.** Only taken-up work changes contracts, ADRs or landed code.
6. **The history records what happened**: one dated entry per event, with evidence, in the same
   change as the move it records.

## Document kinds

| Kind        | Holds                                 | Wins when |
| ----------- | ------------------------------------- | --------- |
| Contract    | what merged code guarantees           | first     |
| ADR         | one hard-to-reverse decision and why  | second    |
| Book        | an item's brief, standing and history | third     |
| Lexicon     | one entry per term                    | meanings  |
| Exploration | the freeform space: drafts, play      | never     |

## Books

    books/<item>/
      README.md     the brief: status, scope, where it stands, rules, constraints, open questions
      history/      one dated entry per event: <yyyy-mm-dd>-<slug>.md
      plans/        optional: one independently landable piece each, with its Touches
      design/       optional: the reasoning
      explorations/ optional: drafts; nothing relies on them

- **A plan's Touches** is its allow-list of paths. Anything else changed is listed under Beyond
  Touches with a reason.
- **A plan's Status is one current line**; the story is in the history.
- **Every move** (taken up, decision, merged, sent back, landed, set aside, archived) is a history
  entry and an updated "Where it stands", together.

## ADRs

- Named `<yyyy-mm-dd>-<slug>.md`: the date it was decided, a slug stating the decision.
- `proposed` until the owner accepts; then never edited except the status line.
- A changed decision is a new ADR superseding the old one in whole or in part.

## Asking for judgment

- **Context first, briefly;** then options side by side, each with what it gives and costs, ending
  in a recommendation.
- **Show the options** with code, diagrams, before and after.
- **Number open questions,** each with its recommendation, so the owner can answer in one line.
- **A handed-back decision is yours:** when the owner hands a decision back, make it, record it
  where it belongs (saying it was decided under the owner's delegation), and report it.
- **Thinking together is not a go-ahead;** act on an explicit go.
- **A challenge asks for evidence,** freshly checked.
- **Record a correction at the strength it was given.**

## Concepts and language

When a concept is fuzzy: propose a meaning and the alternatives weighed, try scenarios at its edges,
compare with how the code and lexicon already use it, then settle a word or note the gap. A settled
term gets its lexicon entry at once: meaning, don't say (only where it would confuse), one example.

## One context

One lexicon and one ADR folder per repository.
